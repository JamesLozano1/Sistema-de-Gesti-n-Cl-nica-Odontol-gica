from django.db import models
from pacientes.models import Paciente
from citas.models import Cita


class HistoriaClinica(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    cita = models.ForeignKey(Cita, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    descripcion = models.TextField()
    tratamiento = models.TextField()

    def __str__(self):
        return f"Historia de {self.paciente} - {self.fecha}"
