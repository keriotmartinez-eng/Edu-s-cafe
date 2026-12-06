from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Lead, Interaccion


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user

        if user.is_superuser or user.groups.filter(name__iexact="Administrador").exists():
            rol = "administrador"
        else:
            rol = "vendedor"

        data["usuario"] = {
            "id": user.id,
            "username": user.username,
            "nombre": user.get_full_name() or user.username,
            "rol": rol
        }

        return data


class LeadSerializer(serializers.ModelSerializer):
    asignado_a = serializers.SlugRelatedField(
        slug_field="username",
        queryset=get_user_model().objects.all(),
        required=False,
        allow_null=True
    )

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
            "actualizado_en"
        ]

        read_only_fields = [
            "id",
            "estado",
            "creado_en",
            "actualizado_en"
        ]

        extra_kwargs = {
            "nombre": {
                "required": True,
                "allow_blank": False
            },
            "correo": {
                "required": True,
                "allow_blank": False
            },
            "telefono": {
                "required": True,
                "allow_blank": False
            },
            "interes": {
                "required": True,
                "allow_blank": False
            },
            "fuente": {
                "required": True
            }
        }


class EstadoLeadSerializer(serializers.Serializer):
    estado = serializers.ChoiceField(
        choices=Lead.Estado.choices,
        error_messages={
            "required": "El estado es obligatorio.",
            "invalid_choice": "El estado seleccionado no es válido."
        }
    )


class InteraccionSerializer(serializers.ModelSerializer):
    registrado_por = serializers.CharField(
        source="registrado_por.username",
        read_only=True
    )

    class Meta:
        model = Interaccion
        fields = [
            "id",
            "lead",
            "tipo",
            "nota",
            "fecha",
            "registrado_por"
        ]

        read_only_fields = [
            "id",
            "lead",
            "registrado_por"
        ]

    def validate_tipo(self, value):
        if value == Interaccion.Tipo.CAMBIO_ESTADO:
            raise serializers.ValidationError(
                "Este tipo de interacción se registra automáticamente."
            )

        return value