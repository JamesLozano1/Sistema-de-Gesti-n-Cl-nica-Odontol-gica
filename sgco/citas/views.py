from django.shortcuts import render, redirect
from .models import Cita
from django import forms
from django.shortcuts import get_object_or_404
from django.core.exceptions import ValidationError


class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = '__all__'


def lista_citas(request):
    citas = Cita.objects.all()
    return render(request, 'citas/lista.html', {'citas': citas})


def crear_cita(request):
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            cita = form.save(commit=False)
            try:
                cita.full_clean()
                cita.save()
                return redirect('lista_citas')
            except ValidationError as e:
                form.add_error(None, e)
    else:
        form = CitaForm()

    return render(request, 'citas/crear.html', {'form': form})


def atender_cita(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id)
    cita.estado = 'atendida'
    cita.save()
    return redirect('lista_citas')
