from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                # Solo el admin va al panel
                return redirect('paneladmin:panel')  
            else:
                # Usuarios normales van a productos
                return redirect('clientes:productos')
        else:
            messages.error(request, "Usuario o contraseña incorrecta")
    return render(request, 'usuarios/login.html')

def logout_view(request):
    logout(request)
    return redirect('usuarios:login')



def registro(request):
    if request.method == "POST":
        # Capturamos los datos extra del formulario
        username = request.POST.get("username")
        email = request.POST.get("email")
        first_name = request.POST.get("first_name")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        # Validamos que las contraseñas coincidan
        if password1 != password2:
            messages.error(request, "Las contraseñas no coinciden.")
            return render(request, "usuarios/registro.html")

        # Verificamos que no exista el usuario
        if User.objects.filter(username=username).exists():
            messages.error(request, "El usuario ya existe.")
            return render(request, "usuarios/registro.html")

        # Creamos el usuario
        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            password=password1
        )
        user.save()

        messages.success(request, "Registro correcto. Ahora puedes iniciar sesión.")
        return redirect("usuarios:login")  # Redirige al login

    return render(request, "usuarios/registro.html")

from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from django.shortcuts import render, redirect
from django.contrib import messages

def olvide_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        try:
            user = User.objects.get(email=email)
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            link = request.build_absolute_uri(f"/usuarios/restablecer/{uid}/{token}/")

            # Renderizamos plantilla HTML
            html_content = render_to_string("email/restablecer_contraseña.html", {"link": link})

            # Enviamos correo
            email_message = EmailMultiAlternatives(
                "Restablecer contraseña | OLEO",
                "vanessaserrano.t1@gmail.com>",
                [email]
            )
            email_message.attach_alternative(html_content, "text/html")
            email_message.send(fail_silently=False)

            messages.success(request, "Se ha enviado un enlace a tu correo.")
        except User.DoesNotExist:
            messages.error(request, "No existe un usuario con ese correo.")
    return render(request, "usuarios/olvide_contraseña.html")

from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str

def restablecer_password(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        user = None
    if user is not None and default_token_generator.check_token(user, token):
        if request.method == "POST":
            password1 = request.POST.get("password1")
            password2 = request.POST.get("password2")
            if password1 != password2:
                messages.error(request, "Las contraseñas no coinciden.")
            else:
                user.set_password(password1)
                user.save()
                messages.success(request, "Contraseña restablecida correctamente.")
                return redirect("usuarios:login")
        return render(request, "usuarios/restablecer_contraseña.html", {"uid": uid, "token": token})
    else:
        messages.error(request, "El enlace no es válido o ha expirado.")
        return redirect("usuarios:olvide_password")
