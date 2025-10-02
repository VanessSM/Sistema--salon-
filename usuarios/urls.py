from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'usuarios'

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path('registro/', views.registro, name='registro'),
    path("olvide/", auth_views.PasswordResetView.as_view(
        template_name="usuarios/olvide_password.html",
        email_template_name="usuarios/email/restablecer_contraseña.html",
        subject_template_name="usuarios/email/subject.txt",
        success_url="/usuarios/olvide/hecho/"
    ), name="olvide_password"),

    path("olvide/hecho/", auth_views.PasswordResetDoneView.as_view(
        template_name="usuarios/olvide_hecho.html"
    ), name="password_reset_done"),

    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="usuarios/restablecer_password.html",
        success_url="/usuarios/reset/completo/"
    ), name="password_reset_confirm"),

    path("reset/completo/", auth_views.PasswordResetCompleteView.as_view(
        template_name="usuarios/reset_completo.html"
    ), name="password_reset_complete"),
]


