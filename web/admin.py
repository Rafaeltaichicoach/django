from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'publicado', 'fecha_creacion']
    list_filter = ['publicado', 'autor']
    search_fields = ['titulo', 'contenido']

# Register your models here.
