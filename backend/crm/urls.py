from django.urls import path
from .views import (
    CustomTokenObtainPairView,
    LeadListCreateView,
    LeadRetrieveUpdateView,
    health_check,
)

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("auth/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("leads/", LeadListCreateView.as_view(), name="lead-list-create"),
    path("leads/<int:pk>/", LeadRetrieveUpdateView.as_view(), name="lead-detail-update"),
]