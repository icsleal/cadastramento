from django import forms
from .models import Vaga, Candidato, Candidatura

class VagaForm(forms.ModelForm):
    class Meta:
        model = Vaga
        fields = ['titulo','setor','status','data_abertura']

class CandidatoForm(forms.ModelForm):
    class Meta:
        model = Candidato
        fields = ['nome','e_mail','data_nascimento','experiencia']

class AssociarForm(forms.Form):
    vaga = forms.ModelChoiceField(queryset=Vaga.objects.all())
    candidato = forms.ModelChoiceField(queryset=Candidato.objects.all())
    status_candidatura = forms.ChoiceField(choices=Candidatura.STATUS_CAND)
