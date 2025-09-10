from django.urls import path
from . import views as v

urlpatterns = [
    # Categoría
    path("categorias/", v.categoria_list, name="categoria_list"),
    path("categorias/nueva/", v.categoria_create, name="categoria_create"),
    path("categorias/<int:pk>/editar/", v.categoria_update, name="categoria_update"),
    path("categorias/<int:pk>/eliminar/", v.categoria_delete, name="categoria_delete"),

    # Autor
    path("autores/", v.autor_list, name="autor_list"),
    path("autores/nuevo/", v.autor_create, name="autor_create"),
    path("autores/<int:pk>/editar/", v.autor_update, name="autor_update"),
    path("autores/<int:pk>/eliminar/", v.autor_delete, name="autor_delete"),

    # Editorial
    path("editoriales/", v.editorial_list, name="editorial_list"),
    path("editoriales/nueva/", v.editorial_create, name="editorial_create"),
    path("editoriales/<int:pk>/editar/", v.editorial_update, name="editorial_update"),
    path("editoriales/<int:pk>/eliminar/", v.editorial_delete, name="editorial_delete"),

    # Libro
    path("", v.libro_list, name="libro_list"),
    path("libros/nuevo/", v.libro_create, name="libro_create"),
    path("libros/<int:pk>/", v.libro_detail, name="libro_detail"),
    path("libros/<int:pk>/editar/", v.libro_update, name="libro_update"),
    path("libros/<int:pk>/eliminar/", v.libro_delete, name="libro_delete"),
]
