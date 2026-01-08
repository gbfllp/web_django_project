from django.shortcuts import render
from .models import Tarefa

def listaTarefas(request):
    lista_de_tarefas = Tarefa.objects.all()
    return render(request, 'lista.html', {'tarefas': lista_de_tarefas})