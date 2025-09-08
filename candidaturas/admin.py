from django.contrib import admin
from .models import Vaga, Candidato, Candidatura

@admin.register(Vaga)
class VagaAdmin(admin.ModelAdmin):
    list_display = ('titulo','setor','status','data_abertura')
    list_filter = ('status','setor')
    search_fields = ('titulo','setor')

@admin.register(Candidato)
class CandidatoAdmin(admin.ModelAdmin):
    list_display = ('nome','e_mail','data_nascimento')
    search_fields = ('nome','e_mail')

@admin.register(Candidatura)
class CandidaturaAdmin(admin.ModelAdmin):
    list_display = ('vaga','candidato','data','status_candidatura')
    list_filter = ('status_candidatura',)
    search_fields = ('vaga__titulo','candidato__nome')
