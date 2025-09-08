import pandas as pd
from .models import Vaga, Candidato, Candidatura
from datetime import date

def gerar_estatisticas():
    vagas_df = pd.DataFrame(list(Vaga.objects.all().values()))
    candidatos_df = pd.DataFrame(list(Candidato.objects.all().values()))
    candidaturas_df = pd.DataFrame(list(Candidatura.objects.all().values()))

    total_abertas = vagas_df[vagas_df['status'] == 'aberta'].shape[0]
    total_fechadas = vagas_df[vagas_df['status'] == 'fechada'].shape[0]

    # Candidatos por vaga
    candidatos_por_vaga = candidaturas_df['vaga_id'].value_counts().to_dict()

    # Média de idade
    if not candidatos_df.empty:
        candidatos_df['idade'] = candidatos_df['data_nascimento'].apply(
            lambda x: (date.today() - x).days // 365
        )
        media_idade = round(candidatos_df['idade'].mean(), 1)
    else:
        media_idade = 'N/A'

    # Setor com mais vagas abertas
    if not vagas_df.empty:
        setor_mais_vagas = vagas_df[vagas_df['status'] == 'aberta']['setor'].value_counts().idxmax()
    else:
        setor_mais_vagas = 'N/A'

    return {
        'total_abertas': total_abertas,
        'total_fechadas': total_fechadas,
        'candidatos_por_vaga': candidatos_por_vaga,
        'media_idade': media_idade,
        'setor_mais_vagas': setor_mais_vagas,
    }
