
# Create your models here.
from django.db import models
from pacientes.models import Paciente


from django.core.exceptions import ValidationError


class Cita(models.Model):
    ESTADO_CHOICES = [
        ('agendada', 'Agendada'),
        ('atendida', 'Atendida'),
        ('cancelada', 'Cancelada'),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()
    motivo = models.CharField(max_length=200)
    estado = models.CharField(
        max_length=20, choices=ESTADO_CHOICES, default='agendada')

    def clean(self):
        if Cita.objects.filter(
            fecha=self.fecha,
            hora=self.hora,
            estado='agendada'
        ).exclude(id=self.id).exists():
            raise ValidationError("Ya existe una cita en ese horario.")

    def __str__(self):
        return f"{self.paciente} - {self.fecha} {self.hora}"
