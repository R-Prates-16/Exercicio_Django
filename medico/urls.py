# medico/urls.py - CORRIGIDO
from django.urls import path
from .views import (EspecialidadeListView, EspecialidadeCreateView, EspecialidadeUpdateView,
                    EspecialidadeDeleteView, MedicoListView, MedicoCreateView, MedicoUpdateView,
                    MedicoDeleteView)

urlpatterns = [
    # Especialidades
    path('especialidades/', EspecialidadeListView.as_view(), name='listar_especialidades'),
    path('especialidades/cadastrar/', EspecialidadeCreateView.as_view(), name='cadastrar_especialidade'),
    path('especialidades/<int:pk>/editar/', EspecialidadeUpdateView.as_view(), name='editar_especialidade'),
    path('especialidades/<int:pk>/excluir/', EspecialidadeDeleteView.as_view(), name='excluir_especialidade'),

    # Médicos
    path('medicos/', MedicoListView.as_view(), name='listar_medicos'),
    path('medicos/cadastrar/', MedicoCreateView.as_view(), name='cadastrar_medico'),
    path('medicos/<int:pk>/editar/', MedicoUpdateView.as_view(), name='editar_medico'),
    path('medicos/<int:pk>/excluir/', MedicoDeleteView.as_view(), name='excluir_medico'),
]