from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Lead


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Devuelve access, refresh y el objeto 'usuario' con su rol
    según el Contrato de API.
    """
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user

        if user.is_superuser or user.groups.filter(name__iexact="Administrador").exists():
            rol = "administrador"
        else:
            rol = "vendedor"

        nombre_completo = f"{user.first_name} {user.last_name}".strip() or user.username

        data["usuario"] = {
            "id": user.id,
            "username": user.username,
            "nombre": nombre_completo,
            "rol": rol,
        }
        return data


class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = [
            "id",
            "nombre",
            "correo",
            "telefono",
            "interes",
            "mensaje",
            "fuente",
            "estado",
            "asignado_a",
            "creado_en",
            "actualizado_en",
        ]
        read_only_fields = ["id", "creado_en", "actualizado_en"]
        extra_kwargs = {
            "nombre": {
                "required": True,
                "allow_blank": False,
                "error_messages": {
                    "required": "Este campo es obligatorio.",
                    "blank": "El nombre no puede estar vacío.",
                    "max_length": "El nombre no puede exceder los 150 caracteres.",
                },
            },
            "correo": {
                "required": True,
                "allow_blank": False,
                "error_messages": {
                    "required": "Este campo es obligatorio.",
                    "blank": "Este campo es obligatorio.",
                    "invalid": "Ingrese un correo electrónico válido.",
                },
            },
            "telefono": {
                "required": True,
                "allow_blank": False,
                "error_messages": {
                    "required": "Este campo es obligatorio.",
                    "blank": "El teléfono no puede estar vacío.",
                },
            },
            "interes": {
                "required": True,
                "allow_blank": False,
                "error_messages": {
                    "required": "Este campo es obligatorio.",
                    "blank": "El producto de interés es obligatorio.",
                },
            },
            "fuente": {
                "required": True,
                "error_messages": {
                    "required": "Este campo es obligatorio.",
                    "invalid_choice": "La fuente seleccionada no es válida.",
                },
            },
            "estado": {
                "error_messages": {
                    "invalid_choice": "El estado seleccionado no es válido.",
                },
            },
        }

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["asignado_a"] = instance.asignado_a.username if instance.asignado_a else None
        return rep