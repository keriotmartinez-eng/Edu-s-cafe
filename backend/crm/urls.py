from django.urls import path
from .views import (
    CustomTokenObtainPairView,
    LeadListCreateView,
    LeadRetrieveUpdateView,
    health_check,
    cambiar_estado,
    interacciones,
    metricas
)

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("auth/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("leads/", LeadListCreateView.as_view(), name="lead-list-create"),
    path("leads/<int:pk>/", LeadRetrieveUpdateView.as_view(), name="lead-detail-update"),
    path("leads/<int:pk>/estado/", cambiar_estado, name="lead-estado"),
    path("leads/<int:pk>/interacciones/", interacciones, name="lead-interacciones"),
    path("metricas/", metricas, name="metricas"),
]