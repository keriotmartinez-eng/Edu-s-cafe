from django.db import transaction
from django.db.models import Q, Count
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Lead, Interaccion
from .permissions import (
    es_administrador,
    leads_visibles,
    PermisoAsignacion,
    PermisoSeguimiento
)
from .serializers import (
    CustomTokenObtainPairSerializer,
    LeadSerializer,
    EstadoLeadSerializer,
    InteraccionSerializer
)


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    return Response({"status": "ok"})


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class LeadListCreateView(generics.ListCreateAPIView):
    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated, PermisoAsignacion]

    def get_queryset(self):
        queryset = leads_visibles(self.request.user)

        estado = self.request.query_params.get("estado")
        fuente = self.request.query_params.get("fuente")
        q = self.request.query_params.get("q")

        if estado:
            queryset = queryset.filter(estado=estado)

        if fuente:
            queryset = queryset.filter(fuente=fuente)

        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q)
                | Q(correo__icontains=q)
                | Q(interes__icontains=q)
                | Q(telefono__icontains=q)
            )

        return queryset

    def perform_create(self, serializer):
        if es_administrador(self.request.user):
            serializer.save(estado=Lead.Estado.NUEVO)
        else:
            serializer.save(
                estado=Lead.Estado.NUEVO,
                asignado_a=self.request.user
            )


class LeadRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated, PermisoAsignacion]

    def get_queryset(self):
        return leads_visibles(self.request.user)


@api_view(["PATCH"])
@permission_classes([IsAuthenticated])
@transaction.atomic
def cambiar_estado(request, pk):
    lead = get_object_or_404(
        leads_visibles(request.user).select_for_update(),
        pk=pk
    )

    if not PermisoSeguimiento().has_object_permission(request, None, lead):
        raise PermissionDenied(PermisoSeguimiento.message)

    serializer = EstadoLeadSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    nuevo_estado = serializer.validated_data["estado"]

    transiciones = {
        "nuevo": ["contactado", "perdido"],
        "contactado": ["cotizado", "perdido"],
        "cotizado": ["ganado", "perdido"],
        "ganado": [],
        "perdido": []
    }

    estado_anterior = lead.estado

    if nuevo_estado not in transiciones.get(estado_anterior, []):
        return Response(
            {"estado": "La transición no está permitida."},
            status=status.HTTP_400_BAD_REQUEST
        )

    lead.estado = nuevo_estado
    lead.save(update_fields=["estado", "actualizado_en"])

    Interaccion.objects.create(
        lead=lead,
        tipo=Interaccion.Tipo.CAMBIO_ESTADO,
        nota=f"Estado cambiado de {estado_anterior} a {nuevo_estado}.",
        fecha=timezone.now(),
        registrado_por=request.user
    )

    return Response(LeadSerializer(lead).data)


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
@transaction.atomic
def interacciones(request, pk):
    queryset = leads_visibles(request.user)

    if request.method == "POST":
        queryset = queryset.select_for_update()

    lead = get_object_or_404(queryset, pk=pk)

    if request.method == "GET":
        historial = lead.interacciones.all()
        serializer = InteraccionSerializer(historial, many=True)
        return Response(serializer.data)

    if not PermisoSeguimiento().has_object_permission(request, None, lead):
        raise PermissionDenied(PermisoSeguimiento.message)

    serializer = InteraccionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    serializer.save(
        lead=lead,
        registrado_por=request.user
    )

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def metricas(request):
    if es_administrador(request.user):
        leads = Lead.objects.all()
    else:
        leads = Lead.objects.filter(asignado_a=request.user)

    total = leads.count()

    ganados = leads.filter(
        estado=Lead.Estado.GANADO
    ).count()

    por_estado = {
        valor: 0 for valor in Lead.Estado.values
    }

    por_fuente = {
        valor: 0 for valor in Lead.Fuente.values
    }

    for registro in leads.values("estado").annotate(total=Count("id")):
        por_estado[registro["estado"]] = registro["total"]

    for registro in leads.values("fuente").annotate(total=Count("id")):
        por_fuente[registro["fuente"]] = registro["total"]

    tasa_conversion = round(
        (ganados / total) * 100, 2
    ) if total else 0.0

    return Response({
        "total_leads": total,
        "leads_por_estado": por_estado,
        "leads_por_fuente": por_fuente,
        "tasa_conversion": tasa_conversion
    })