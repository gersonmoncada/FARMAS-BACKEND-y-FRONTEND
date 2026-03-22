from django.conf import settings
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Categoria(TimeStampedModel):
    nombre = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.nombre


class UnidadMedida(TimeStampedModel):
    nombre = models.CharField(max_length=80, unique=True)
    abreviatura = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.nombre} ({self.abreviatura})"


class Producto(TimeStampedModel):
    nombre = models.CharField(max_length=200)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="productos")
    unidad = models.ForeignKey(UnidadMedida, on_delete=models.PROTECT, related_name="productos")

    codigo_barra = models.CharField(max_length=64, unique=True, null=True, blank=True)

    precio_costo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    stock_minimo = models.PositiveIntegerField(default=0)
    stock_actual = models.IntegerField(default=0, help_text="Stock total calculado automáticamente")
    receta_medica_requerida = models.BooleanField(default=False, help_text="Indica si requiere receta médica")
    activo = models.BooleanField(default=True)

    class Meta:
        indexes = [
            models.Index(fields=["nombre"]),
            models.Index(fields=["categoria"]),
        ]

    def __str__(self):
        return self.nombre


class Lote(TimeStampedModel):
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name="lotes")
    numero_lote = models.CharField(max_length=80)
    fecha_vencimiento = models.DateField()
    cantidad_disponible = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["producto", "numero_lote"], name="uniq_producto_numero_lote"),
        ]
        indexes = [
            models.Index(fields=["producto", "fecha_vencimiento"]),
        ]

    def __str__(self):
        return f"{self.producto} - {self.numero_lote}"


class Proveedor(TimeStampedModel):
    nombre = models.CharField(max_length=200, unique=True)
    contacto = models.CharField(max_length=200, null=True, blank=True)
    telefono = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.nombre


class Cliente(TimeStampedModel):
    nombre = models.CharField(max_length=200)
    telefono = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.nombre


class Compra(TimeStampedModel):
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name="compras")
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="compras")
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        return f"Compra #{self.id}"


class DetalleCompra(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name="detalles")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    lote = models.ForeignKey(Lote, on_delete=models.PROTECT, related_name="compras")
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2)

    def __str__(self):
        return f"DetalleCompra #{self.id}"


class Venta(TimeStampedModel):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, null=True, blank=True, related_name="ventas")
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="ventas")
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        return f"Venta #{self.id}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name="detalles")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    lote = models.ForeignKey(Lote, on_delete=models.PROTECT, related_name="ventas")
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2)

    def __str__(self):
        return f"DetalleVenta #{self.id}"


class MovimientoInventario(TimeStampedModel):
    TIPO_COMPRA = "COMPRA"
    TIPO_VENTA = "VENTA"
    TIPO_AJUSTE = "AJUSTE"

    TIPOS = [
        (TIPO_COMPRA, "Compra"),
        (TIPO_VENTA, "Venta"),
        (TIPO_AJUSTE, "Ajuste"),
    ]

    tipo = models.CharField(max_length=20, choices=TIPOS)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    lote = models.ForeignKey(Lote, on_delete=models.PROTECT, null=True, blank=True)
    cantidad = models.IntegerField()  # + entra, - sale
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    referencia = models.CharField(max_length=50, null=True, blank=True)  # ej: "Compra#10", "Venta#7"
    observacion = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.tipo} {self.producto} {self.cantidad}"


class LibroCompra(models.Model):
    compra = models.OneToOneField("Compra", on_delete=models.CASCADE, related_name="libro_compra")
    fecha = models.DateTimeField(auto_now_add=True)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2)
    impuesto = models.DecimalField(max_digits=14, decimal_places=2, default=0.00)
    total = models.DecimalField(max_digits=14, decimal_places=2)

    def __str__(self):
        return f"LibroCompra #{self.id} - Compra {self.compra.id}"


class LibroVenta(models.Model):
    venta = models.OneToOneField("Venta", on_delete=models.CASCADE, related_name="libro_venta")
    fecha = models.DateTimeField(auto_now_add=True)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2)
    isv = models.DecimalField(max_digits=14, decimal_places=2)
    total = models.DecimalField(max_digits=14, decimal_places=2)

    def __str__(self):
        return f"LibroVenta #{self.id} - Venta {self.venta.id}"