from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from .models import Cita, Producto

# -------------------- INDEX --------------------

from django.shortcuts import render

def index(request):
    return render(request, "clientes/index.html")



def inicio(request):
    mensaje_error = None

    if request.method == "POST":
        servicio = request.POST.get('servicio')
        otro_servicio = request.POST.get('otro_servicio', '').strip()
        if servicio == "Otro" and otro_servicio:
            servicio = otro_servicio

        fecha = request.POST.get('fecha')
        hora = request.POST.get('hora')
        nombre = request.POST.get('nombre')
        telefono = request.POST.get('telefono')
        email = request.POST.get('email')

        # Verificar disponibilidad
        if Cita.objects.filter(fecha=fecha, hora=hora).exists():
            mensaje_error = "Esa hora ya está ocupada. Por favor elige otra."
            return render(request, "index.html", {"mensaje_error": mensaje_error})

        # Crear cita
        cita = Cita.objects.create(
            servicio=servicio,
            fecha=fecha,
            hora=hora,
            nombre_cliente=nombre,
            telefono_cliente=telefono,
            email_cliente=email
        )

        # Enviar correos
        try:
            # Correo admin
            send_mail(
                subject="Nueva cita registrada",
                message=f"Cliente: {nombre}\nTeléfono: {telefono}\nCorreo: {email}\nServicio: {servicio}\nFecha: {fecha}\nHora: {hora}",
                from_email="tuemail@example.com",
                recipient_list=["vanessaserrano.t1@gmail.com"],
            )
            # Correo cliente
            send_mail(
                subject="Confirmación de tu cita en OLEO Salón",
                message=f"Hola {nombre},\nTu cita ha sido confirmada:\nServicio: {servicio}\nFecha: {fecha}\nHora: {hora}\n¡Te esperamos!",
                from_email="tuemail@example.com",
                recipient_list=[email],
            )
        except Exception as e:
            print(f"❌ Error enviando correo: {e}")

        return redirect('inicio')

    return render(request, "clientes/index.html", {"mensaje_error": mensaje_error})


# -------------------- AGENDAR CITA (Modal) --------------------
@csrf_exempt  # Solo si usas JS fetch
def agendar_cita(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        servicio = data.get("servicio")
        otro_servicio = data.get("otro_servicio", "").strip()
        if servicio == "Otro" and otro_servicio:
            servicio = otro_servicio

        fecha = data.get("fecha")
        hora = data.get("hora")
        nombre = data.get("nombre")
        telefono = data.get("telefono")
        email = data.get("email")

        if Cita.objects.filter(fecha=fecha, hora=hora).exists():
            return JsonResponse({"status": "error", "message": "Horario no disponible. Selecciona otra fecha u hora."})

        cita = Cita.objects.create(
            servicio=servicio,
            fecha=fecha,
            hora=hora,
            nombre_cliente=nombre,
            telefono_cliente=telefono,
            email_cliente=email
        )

        try:
            send_mail(
                subject="Nueva cita registrada",
                message=f"Cliente: {nombre}\nTeléfono: {telefono}\nCorreo: {email}\nServicio: {servicio}\nFecha: {fecha}\nHora: {hora}",
                from_email="tuemail@example.com",
                recipient_list=["vanessaserrano.t1@gmail.com"],
            )
            send_mail(
                subject="Confirmación de tu cita en OLEO Salón",
                message=f"Hola {nombre},\nTu cita ha sido confirmada:\nServicio: {servicio}\nFecha: {fecha}\nHora: {hora}\n¡Te esperamos!",
                from_email="tuemail@example.com",
                recipient_list=[email],
            )
        except Exception as e:
            print(f"❌ Error enviando correo: {e}")

        return JsonResponse({"status": "success", "message": "¡Cita registrada con éxito!"})

    return JsonResponse({"status": "error", "message": "Método no permitido"})


# -------------------- SERVICIOS --------------------

# Vista para servicios
def servicios(request):
    return render(request, 'clientes/servicios.html')

# app/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def panel(request):
    return render(request, "paneladmin/panel.html")

from django.shortcuts import render
from paneladmin.models import Producto

def productos_venta(request):
    productos = Producto.objects.filter(se_vende=True)
    return render(request, 'clientes/productos_venta.html', {'productos': productos})
