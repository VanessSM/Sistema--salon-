from django.urls import path
from . import views

app_name = 'paneladmin'

urlpatterns = [
    path('panel/', views.panel, name='panel'),
    path('inventario/', views.inventario, name='inventario'),
    path('productos_venta/', views.productos_venta, name='productos_venta'),
    path('agregar_producto/', views.agregar_producto, name='agregar_producto'),
    path('editar/<int:id>/', views.editar_producto, name='editar_producto'),
    path('eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),
]
