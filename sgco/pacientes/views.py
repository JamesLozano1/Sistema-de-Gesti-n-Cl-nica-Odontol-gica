from django.shortcuts import render, redirect
from .models import Paciente
from django import forms

# Formulario


class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = '__all__'

# Vista listar pacientes


def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/lista.html', {'pacientes': pacientes})

# Vista crear paciente


def crear_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_pacientes')
    else:
        form = PacienteForm()

    return render(request, 'pacientes/crear.html', {'form': form})


def lista_pacientes(request):
    query = request.GET.get('q')

    if query:
        pacientes = Paciente.objects.filter(
            nombre__icontains=query
        ) | Paciente.objects.filter(
            apellido__icontains=query
        ) | Paciente.objects.filter(
            cedula__icontains=query
        ) | Paciente.objects.filter(
            telefono__icontains=query
        )
    else:
        pacientes = Paciente.objects.all()

    return render(request, 'pacientes/lista.html', {
        'pacientes': pacientes,
        'query': query
    })
