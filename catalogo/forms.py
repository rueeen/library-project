from django import forms
from .models import Categoria, Autor, Editorial, Libro

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]
        
class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ["nombre", "apellido", "nacionalidad"]

class EditorialForm(forms.ModelForm):
    class Meta:
        model = Editorial
        fields = ["nombre", "sitio_web", "pais"]

class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = [
            "isbn", "titulo", "anio", "edicion", "descripcion", "portada",
            "categoria", "editorial", "autor"
        ]
