from django.urls import path
from . import views

urlpatterns = [
    # Especialidades
    path('especialidades/', views.listar_especialidades, name='listar_especialidades'),
    path('especialidades/cadastrar/', views.cadastrar_especialidade, name='cadastrar_especialidade'),

    # Médicos
    path('medicos/', views.listar_medicos, name='listar_medicos'),
    path('medicos/cadastrar/', views.cadastrar_medico, name='cadastrar_medico'),
]
