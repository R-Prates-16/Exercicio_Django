from django.shortcuts import render, redirect
from .models import Especialidade, Medico
from .forms import EspecialidadeForm, MedicoForm


# ----------------- ESPECIALIDADE -----------------
def listar_especialidades(request):
    especialidades = Especialidade.objects.all()
    return render(request, 'especialidade_list.html', {'especialidades': especialidades})

def cadastrar_especialidade(request):
    if request.method == 'POST':
        form = EspecialidadeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_especialidades')
    else:
        form = EspecialidadeForm()
    return render(request, 'especialidade_form.html', {'form': form})


# ----------------- MÉDICO -----------------
def listar_medicos(request):
    medicos = Medico.objects.all()
    return render(request, 'medico_list.html', {'medicos': medicos})

def cadastrar_medico(request):
    if request.method == 'POST':
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_medicos')
    else:
        form = MedicoForm()
    return render(request, 'medico_form.html', {'form': form})
