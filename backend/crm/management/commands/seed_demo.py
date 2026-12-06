import os
from datetime import timedelta

from django.contrib.auth.models import User, Group
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from crm.models import Lead, Interaccion


class Command(BaseCommand):
    help = "Generar datos de demostracion para Edu's Cafe"

    @transaction.atomic
    def handle(self, *args, **options):
        admin_password = os.getenv("DEMO_ADMIN_PASSWORD")
        vendor_password = os.getenv("DEMO_VENDOR_PASSWORD")

        if not admin_password or not vendor_password:
            raise CommandError("Faltan las contraseñas de demostración.")

        grupo_admin, _ = Group.objects.get_or_create(
            name="Administrador"
        )

        grupo_vendedor, _ = Group.objects.get_or_create(
            name="Vendedor"
        )

        admin, creado = User.objects.get_or_create(
            username="admin_demo",
            defaults={"first_name": "Administrador"}
        )

        if creado:
            admin.set_password(admin_password)
            admin.save()

        admin.groups.add(grupo_admin)

        vendedores = []

        for numero in range(1, 3):
            vendedor, creado = User.objects.get_or_create(
                username=f"vendedor_demo{numero}",
                defaults={"first_name": f"Vendedor {numero}"}
            )

            if creado:
                vendedor.set_password(vendor_password)
                vendedor.save()

            vendedor.groups.add(grupo_vendedor)
            vendedores.append(vendedor)

        nombres = [
            "Ana López",
            "Carlos Pérez",
            "María García",
            "José Martínez",
            "Lucía Hernández",
            "Pedro Rodríguez",
            "Sofía Morales",
            "Luis Ramírez",
            "Valeria Castillo",
            "Daniel Gómez",
            "Andrea Ruiz",
            "Miguel Torres",
            "Camila Flores",
            "David Sánchez",
            "Gabriela Mendoza",
            "Javier Reyes",
            "Paola Cruz",
            "Fernando Díaz",
            "Isabel Vargas",
            "Diego Navarro"
        ]

        intereses = [
            "Pastel de chocolate",
            "Pastel de cumpleaños",
            "Cupcakes personalizados",
            "Galletas artesanales",
            "Pastel de tres leches",
            "Postres para eventos",
            "Brownies",
            "Pastel de bodas",
            "Cheesecake",
            "Pan artesanal"
        ]

        estados = list(Lead.Estado.values)
        fuentes = list(Lead.Fuente.values)

        tipos = [
            Interaccion.Tipo.LLAMADA,
            Interaccion.Tipo.WHATSAPP,
            Interaccion.Tipo.CORREO,
            Interaccion.Tipo.REUNION
        ]

        for i, nombre in enumerate(nombres):
            vendedor = vendedores[i % 2]
            estado = estados[i % len(estados)]
            interes = intereses[i % len(intereses)]

            lead, creado = Lead.objects.get_or_create(
                correo=f"cliente{i + 1}@example.com",
                defaults={
                    "nombre": nombre,
                    "telefono": f"0000{i + 1:04d}",
                    "interes": interes,
                    "mensaje": f"Solicitud de información sobre {interes}.",
                    "fuente": fuentes[i % len(fuentes)],
                    "estado": estado,
                    "asignado_a": vendedor if i % 5 != 0 else None
                }
            )

            if creado and estado != Lead.Estado.NUEVO:
                Interaccion.objects.create(
                    lead=lead,
                    tipo=tipos[i % len(tipos)],
                    nota=f"Seguimiento al cliente interesado en {interes}.",
                    fecha=timezone.now() - timedelta(days=i),
                    registrado_por=vendedor
                )

        self.stdout.write(
            self.style.SUCCESS(
                "Datos de demostración generados correctamente."
            )
        )