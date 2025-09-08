import pandas as pd
from .models import Vaga, Candidato, Candidatura
from django.db.models import Count
from datetime import date

def obter_dataframes():
    vagas_qs = Vaga.objects.all().values('id','titulo','setor','status','data_abertura')
    cand_qs = Candidato.objects.all().values('id','nome','e_mail','data_nascimento')
    candt_qs = Candidatura.objects.select_related('vaga','candidato').all().values('id','vaga','candidato','data','status_candidatura')

    df_vagas = pd.DataFrame(list(vagas_qs))
    df_cand = pd.DataFrame(list(cand_qs))
    df_candt = pd.DataFrame(list(candt_qs))
    return df_vagas, df_cand, df_candt

def gerar_metricas():
    df_vagas, df_cand, df_candt = obter_dataframes()

    abertas = int((df_vagas['status'] == 'aberta').sum()) if not df_vagas.empty else 0
    fechadas = int((df_vagas['status'] == 'fechada').sum()) if not df_vagas.empty else 0

    if not df_candt.empty:
        cand_por_vaga = df_candt.groupby('vaga').size().reset_index(name='num_candidatos')
    else:
        cand_por_vaga = pd.DataFrame(columns=['vaga','num_candidatos'])

    if not df_cand.empty:
        # garante que coluna seja datetime.date
        df_cand['data_nascimento'] = pd.to_datetime(df_cand['data_nascimento']).dt.date
        def calc_age(dob):
            today = date.today()
            return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        ages = df_cand['data_nascimento'].apply(calc_age)
        media_idade = float(ages.mean())
    else:
        media_idade = None

    if not df_vagas.empty:
        setor_mais = df_vagas[df_vagas['status'] == 'aberta'].groupby('setor').size().reset_index(name='count')
        setor_mais = setor_mais.sort_values('count', ascending=False)
        setor_top = setor_mais.iloc[0]['setor'] if not setor_mais.empty else None
    else:
        setor_top = None

    return {
        'abertas': abertas,
        'fechadas': fechadas,
        'cand_por_vaga': cand_por_vaga,
        'media_idade': media_idade,
        'setor_top': setor_top,
    }
