from django.contrib import admin
from .models import Especialidade, Medico

@admin.register(Especialidade)
class EspecialidadeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "descricao", "criada_em", "atualizada_em")
    search_fields = ("nome",)
    ordering = ("nome",)

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "crm", "especialidade", "email", "telefone", "ativo", "criado_em", "atualizado_em")
    search_fields = ("nome", "crm", "email")
    list_filter = ("especialidade", "ativo")
    autocomplete_fields = ("especialidade",)

