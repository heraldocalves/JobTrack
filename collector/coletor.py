import sqlite3
from datetime import datetime

import pandas as pd
from jobspy import scrape_jobs

def coletar_vagas(termo_busca, local, quantidade=10):

    vagas = scrape_jobs(
        site_name=["indeed"],
        country_indeed="Brazil",
        search_term=termo_busca,
        location=local,
        results_wanted=quantidade,
        verbose=1
    )

    if vagas.empty:
        print("\nNenhuma vaga foi encontrada.")
        return None

    print(f"\nColeta concluída: {len(vagas)} vagas encontradas.")

    return vagas
def tratar_vagas(vagas, termo_busca, area):

    # Selecionar informações relevantes
    colunas_necessarias = [
        "title",
        "company",
        "location",
        "job_url",
        "site",
        "date_posted",
        "job_type",
        "is_remote",
        "description"
    ]

    vagas_selecionadas = vagas[colunas_necessarias].copy()

    # Padronizar modalidade
    vagas_selecionadas["modalidade"] = vagas_selecionadas["is_remote"].map({
        True: "Remota",
        False: "Não remota"
    })

    # Converter data de publicação
    vagas_selecionadas["date_posted"] = pd.to_datetime(
        vagas_selecionadas["date_posted"],
        errors="coerce"
    )

    # Padronizar nomes das colunas
    vagas_selecionadas = vagas_selecionadas.rename(columns={
        "title": "cargo",
        "company": "empresa",
        "location": "local",
        "job_url": "link",
        "date_posted": "data_publicacao",
        "description": "descricao",
        "job_type": "tipo_contratacao"
    })

    # Adicionar informações complementares
    vagas_selecionadas["termo_busca"] = termo_busca
    vagas_selecionadas["area"] = area
    vagas_selecionadas["situacao"] = "nova"
    vagas_selecionadas["data_coleta"] = datetime.now()

    # Formatar data de publicação
    vagas_selecionadas["data_publicacao"] = (
        vagas_selecionadas["data_publicacao"].dt.strftime("%Y-%m-%d")
    )

    # Criar chave de deduplicação
    vagas_selecionadas["chave_dedup"] = (
        vagas_selecionadas["site"].astype(str)
        + "|"
        + vagas_selecionadas["link"].astype(str)
    )

    # Remover coluna temporária
    vagas_selecionadas = vagas_selecionadas.drop(columns=["is_remote"])

    return vagas_selecionadas

def salvar_vagas(vagas_selecionadas, caminho_banco):

    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()

    comando_sql = """
        INSERT INTO vagas (
            cargo,
            empresa,
            local,
            modalidade,
            link,
            site,
            descricao,
            termo_busca,
            area,
            situacao,
            chave_dedup,
            data_publicacao,
            data_coleta,
            tipo_contratacao
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT DO NOTHING
    """

    dados_para_inserir = vagas_selecionadas[
        [
            "cargo",
            "empresa",
            "local",
            "modalidade",
            "link",
            "site",
            "descricao",
            "termo_busca",
            "area",
            "situacao",
            "chave_dedup",
            "data_publicacao",
            "data_coleta",
            "tipo_contratacao"
        ]
    ].copy()

    dados_para_inserir["data_coleta"] = (
        dados_para_inserir["data_coleta"].dt.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    registros = list(
        dados_para_inserir.itertuples(index=False, name=None)
    )

    cursor.executemany(comando_sql, registros)

    conexao.commit()

    vagas_inseridas = cursor.rowcount

    conexao.close()

    return vagas_inseridas

def executar_coleta(termo_busca, area, local, caminho_banco, quantidade=10):

    # 1. Coletar vagas
    vagas = coletar_vagas(
        termo_busca=termo_busca,
        local=local,
        quantidade=quantidade
    )

    if vagas is None:
        return 0

    # 2. Tratar os dados
    vagas_selecionadas = tratar_vagas(
        vagas=vagas,
        termo_busca=termo_busca,
        area=area
    )

    # 3. Salvar no banco
    vagas_inseridas = salvar_vagas(
        vagas_selecionadas=vagas_selecionadas,
        caminho_banco=caminho_banco
    )

    print(f"\nVagas inseridas no banco: {vagas_inseridas}")

    return vagas_inseridas