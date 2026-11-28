from django.db.models import Q
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Lead
from .serializers import CustomTokenObtainPairSerializer, LeadSerializer


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    """GET /api/health/ - Verifica que el servicio está activo."""
    return Response({"status": "ok"}, status=status.HTTP_200_OK)


class CustomTokenObtainPairView(TokenObtainPairView):
    """POST /api/auth/token/ - Inicia sesión y devuelve token JWT + datos de usuario."""
    serializer_class = CustomTokenObtainPairSerializer


class LeadListCreateView(generics.ListCreateAPIView):
    """
    GET /api/leads/?estado=&fuente=&q= -> Lista y filtra leads.
    POST /api/leads/ -> Registra un nuevo lead (estado inicial 'nuevo').
    """
    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Lead.objects.all()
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


class LeadRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    """
    GET /api/leads/{id}/ -> Consulta el detalle de un lead.
    PUT /api/leads/{id}/ -> Edita los datos de un lead.
    """
    queryset = Lead.objects.all()
    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated]