from django import forms
from .models import Especialidade, Medico

class EspecialidadeForm(forms.ModelForm):
    class Meta:
        model = Especialidade
        fields = ['nome', 'descricao']


class MedicoForm(forms.ModelForm):
    class Meta:
        model = Medico
        fields = ['nome', 'crm', 'email', 'telefone', 'data_nascimento', 'especialidade', 'ativo']
