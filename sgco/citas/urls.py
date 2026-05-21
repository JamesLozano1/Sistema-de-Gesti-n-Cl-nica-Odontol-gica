from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_citas, name='lista_citas'),
    path('crear/', views.crear_cita, name='crear_cita'),
    path('atender/<int:cita_id>/', views.atender_cita, name='atender_cita'),
]
