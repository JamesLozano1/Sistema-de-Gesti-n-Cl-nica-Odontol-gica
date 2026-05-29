from django.shortcuts import render, redirect
from .models import HistoriaClinica
from django import forms
from django.contrib.auth.decorators import login_required, user_passes_test


def es_odontologo(user):
    return (
        user.groups.filter(name='Odontologo').exists()
        or user.groups.filter(name='Administrador').exists()
    )


class HistoriaForm(forms.ModelForm):
    class Meta:
        model = HistoriaClinica
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        cita = cleaned_data.get('cita')

        if cita and cita.estado != 'atendida':
            raise forms.ValidationError(
                "Solo se puede registrar historia si la cita fue atendida"
            )


@login_required
def lista_historias(request):
    historias = HistoriaClinica.objects.all().order_by('-fecha')
    return render(request, 'historia/lista.html', {'historias': historias})


@login_required
@user_passes_test(es_odontologo)
def crear_historia(request):
    if request.method == 'POST':
        form = HistoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_historias')
    else:
        form = HistoriaForm()

    return render(request, 'historia/crear.html', {'form': form})
