from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path("index", views.index, name="index"),
    path('agendar_cita/', views.agendar_cita, name='agendar_cita'),
    path('servicios/', views.servicios, name='servicios'),
    path('productos/', views.productos_venta, name='productos'),
]

