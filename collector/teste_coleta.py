# Bibliotecas
import sqlite3
from pathlib import Path
from datetime import datetime

import pandas as pd

from jobspy import scrape_jobs


# Configurações da busca
termo_busca = "estágio análise de dados"
area = "dados"


# Localizar o banco de dados
caminho_banco = Path(__file__).resolve().parent.parent / "vagas.db"

print("Banco de dados:", caminho_banco)

if caminho_banco.exists():
    print("Banco de dados localizado com sucesso!")
else:
    print("ERRO: banco de dados não encontrado!")



# Coletor de vagas
from jobspy import scrape_jobs

# 1. Realizar a coleta
vagas = scrape_jobs(
    site_name=["indeed"],
    country_indeed="Brazil",
    search_term=termo_busca,
    location="Rio de Janeiro, RJ",
    results_wanted=10,
    verbose=1
)

# 2. Verificar o resultado da coleta
if vagas.empty:
    print("\nNenhuma vaga foi retornada nesta coleta.")

else:
    print(f"\nColeta concluída: {len(vagas)} vagas encontradas.")

    # 3. Conhecer as dimensões do DataFrame
    print("\nDimensões do DataFrame:")
    print(vagas.shape)

    # 4. Conhecer as colunas disponíveis
    print("\nColunas disponíveis:")
    print(vagas.columns.tolist())

    # 5. Visualizar as primeiras cinco vagas
    print("\nPrimeiras vagas coletadas:")

    colunas = [
        "title",
        "company",
        "location",
        "job_url",
        "date_posted",
        "job_type",
        "is_remote"
    ]

    print(vagas[colunas].head(5).to_string(index=False))

# 6. Verificar valores ausentes
print("\nValores ausentes por coluna:")

print(vagas.isnull().sum().to_string())

# 7. Verificar registros duplicados
print("\nRegistros duplicados:")

print(vagas.duplicated().sum())

print("\nLinks duplicados:")

print(vagas["job_url"].duplicated().sum())

# 8. Selecionar informações relevantes para o JobTrack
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

print("\nDados selecionados para o JobTrack:")

print(vagas_selecionadas.head().to_string(index=False))

print("\nDimensões dos dados selecionados:")

print(vagas_selecionadas.shape)

# 9. Analisar os tipos de contratação e modelos de trabalho
print("\nTipos de contratação encontrados:")

print(vagas_selecionadas["job_type"].value_counts(dropna=False))

print("\nModelos de trabalho encontrados:")

print(vagas_selecionadas["is_remote"].value_counts(dropna=False))

# 10. Padronizar o modelo de trabalho
vagas_selecionadas["modalidade"] = vagas_selecionadas["is_remote"].map({
    True: "Remota",
    False: "Não remota"
})

print("\nModalidades padronizadas:")

print(vagas_selecionadas["modalidade"].value_counts(dropna=False))

# 11. Verificar o tipo de dado da data de publicação
print("\nTipo de dado da data de publicação:")

print(vagas_selecionadas["date_posted"].dtype)

# 12. Converter data de publicação
vagas_selecionadas["date_posted"] = pd.to_datetime(
    vagas_selecionadas["date_posted"],
    errors="coerce"
)

print("\nTipo de dado após a conversão:")

print(vagas_selecionadas["date_posted"].dtype)

# 13. Verificar datas inválidas ou ausentes
print("\nDatas inválidas ou ausentes:")

print(vagas_selecionadas["date_posted"].isna().sum())

# 14. Padronizar nomes das colunas
vagas_selecionadas = vagas_selecionadas.rename(columns={
    "title": "cargo",
    "company": "empresa",
    "location": "local",
    "job_url": "link",
    "date_posted": "data_publicacao",
    "description": "descricao"
})

print("\nColunas padronizadas:")

print(vagas_selecionadas.columns.tolist())

# 15. Adicionar informações complementares
vagas_selecionadas["termo_busca"] = termo_busca

vagas_selecionadas["area"] = area

vagas_selecionadas["situacao"] = "nova"

vagas_selecionadas["data_coleta"] = datetime.now()

# 16. Padronizar tipo de contratação
vagas_selecionadas = vagas_selecionadas.rename(columns={
    "job_type": "tipo_contratacao"
})

# 17. Preparar data de publicação
vagas_selecionadas["data_publicacao"] = (
    vagas_selecionadas["data_publicacao"].dt.strftime("%Y-%m-%d")
)

# 18. Conferir o DataFrame preparado
print("\nColunas finais:")
print(vagas_selecionadas.columns.tolist())

print("\nVisualização das três primeiras vagas:")
print(vagas_selecionadas.head(3).to_string(index=False))

# 19. Criar chave de deduplicação
vagas_selecionadas["chave_dedup"] = (
    vagas_selecionadas["site"].astype(str)
    + "|"
    + vagas_selecionadas["link"].astype(str)
)

# 20. Remover coluna temporária
vagas_selecionadas = vagas_selecionadas.drop(
    columns=["is_remote"]
)

# 21. Conferir estrutura final
print("\n=== ESTRUTURA FINAL ===")
print(vagas_selecionadas.columns.tolist())

print("\n=== CHAVES DE DEDUPLICAÇÃO ===")
print(vagas_selecionadas[
    ["cargo", "empresa", "chave_dedup"]
].head(5).to_string(index=False))

# Estabelecer conexão com o banco de dados

if caminho_banco.exists():

    conexao = sqlite3.connect(caminho_banco)

    print("Conexão com SQLite estabelecida!")

    cursor = conexao.cursor()

    # Consultar a estrutura da tabela vagas
    cursor.execute("PRAGMA table_info(vagas)")

    colunas_banco = cursor.fetchall()

    print("\n=== ESTRUTURA DA TABELA VAGAS ===")

    for coluna in colunas_banco:
        print(coluna[1])

    # Preparar comando de inserção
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
        # Organizar os dados para inserção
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
    ]
        # Converter data_coleta para texto
    dados_para_inserir["data_coleta"] = (
        dados_para_inserir["data_coleta"].dt.strftime("%Y-%m-%d %H:%M:%S")
    )
    # Transformar as linhas do DataFrame em registros
    registros = list(
        dados_para_inserir.itertuples(index=False, name=None)
    )
    # Inserir registros no banco de dados
    cursor.executemany(comando_sql, registros)

    # Confirmar as alterações no banco
    conexao.commit()

    # Verificar quantidade de registros inseridos
    print(f"\nVagas inseridas: {cursor.rowcount}")

        # Verificar vagas armazenadas no banco
    cursor.execute("""
        SELECT COUNT(*)
        FROM vagas
        WHERE termo_busca = ?
    """, (termo_busca,))

    total_vagas = cursor.fetchone()[0]

    print(f"\nTotal de vagas dessa busca no banco: {total_vagas}")

    conexao.close()
    

else:
    print("ERRO: banco de dados não encontrado!")

