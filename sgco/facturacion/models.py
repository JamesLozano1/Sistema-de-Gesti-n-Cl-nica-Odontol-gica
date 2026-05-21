from django.db import models
from pacientes.models import Paciente
from citas.models import Cita


class Factura(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    cita = models.OneToOneField(Cita, on_delete=models.CASCADE)

    fecha = models.DateTimeField(auto_now_add=True)
    servicio = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Factura {self.id} - {self.paciente}"
