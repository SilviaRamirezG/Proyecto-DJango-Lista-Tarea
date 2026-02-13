from django.db import models

class ListaTareas(models.Model): 
    nombre = models.CharField(max_length=100) 
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class Tarea(models.Model):
    descripcion = models.CharField(max_length=200) 
    terminada = models.BooleanField(default=False) 
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    # La conexión con la lista
    lista = models.ForeignKey(ListaTareas, on_delete=models.CASCADE, related_name='mis_tareas')

    def __str__(self):
        return self.descripcion
