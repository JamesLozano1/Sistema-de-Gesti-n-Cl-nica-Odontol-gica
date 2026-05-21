from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_historias, name='lista_historias'),
    path('crear/', views.crear_historia, name='crear_historia'),
]
