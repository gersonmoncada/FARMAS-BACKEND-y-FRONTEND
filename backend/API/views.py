from datetime import timedelta
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum
from rest_framework.views import APIView

from .models import Categoria, UnidadMedida, Producto, Lote, Proveedor, Cliente, Compra, Venta, MovimientoInventario, LibroCompra, LibroVenta
from .serializers import (
     CategoriaSerializer, UnidadMedidaSerializer, ProductoSerializer, LoteSerializer,
    ProveedorSerializer, ClienteSerializer,
    CompraCreateSerializer, VentaCreateSerializer,
    CompraSerializer, VentaSerializer,
    MovimientoInventarioSerializer,
    CompraDetalleSerializer, VentaDetalleSerializer,
    LibroCompraSerializer, LibroVentaSerializer,DevolucionCreateSerializer,AjusteCreateSerializer,MeSerializer
)
from .services.inventario import crear_compra, crear_venta_fefo, crear_ajuste, crear_devolucion


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all().order_by("id")
    serializer_class = CategoriaSerializer
    search_fields = ["nombre"]
    ordering_fields = ["id", "nombre"]
    ordering = ["id"]

class UnidadMedidaViewSet(viewsets.ModelViewSet):
    queryset = UnidadMedida.objects.all().order_by("id")
    serializer_class = UnidadMedidaSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.select_related("categoria", "unidad").prefetch_related("lotes").all().order_by("id")
    serializer_class = ProductoSerializer
    filterset_fields = ["categoria", "unidad", "activo"]
    search_fields = ["nombre", "codigo_barra"]
    ordering_fields = ["id", "nombre", "precio_venta", "precio_costo", "created_at"]
    ordering = ["id"]

    def destroy(self, request, *args, **kwargs):
        producto = self.get_object()
        producto.activo = False
        producto.save()
        return Response({"detail": "Producto desactivado correctamente."}, status=status.HTTP_200_OK)

    @action(detail=False, methods=["get"])
    def stock(self, request):
        data = []
        for p in Producto.objects.prefetch_related("lotes").all():
            stock = sum(l.cantidad_disponible for l in p.lotes.all())
            data.append({
                "producto_id": p.id,
                "producto": p.nombre,
                "stock": stock,
                "stock_minimo": p.stock_minimo
            })
        return Response(data)


class LoteViewSet(viewsets.ModelViewSet):
    queryset = Lote.objects.select_related("producto").all().order_by("fecha_vencimiento")
    serializer_class = LoteSerializer
    filterset_fields = ["producto", "fecha_vencimiento"]
    search_fields = ["numero_lote", "producto__nombre"]
    ordering_fields = ["id", "fecha_vencimiento", "cantidad_disponible"]
    ordering = ["fecha_vencimiento"]


class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all().order_by("id")
    serializer_class = ProveedorSerializer
    search_fields = ["nombre", "contacto", "telefono"]
    ordering_fields = ["id", "nombre", "created_at"]
    ordering = ["id"]

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by("id")
    serializer_class = ClienteSerializer
    search_fields = ["nombre", "telefono"]
    ordering_fields = ["id", "nombre", "created_at"]
    ordering = ["id"]


class OperacionesViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"], url_path="compras")
    def compras(self, request):
        s = CompraCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        compra = crear_compra(usuario=request.user, **s.validated_data)
        return Response(CompraSerializer(compra).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="ventas")
    def ventas(self, request):
        s = VentaCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        try:
            venta = crear_venta_fefo(usuario=request.user, **s.validated_data)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(VentaSerializer(venta).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="ajustes")
    def ajustes(self, request):
        s = AjusteCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        try:
            mov = crear_ajuste(usuario=request.user, **s.validated_data)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(MovimientoInventarioSerializer(mov).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="devoluciones")
    def devoluciones(self, request):
        s = DevolucionCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        try:
            venta = crear_devolucion(usuario=request.user, **s.validated_data)
        except Exception as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(VentaSerializer(venta).data, status=status.HTTP_201_CREATED)


class AlertasViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"], url_path="vencimientos")
    def vencimientos(self, request):
        hoy = timezone.now().date()
        limite = hoy + timedelta(days=90)
        qs = Lote.objects.filter(fecha_vencimiento__range=(hoy, limite)).order_by("fecha_vencimiento")
        return Response(LoteSerializer(qs, many=True).data)

    @action(detail=False, methods=["get"], url_path="stock-bajo")
    def stock_bajo(self, request):
        data = []
        for p in Producto.objects.all():
            stock = sum(l.cantidad_disponible for l in p.lotes.all())
            if stock <= p.stock_minimo:
                data.append({"producto_id": p.id, "producto": p.nombre, "stock": stock, "stock_minimo": p.stock_minimo})
        return Response(data)


class MovimientosViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MovimientoInventario.objects.select_related("producto", "lote", "usuario").all().order_by("-created_at")
    serializer_class = MovimientoInventarioSerializer

class LibroCompraViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LibroCompra.objects.select_related("compra").all().order_by("-fecha")
    serializer_class = LibroCompraSerializer


class LibroVentaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LibroVenta.objects.select_related("venta").all().order_by("-fecha")
    serializer_class = LibroVentaSerializer


class ReportesViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"], url_path="libro-ventas")
    def libro_ventas(self, request):
        fecha_inicio = request.query_params.get("fecha_inicio")
        fecha_fin = request.query_params.get("fecha_fin")

        qs = LibroVenta.objects.all()

        if fecha_inicio:
            qs = qs.filter(fecha__date__gte=fecha_inicio)
        if fecha_fin:
            qs = qs.filter(fecha__date__lte=fecha_fin)

        totales = qs.aggregate(
            subtotal=Sum("subtotal"),
            isv=Sum("isv"),
            total=Sum("total"),
        )

        return Response({
            "cantidad_registros": qs.count(),
            "totales": {
                "subtotal": totales["subtotal"] or 0,
                "isv": totales["isv"] or 0,
                "total": totales["total"] or 0,
            },
            "resultados": LibroVentaSerializer(qs.order_by("-fecha"), many=True).data
        })

    @action(detail=False, methods=["get"], url_path="libro-compras")
    def libro_compras(self, request):
        fecha_inicio = request.query_params.get("fecha_inicio")
        fecha_fin = request.query_params.get("fecha_fin")

        qs = LibroCompra.objects.all()

        if fecha_inicio:
            qs = qs.filter(fecha__date__gte=fecha_inicio)
        if fecha_fin:
            qs = qs.filter(fecha__date__lte=fecha_fin)

        totales = qs.aggregate(
            subtotal=Sum("subtotal"),
            impuesto=Sum("impuesto"),
            total=Sum("total"),
        )

        return Response({
            "cantidad_registros": qs.count(),
            "totales": {
                "subtotal": totales["subtotal"] or 0,
                "impuesto": totales["impuesto"] or 0,
                "total": totales["total"] or 0,
            },
            "resultados": LibroCompraSerializer(qs.order_by("-fecha"), many=True).data
        })
    
class CompraViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Compra.objects.select_related("proveedor", "usuario").prefetch_related("detalles__producto", "detalles__lote").all().order_by("-fecha")
    serializer_class = CompraDetalleSerializer
    filterset_fields = ["proveedor", "usuario"]
    ordering_fields = ["id", "fecha", "total"]
    ordering = ["-fecha"]


class VentaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Venta.objects.select_related("cliente", "usuario").prefetch_related("detalles__producto", "detalles__lote").all().order_by("-fecha")
    serializer_class = VentaDetalleSerializer
    filterset_fields = ["cliente", "usuario"]
    ordering_fields = ["id", "fecha", "total"]
    ordering = ["-fecha"]

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "is_superuser": user.is_superuser,
            "is_staff": user.is_staff,
            "groups": list(user.groups.values_list("name", flat=True)),
        }

        serializer = MeSerializer(data)
        return Response(serializer.data)