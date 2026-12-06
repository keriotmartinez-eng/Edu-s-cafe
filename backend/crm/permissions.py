from django.db.models import Q
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Lead


def es_administrador(user):
    return user.is_authenticated and (
        user.is_superuser
        or user.groups.filter(name__iexact="Administrador").exists()
    )


def leads_visibles(user):
    if es_administrador(user):
        return Lead.objects.all()

    return Lead.objects.filter(
        Q(asignado_a=user) | Q(asignado_a__isnull=True)
    )


class PermisoAsignacion(BasePermission):
    message = "No tienes permiso para asignar leads."

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        if es_administrador(request.user):
            return True

        return "asignado_a" not in request.data


class PermisoSeguimiento(BasePermission):
    message = "Solo puedes dar seguimiento a tus leads asignados."

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        return (
            es_administrador(request.user)
            or obj.asignado_a_id == request.user.id
        )