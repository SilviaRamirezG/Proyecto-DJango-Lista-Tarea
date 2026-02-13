from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404, render, redirect
from .models import ListaTareas, Tarea
import json

# --- 1. APIS PARA LISTAS DE TAREAS ---
@csrf_exempt
def gestionar_listas(request):
    if request.method == 'GET':
        listas = ListaTareas.objects.all()
        data = [{"id": l.id, "nombre": l.nombre, "fecha_creacion": l.fecha_creacion} for l in listas]
        return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        # Detectamos si los datos vienen de la WEB (form-data) o de la API (JSON)
        if request.POST.get('_web'):
            nombre = request.POST.get('nombre')
            ListaTareas.objects.create(nombre=nombre)
            return redirect('panel_visual') # Redirige para ver la nueva lista
        else:
            data = json.loads(request.body)
            nueva_lista = ListaTareas.objects.create(nombre=data['nombre'])
            return JsonResponse({"id": nueva_lista.id, "nombre": nueva_lista.nombre}, status=201)

@csrf_exempt
def eliminar_lista(request, lista_id):
    lista = get_object_or_404(ListaTareas, id=lista_id)
    
    # Soporte para borrar desde la WEB (usando el truco del campo oculto _method)
    metodo_real = request.POST.get('_method', request.method)
    
    if metodo_real == 'DELETE' or metodo_real == 'POST':
        lista.delete()
        if request.POST.get('_method'): # Si viene del HTML
            return redirect('panel_visual')
        return HttpResponse(status=204) # Si viene de la API
        
    return HttpResponse(status=405)

# --- 2. APIS PARA TAREAS ---
@csrf_exempt
def gestionar_tareas(request, lista_id):
    lista = get_object_or_404(ListaTareas, id=lista_id)
    if request.method == 'GET':
        tareas = Tarea.objects.filter(lista=lista)
        data = [{"id": t.id, "descripcion": t.descripcion, "terminada": t.terminada} for t in tareas]
        return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        # Soporte para añadir tarea desde la API
        data = json.loads(request.body)
        nueva_tarea = Tarea.objects.create(lista=lista, descripcion=data['descripcion'])
        return JsonResponse({"id": nueva_tarea.id, "descripcion": nueva_tarea.descripcion}, status=201)

@csrf_exempt
def detalle_tarea(request, lista_id, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, lista_id=lista_id)
    
    # Este borra la TAREA individual
    if request.method == 'POST':
        tarea.delete()
        return redirect('panel_visual')

    elif request.method == 'PATCH':
        data = json.loads(request.body)
        tarea.terminada = data.get('terminada', tarea.terminada)
        tarea.descripcion = data.get('descripcion', tarea.descripcion)
        tarea.save()
        return JsonResponse({"id": tarea.id, "terminada": tarea.terminada})

    elif request.method == 'DELETE':
        tarea.delete()
        return HttpResponse(status=204)

    return HttpResponse(status=405)

# --- 3. VISTA VISUAL ---
def panel_visual(request):
    return render(request, 'tasks/forma.html', {
        'listas': ListaTareas.objects.all(),
        'tareas': Tarea.objects.all()
    })
