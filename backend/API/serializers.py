from rest_framework import serializers
from .models import (
    Categoria, UnidadMedida, Producto, Lote,
    Proveedor, Cliente,
    Compra, DetalleCompra,
    Venta, DetalleVenta,
    MovimientoInventario,LibroCompra, LibroVenta
)


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = "__all__"


class UnidadMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnidadMedida
        fields = "__all__"


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)
    unidad_nombre = serializers.CharField(source="unidad.nombre", read_only=True)
    stock_total = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            "id", "nombre", "categoria", "categoria_nombre",
            "unidad", "unidad_nombre", "codigo_barra",
            "precio_costo", "precio_venta", "stock_minimo",
            "activo", "stock_total", "created_at", "updated_at"
        ]

    def get_stock_total(self, obj):
        return sum(l.cantidad_disponible for l in obj.lotes.all())


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)
    unidad_nombre = serializers.CharField(source="unidad.nombre", read_only=True)
    stock_total = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            "id", "nombre", "categoria", "categoria_nombre",
            "unidad", "unidad_nombre", "codigo_barra",
            "precio_costo", "precio_venta", "stock_minimo",
            "activo", "stock_total", "created_at", "updated_at"
        ]

    def get_stock_total(self, obj):
        return sum(l.cantidad_disponible for l in obj.lotes.all())


class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = "__all__"


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"


class CompraDetalleInputSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField()
    numero_lote = serializers.CharField(max_length=80)
    fecha_vencimiento = serializers.DateField()
    cantidad = serializers.IntegerField(min_value=1)
    precio_unitario = serializers.DecimalField(max_digits=12, decimal_places=2)


class CompraCreateSerializer(serializers.Serializer):
    proveedor_id = serializers.IntegerField()
    detalles = CompraDetalleInputSerializer(many=True)


class VentaDetalleInputSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField()
    cantidad = serializers.IntegerField(min_value=1)
    precio_unitario = serializers.DecimalField(max_digits=12, decimal_places=2)


class VentaCreateSerializer(serializers.Serializer):
    cliente_id = serializers.IntegerField(required=False, allow_null=True)
    detalles = VentaDetalleInputSerializer(many=True)


class CompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Compra
        fields = "__all__"


class VentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venta
        fields = "__all__"


class MovimientoInventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimientoInventario
        fields = "__all__"

class AjusteCreateSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField()
    lote_id = serializers.IntegerField(required=False, allow_null=True)
    cantidad = serializers.IntegerField()
    observacion = serializers.CharField(max_length=255)

class DevolucionDetalleInputSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField()
    lote_id = serializers.IntegerField()
    cantidad = serializers.IntegerField(min_value=1)
    precio_unitario = serializers.DecimalField(max_digits=12, decimal_places=2, required=False, default="0.00")

class DevolucionCreateSerializer(serializers.Serializer):
    venta_id = serializers.IntegerField()
    detalles = DevolucionDetalleInputSerializer(many=True)

class LibroCompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibroCompra
        fields = "__all__"


class LibroVentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibroVenta
        fields = "__all__"

class DetalleCompraSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source="producto.nombre", read_only=True)
    lote_numero = serializers.CharField(source="lote.numero_lote", read_only=True)

    class Meta:
        model = DetalleCompra
        fields = [
            "id", "producto", "producto_nombre", "lote", "lote_numero",
            "cantidad", "precio_unitario", "subtotal"
        ]


class CompraDetalleSerializer(serializers.ModelSerializer):
    proveedor_nombre = serializers.CharField(source="proveedor.nombre", read_only=True)
    usuario_username = serializers.CharField(source="usuario.username", read_only=True)
    detalles = DetalleCompraSerializer(many=True, read_only=True)

    class Meta:
        model = Compra
        fields = [
            "id", "proveedor", "proveedor_nombre",
            "usuario", "usuario_username",
            "fecha", "total", "detalles",
            "created_at", "updated_at"
        ]


class DetalleVentaSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source="producto.nombre", read_only=True)
    lote_numero = serializers.CharField(source="lote.numero_lote", read_only=True)

    class Meta:
        model = DetalleVenta
        fields = [
            "id", "producto", "producto_nombre", "lote", "lote_numero",
            "cantidad", "precio_unitario", "subtotal"
        ]


class VentaDetalleSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source="cliente.nombre", read_only=True)
    usuario_username = serializers.CharField(source="usuario.username", read_only=True)
    detalles = DetalleVentaSerializer(many=True, read_only=True)

    class Meta:
        model = Venta
        fields = [
            "id", "cliente", "cliente_nombre",
            "usuario", "usuario_username",
            "fecha", "total", "detalles",
            "created_at", "updated_at"
        ]

class LoteSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source="producto.nombre", read_only=True)

    class Meta:
        model = Lote
        fields = [
            "id", "producto", "producto_nombre", "numero_lote",
            "fecha_vencimiento", "cantidad_disponible",
            "created_at", "updated_at"
        ]

class MeSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    username = serializers.CharField(read_only=True)
    email = serializers.EmailField(read_only=True)
    first_name = serializers.CharField(read_only=True)
    last_name = serializers.CharField(read_only=True)
    is_superuser = serializers.BooleanField(read_only=True)
    is_staff = serializers.BooleanField(read_only=True)
    groups = serializers.ListField(child=serializers.CharField(), read_only=True)