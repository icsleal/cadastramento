from django.shortcuts import render, redirect
from .models import Vaga, Candidato, Candidatura
from .forms import AssociarForm
from .utils import gerar_metricas
import plotly.express as px 
from .forms import VagaForm


def home(request):
    return render(request, 'home.html')


#Listas das vagas
def vaga_list(request):
    vagas = Vaga.objects.all()
    return render(request, 'candidaturas/vaga.html', {'vagas': vagas})

#Descrição da criação das vagas
def vaga_create(request):
    if request.method == "POST":
        form = VagaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("vaga_list")
    else:
        form = VagaForm()
    return render(request, "vaga_form.html", {"form": form})

#Listas de candidatos
def candidato_list(request):
    candidatos = Candidato.objects.all()
    return render(request, 'candidaturas/candidato.html', {'candidatos': candidatos})

def candidatura_list(request):
    candidaturas = Candidatura.objects.select_related('vaga','candidato').all()
    return render(request, 'candidaturas/candidatura.html', {'candidaturas': candidaturas})

def associar(request):
    if request.method == 'POST':
        form = AssociarForm(request.POST)
        if form.is_valid():
            vaga = form.cleaned_data['vaga']
            candidato = form.cleaned_data['candidato']
            status = form.cleaned_data['status_candidatura']
            obj, created = Candidatura.objects.get_or_create(vaga=vaga, candidato=candidato, defaults={'status_candidatura': status})
            if not created:
                obj.status_candidatura = status
                obj.save()
            return redirect('candidaturas:candidatura_list')
    else:
        form = AssociarForm()
    return render(request, 'candidaturas/associar.html', {'form': form})

def dashboard(request):
    metrics = gerar_metricas()
    graf_html = None
    cand_por_vaga = metrics['cand_por_vaga']
    if not cand_por_vaga.empty:
        vagas_map = {v.id: v.titulo for v in Vaga.objects.all()}
        cand_por_vaga['titulo'] = cand_por_vaga['vaga'].map(vagas_map)
        fig = px.bar(cand_por_vaga, x='titulo', y='num_candidatos', title='Número de candidatos por vaga')
        graf_html = fig.to_html(full_html=False)
    context = {
        'abertas': metrics['abertas'],
        'fechadas': metrics['fechadas'],
        'media_idade': metrics['media_idade'],
        'setor_top': metrics['setor_top'],
        'graf_html': graf_html,
    }
    return render(request, 'candidaturas/dashboard.html', context)
