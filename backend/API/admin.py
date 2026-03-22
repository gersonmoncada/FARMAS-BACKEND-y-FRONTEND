from django.contrib import admin
from .models import (
    Categoria, UnidadMedida, Producto, Lote,
    Proveedor, Cliente,
    Compra, DetalleCompra,
    Venta, DetalleVenta,
    MovimientoInventario,
    LibroCompra, LibroVenta
)

admin.site.register(Categoria)
admin.site.register(UnidadMedida)
admin.site.register(Producto)
admin.site.register(Lote)
admin.site.register(Proveedor)
admin.site.register(Cliente)
admin.site.register(Compra)
admin.site.register(DetalleCompra)
admin.site.register(Venta)
admin.site.register(DetalleVenta)
admin.site.register(MovimientoInventario)
admin.site.register(LibroCompra)
admin.site.register(LibroVenta)

