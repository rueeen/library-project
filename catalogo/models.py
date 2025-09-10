from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Editorial(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    sitio_web = models.URLField(blank=True)
    pais = models.CharField(max_length=80, blank=True)

    def __str__(self):
        return self.nombre


class Autor(models.Model):
    nombre = models.CharField(max_length=120)
    apellido = models.CharField(max_length=120, blank=True)
    nacionalidad = models.CharField(max_length=80, blank=True)

    def __str__(self):
        ap = f" {self.apellido}" if self.apellido else ""
        return f"{self.nombre}{ap}"


class Libro(models.Model):
    isbn = models.CharField(max_length=20, unique=True)
    titulo = models.CharField(max_length=200)
    anio = models.PositiveIntegerField()
    edicion = models.CharField(max_length=50, blank=True)
    descripcion = models.TextField(blank=True)
    # Image field para guardar imagenes
    portada = models.ImageField(blank=True, null=True, upload_to="portadas")

    # Relaciones (cada Libro tiene exactamente una de cada una; muchos libros por autor/categoría/editorial)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="libros")
    editorial = models.ForeignKey(Editorial, on_delete=models.PROTECT, related_name="libros")
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name="libros")

    def __str__(self):
        return f"{self.titulo} ({self.isbn})"

