from django.db import models
from django.utils import timezone

class Vaga(models.Model):
    STATUS_CHOICES = [('aberta','Aberta'),('fechada','Fechada')]
    titulo = models.CharField(max_length=200)
    setor = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='aberta')
    data_abertura = models.DateField(default=timezone.now)
    def __str__(self):
        return f"{self.titulo} ({self.setor})"

class Candidato(models.Model):
    nome = models.CharField(max_length=200)
    e_mail = models.EmailField()
    data_nascimento = models.DateField()
    experiencia = models.TextField(blank=True)
    def __str__(self):
        return self.nome

class Candidatura(models.Model):
    STATUS_CAND = [('pendente','Pendente'),('aprovada','Aprovada'),('rejeitada','Rejeitada')]
    vaga = models.ForeignKey(Vaga, on_delete=models.CASCADE, related_name='candidaturas')
    candidato = models.ForeignKey(Candidato, on_delete=models.CASCADE, related_name='candidaturas')
    data = models.DateField(default=timezone.now)
    status_candidatura = models.CharField(max_length=10, choices=STATUS_CAND, default='pendente')
    class Meta:
        unique_together = ('vaga','candidato')
    def __str__(self):
        return f"{self.candidato} -> {self.vaga}"
