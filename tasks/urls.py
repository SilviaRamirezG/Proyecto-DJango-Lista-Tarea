from django.urls import path
from . import views

urlpatterns = [
    # Rutas para Listas de Tareas
    path('lists/', views.gestionar_listas, name='gestionar_listas'),
    path('lists/<int:lista_id>/', views.eliminar_lista, name='eliminar_lista'),
    
    # Rutas para Tareas dentro de una lista
    path('lists/<int:lista_id>/tasks/', views.gestionar_tareas, name='gestionar_tareas'),
    path('lists/<int:lista_id>/tasks/<int:tarea_id>/', views.detalle_tarea, name='detalle_tarea'),
    path('panel/', views.panel_visual, name='panel_visual'),
]