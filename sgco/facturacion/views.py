from django.shortcuts import render, redirect
from .models import Factura
from django import forms


class FacturaForm(forms.ModelForm):
    class Meta:
        model = Factura
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        cita = cleaned_data.get('cita')

        if cita and cita.estado != 'atendida':
            raise forms.ValidationError(
                "Solo se puede facturar una cita atendida"
            )


def lista_facturas(request):
    facturas = Factura.objects.all().order_by('-fecha')
    return render(request, 'facturacion/lista.html', {'facturas': facturas})


def crear_factura(request):
    if request.method == 'POST':
        form = FacturaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_facturas')
    else:
        form = FacturaForm()

    return render(request, 'facturacion/crear.html', {'form': form})
