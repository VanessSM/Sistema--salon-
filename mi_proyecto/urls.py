from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('clientes/', include('clientes.urls')),
    path('paneladmin/', include('paneladmin.urls')),
    path('usuarios/', include('usuarios.urls', namespace='usuarios')),
]



# 👇 Esto sirve para mostrar imágenes subidas (MEDIA_URL) en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)