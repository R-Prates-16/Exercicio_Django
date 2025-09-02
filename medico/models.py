from django.db import models

class Especialidade(models.Model):
    id = models.BigAutoField(primary_key=True)
    nome = models.CharField("Nome", max_length=100, unique=True)
    descricao = models.TextField("Descrição", blank=True)
    criada_em = models.DateTimeField("Criada em", auto_now_add=True)
    atualizada_em = models.DateTimeField("Atualizada em", auto_now=True)

    class Meta:
        db_table = "ESPECIALIDADE"
        ordering = ["nome"]
        verbose_name = "Especialidade"
        verbose_name_plural = "Especialidades"

    def __str__(self):
        return self.nome


class Medico(models.Model):
    id = models.BigAutoField(primary_key=True)
    nome = models.CharField("Nome", max_length=200)
    crm = models.CharField("CRM", max_length=20, unique=True)
    email = models.EmailField("E-mail", blank=True)
    telefone = models.CharField("Telefone", max_length=20, blank=True)
    data_nascimento = models.DateField("Data de nascimento", null=True, blank=True)
    especialidade = models.ForeignKey(
        Especialidade,
        on_delete=models.PROTECT,
        related_name="medicos",
        verbose_name="Especialidade",
    )
    ativo = models.BooleanField("Ativo", default=True)
    criado_em = models.DateTimeField("Criado em", auto_now_add=True)
    atualizado_em = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        db_table = "MEDICO"
        ordering = ["nome"]
        verbose_name = "Médico"
        verbose_name_plural = "Médicos"

    def __str__(self):
        return f"{self.nome} ({self.crm})"
