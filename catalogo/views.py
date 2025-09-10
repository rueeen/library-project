from django.shortcuts import get_object_or_404, redirect, render
from .models import Categoria, Autor, Editorial, Libro
from .forms import CategoriaForm, AutorForm, EditorialForm, LibroForm
from django.contrib import messages

# ---------- CATEGORIA ----------
def categoria_list(request):
    categorias = Categoria.objects.all().order_by("nombre")
    return render(request, "catalogo/categoria_list.html", {"categorias": categorias})

def categoria_create(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría creada correctamente")
            return redirect("categoria_list")
    return render(request, "catalogo/categoria_form.html", {"form": form, "accion": "Crear"})

def categoria_update(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Categoría actualizada correctamente")
        return redirect("categoria_list")
    return render(request, "catalogo/categoria_form.html", {"form": form, "accion": "Editar"})

def categoria_delete(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        categoria.delete()
        messages.success(request, 'Categoría eliminada')
        return redirect("categoria_list")
    return render(request, "catalogo/categoria_confirm_delete.html", {"obj": categoria})

# ---------- AUTOR ----------
def autor_list(request):
    autores = Autor.objects.all().order_by("apellido", "nombre")
    return render(request, "catalogo/autor_list.html", {"autores": autores})

def autor_create(request):
    form = AutorForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("autor_list")
    return render(request, "catalogo/autor_form.html", {"form": form, "accion": "Crear"})

def autor_update(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    form = AutorForm(request.POST or None, instance=autor)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("autor_list")
    return render(request, "catalogo/autor_form.html", {"form": form, "accion": "Editar"})

def autor_delete(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        autor.delete()
        return redirect("autor_list")
    return render(request, "catalogo/autor_confirm_delete.html", {"obj": autor})

# ---------- EDITORIAL ----------
def editorial_list(request):
    editoriales = Editorial.objects.all().order_by("nombre")
    return render(request, "catalogo/editorial_list.html", {"editoriales": editoriales})

def editorial_create(request):
    form = EditorialForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("editorial_list")
    return render(request, "catalogo/editorial_form.html", {"form": form, "accion": "Crear"})

def editorial_update(request, pk):
    editorial = get_object_or_404(Editorial, pk=pk)
    form = EditorialForm(request.POST or None, instance=editorial)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("editorial_list")
    return render(request, "catalogo/editorial_form.html", {"form": form, "accion": "Editar"})

def editorial_delete(request, pk):
    editorial = get_object_or_404(Editorial, pk=pk)
    if request.method == "POST":
        editorial.delete()
        return redirect("editorial_list")
    return render(request, "catalogo/editorial_confirm_delete.html", {"obj": editorial})

# ---------- LIBRO ----------
def libro_list(request):
    libros = Libro.objects.select_related("autor", "categoria", "editorial").all().order_by("titulo")
    return render(request, "catalogo/libro_list.html", {"libros": libros})

def libro_detail(request, pk):
    libro = get_object_or_404(Libro.objects.select_related("autor", "categoria", "editorial"), pk=pk)
    return render(request, "catalogo/libro_detail.html", {"libro": libro})

def libro_create(request):
    form = LibroForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        libro = form.save()
        return redirect("libro_detail", pk=libro.pk)
    return render(request, "catalogo/libro_form.html", {"form": form, "accion": "Crear"})

def libro_update(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    form = LibroForm(request.POST or None, request.FILES or None, instance=libro)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("libro_detail", pk=pk)
    return render(request, "catalogo/libro_form.html", {"form": form, "accion": "Editar"})

def libro_delete(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == "POST":
        libro.delete()
        return redirect("libro_list")
    return render(request, "catalogo/libro_confirm_delete.html", {"obj": libro})
