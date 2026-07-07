from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm

# ── LIST: Ver todos los productos ────────────────────────────────────────────
def lista_productos(request):
    """Página pública: muestra productos publicados. 
       Si el usuario está autenticado, también ve los suyos sin publicar."""
    if request.user.is_authenticated:
        productos = Producto.objects.filter(autor=request.user)
    else:
        productos = Producto.objects.filter(publicado=True)
    return render(request, 'web/lista.html', {'productos': productos})

# ── DETAIL: Ver un producto ────────────────────────────────────────────────
def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    # Solo el autor puede ver sus productos no publicados
    if not producto.publicado and producto.autor != request.user:
        messages.error(request, 'Este producto no está disponible.')
        return redirect('lista_productos')
    return render(request, 'web/detalle.html', {'producto': producto})

# ── CREATE: Crear producto ────────────────────────────────────────────────
@login_required  # solo usuarios autenticados pueden crear
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save(commit=False)  # no guarda aún en BD
            producto.autor = request.user       # asigna el usuario actual
            producto.save()
            messages.success(request, '¡Producto creado exitosamente!')
            return redirect('detalle_producto', pk=producto.pk)
    else:
        form = ProductoForm()
    return render(request, 'web/form.html', {'form': form, 'accion': 'Crear'})

# ── UPDATE: Editar producto ────────────────────────────────────────────────
@login_required
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk, autor=request.user)  # solo el autor puede editar
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Producto actualizado!')
            return redirect('detalle_producto', pk=producto.pk)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'web/form.html', {'form': form, 'accion': 'Editar', 'producto': producto})

# ── DELETE: Eliminar producto ──────────────────────────────────────────────
@login_required
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk, autor=request.user)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado.')
        return redirect('lista_productos')
    return render(request, 'web/confirmar_eliminar.html', {'producto': producto})

