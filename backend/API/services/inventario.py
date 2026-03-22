from decimal import Decimal
from django.db import transaction

from API.models import (
    Producto, Lote, Proveedor, Cliente,
    Compra, DetalleCompra,
    Venta, DetalleVenta,
    MovimientoInventario,
    LibroCompra, LibroVenta
)

ISV_RATE = Decimal("0.15")


@transaction.atomic
def crear_compra(*, usuario, proveedor_id: int, detalles: list[dict]) -> Compra:
    proveedor = Proveedor.objects.get(id=proveedor_id)

    compra = Compra.objects.create(
        proveedor=proveedor,
        usuario=usuario,
        total=Decimal("0.00"),
    )

    total = Decimal("0.00")

    for item in detalles:
        producto = Producto.objects.get(id=item["producto_id"])

        lote, _ = Lote.objects.get_or_create(
            producto=producto,
            numero_lote=item["numero_lote"],
            defaults={
                "fecha_vencimiento": item["fecha_vencimiento"],
                "cantidad_disponible": 0,
            }
        )

        # Si el lote existe, actualizamos vencimiento si vino diferente
        if lote.fecha_vencimiento != item["fecha_vencimiento"]:
            lote.fecha_vencimiento = item["fecha_vencimiento"]

        lote.cantidad_disponible += int(item["cantidad"])
        lote.save()

        subtotal = (Decimal(item["precio_unitario"]) * Decimal(item["cantidad"])).quantize(Decimal("0.01"))

        DetalleCompra.objects.create(
            compra=compra,
            producto=producto,
            lote=lote,
            cantidad=item["cantidad"],
            precio_unitario=item["precio_unitario"],
            subtotal=subtotal,
        )

        MovimientoInventario.objects.create(
            tipo=MovimientoInventario.TIPO_COMPRA,
            producto=producto,
            lote=lote,
            cantidad=int(item["cantidad"]),
            usuario=usuario,
            referencia=f"Compra#{compra.id}",
        )

        total += subtotal

    total = total.quantize(Decimal("0.01"))
    compra.total = total
    compra.save()

    # Registro contable de compra
    LibroCompra.objects.create(
        compra=compra,
        subtotal=total,
        impuesto=Decimal("0.00"),
        total=total,
    )

    return compra


@transaction.atomic
def crear_venta_fefo(*, usuario, cliente_id: int | None, detalles: list[dict]) -> Venta:
    cliente = None
    if cliente_id:
        cliente = Cliente.objects.get(id=cliente_id)

    venta = Venta.objects.create(
        cliente=cliente,
        usuario=usuario,
        total=Decimal("0.00"),
    )

    subtotal_venta = Decimal("0.00")

    for item in detalles:
        producto = Producto.objects.get(id=item["producto_id"])
        cantidad_por_vender = int(item["cantidad"])
        precio_unitario = Decimal(item["precio_unitario"])

        # FEFO: primero vence, primero sale
        lotes = (
            Lote.objects.select_for_update()
            .filter(producto=producto, cantidad_disponible__gt=0)
            .order_by("fecha_vencimiento", "id")
        )

        for lote in lotes:
            if cantidad_por_vender <= 0:
                break

            tomar = min(lote.cantidad_disponible, cantidad_por_vender)
            lote.cantidad_disponible -= tomar
            lote.save()

            subtotal_detalle = (precio_unitario * Decimal(tomar)).quantize(Decimal("0.01"))

            DetalleVenta.objects.create(
                venta=venta,
                producto=producto,
                lote=lote,
                cantidad=tomar,
                precio_unitario=precio_unitario,
                subtotal=subtotal_detalle,
            )

            MovimientoInventario.objects.create(
                tipo=MovimientoInventario.TIPO_VENTA,
                producto=producto,
                lote=lote,
                cantidad=-tomar,
                usuario=usuario,
                referencia=f"Venta#{venta.id}",
            )

            subtotal_venta += subtotal_detalle
            cantidad_por_vender -= tomar

        if cantidad_por_vender > 0:
            raise ValueError(f"Stock insuficiente para {producto.nombre}. Faltan {cantidad_por_vender} unidades.")

    subtotal_venta = subtotal_venta.quantize(Decimal("0.01"))
    isv = (subtotal_venta * ISV_RATE).quantize(Decimal("0.01"))
    total_final = (subtotal_venta + isv).quantize(Decimal("0.01"))

    venta.total = total_final
    venta.save()

    # Registro contable de venta
    LibroVenta.objects.create(
        venta=venta,
        subtotal=subtotal_venta,
        isv=isv,
        total=total_final,
    )

    return venta
@transaction.atomic
def crear_ajuste(*, usuario, producto_id: int, lote_id: int | None, cantidad: int, observacion: str) -> MovimientoInventario:
    producto = Producto.objects.get(id=producto_id)
    lote = None
    if lote_id:
        lote = Lote.objects.get(id=lote_id)
        if lote.producto_id != producto.id:
            raise ValueError("El lote no pertenece al producto seleccionado.")
        
        lote.cantidad_disponible += cantidad
        if lote.cantidad_disponible < 0:
            raise ValueError("El ajuste dejaría el lote con stock negativo.")
        lote.save()
    else:
        raise ValueError("Se requiere especificar un lote para el ajuste.")
        
    movimiento = MovimientoInventario.objects.create(
        tipo=MovimientoInventario.TIPO_AJUSTE,
        producto=producto,
        lote=lote,
        cantidad=cantidad,
        usuario=usuario,
        observacion=observacion,
        referencia="Ajuste manual",
    )
    return movimiento

@transaction.atomic
def crear_devolucion(*, usuario, venta_id: int, detalles: list[dict]) -> Venta:
    venta = Venta.objects.get(id=venta_id)
    total_devolucion = Decimal("0.00")
    
    for item in detalles:
        producto = Producto.objects.get(id=item["producto_id"])
        lote = Lote.objects.get(id=item["lote_id"])
        cantidad_vuelta = int(item["cantidad"])
        precio = Decimal(item.get("precio_unitario", "0.00"))
        
        lote.cantidad_disponible += cantidad_vuelta
        lote.save()
        
        MovimientoInventario.objects.create(
            tipo=MovimientoInventario.TIPO_AJUSTE,
            producto=producto,
            lote=lote,
            cantidad=cantidad_vuelta,
            usuario=usuario,
            referencia=f"Devolución de Venta#{venta.id}",
            observacion="Devolución de cliente"
        )
        total_devolucion += (precio * Decimal(cantidad_vuelta))
        
    venta.total -= total_devolucion
    if venta.total < 0:
        venta.total = Decimal("0.00")
    venta.save()
    
    return venta
