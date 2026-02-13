from django.contrib import admin
from .models import ListaTareas, Tarea

@admin.register(ListaTareas)
class ListaTareasAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'fecha_creacion') # Columnas visibles
    search_fields = ('nombre',) # Añade una barra de búsqueda

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('descripcion', 'lista', 'terminada', 'fecha_creacion')
    list_filter = ('terminada', 'lista') # Añade filtros laterales
