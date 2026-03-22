from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CategoriaViewSet, UnidadMedidaViewSet, ProductoViewSet, LoteViewSet,
    ProveedorViewSet, ClienteViewSet,
    OperacionesViewSet, AlertasViewSet, MovimientosViewSet,LibroCompraViewSet, LibroVentaViewSet, ReportesViewSet,
    CompraViewSet, VentaViewSet, MeView
)

router = DefaultRouter()
router.register(r"categorias", CategoriaViewSet)
router.register(r"unidades", UnidadMedidaViewSet)
router.register(r"productos", ProductoViewSet)
router.register(r"lotes", LoteViewSet)
router.register(r"proveedores", ProveedorViewSet)
router.register(r"clientes", ClienteViewSet)
router.register(r"compras", CompraViewSet, basename="compras")
router.register(r"ventas", VentaViewSet, basename="ventas")
router.register(r"operaciones", OperacionesViewSet, basename="operaciones")
router.register(r"alertas", AlertasViewSet, basename="alertas")
router.register(r"movimientos", MovimientosViewSet, basename="movimientos")
router.register(r"libro-compras", LibroCompraViewSet, basename="libro-compras")
router.register(r"libro-ventas", LibroVentaViewSet, basename="libro-ventas")
router.register(r"reportes", ReportesViewSet, basename="reportes")

urlpatterns = [
    path("", include(router.urls)),path("me/", MeView.as_view(), name="api-me"),
]
