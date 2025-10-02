from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm
from django.contrib.auth.decorators import login_required


@login_required
def panel(request):
    return render(request, "paneladmin/panel.html")




# Dashboard principal
def panel(request):
    return render(request, "paneladmin/panel.html")


# paneladmin/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto

def inventario(request):
    productos = Producto.objects.all()

    # Crear producto
    if request.method == "POST" and "guardar_producto" in request.POST:
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        se_vende = request.POST.get("se_vende") == "on"
        categoria = request.POST.get("categoria") if se_vende else ""
        precio = request.POST.get("precio") if se_vende else 0
        stock = request.POST.get("stock")
        imagen = request.FILES.get("imagen")

        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            categoria=categoria,
            stock=stock,
            precio=precio,
            se_vende=se_vende,
            imagen=imagen
        )
        return redirect("paneladmin:inventario")

    # Editar producto
    if request.method == "POST" and "editar_producto" in request.POST:
        prod_id = request.POST.get("producto_id")
        producto = get_object_or_404(Producto, id=prod_id)

        producto.nombre = request.POST.get("nombre")
        producto.descripcion = request.POST.get("descripcion")
        producto.se_vende = request.POST.get("se_vende") == "on"
        if producto.se_vende:
            producto.categoria = request.POST.get("categoria")
            producto.precio = request.POST.get("precio")
        else:
            producto.categoria = ""
            producto.precio = 0
        producto.stock = request.POST.get("stock")
        if request.FILES.get("imagen"):
            producto.imagen = request.FILES.get("imagen")
        producto.save()
        return redirect("paneladmin:inventario")

    # Eliminar producto
    if request.method == "POST" and "eliminar_producto" in request.POST:
        prod_id = request.POST.get("producto_id")
        producto = get_object_or_404(Producto, id=prod_id)
        producto.delete()
        return redirect("paneladmin:inventario")

    return render(request, "paneladmin/inventario.html", {"productos": productos})


# Productos a la venta
def productos_venta(request):
    productos = Producto.objects.filter(se_vende=True)
    return render(request, "paneladmin/productos_venta.html", {'productos': productos})

# Agregar producto
def agregar_producto(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        categoria = request.POST.get("categoria")
        stock = request.POST.get("stock")
        precio = request.POST.get("precio")
        se_vende = True if request.POST.get("se_vende") else False
        imagen = request.FILES.get("imagen")

        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            categoria=categoria,
            stock=stock,
            precio=precio,
            se_vende=se_vende,
            imagen=imagen
        )
        messages.success(request, "Producto agregado correctamente.")
    return redirect("paneladmin:inventario")

# Editar producto
def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == "POST":
        producto.nombre = request.POST.get("nombre")
        producto.descripcion = request.POST.get("descripcion")
        producto.categoria = request.POST.get("categoria")
        producto.stock = request.POST.get("stock")
        producto.precio = request.POST.get("precio")
        producto.se_vende = True if request.POST.get("se_vende") else False
        if request.FILES.get("imagen"):
            producto.imagen = request.FILES.get("imagen")
        producto.save()
        messages.success(request, "Producto actualizado correctamente.")
        return redirect("paneladmin:inventario")

    return render(request, "paneladmin/editar_producto.html", {'producto': producto})

# Eliminar producto
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    messages.success(request, "Producto eliminado correctamente.")
    return redirect("paneladmin:inventario")
