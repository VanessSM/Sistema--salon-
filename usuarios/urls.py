# usuarios/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('registro_admin/', views.registro_admin, name='registro_admin'),
    # Puedes agregar las otras rutas de usuarios aquí más tarde
]