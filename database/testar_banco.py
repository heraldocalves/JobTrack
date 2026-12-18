
import sqlite3

conexao = sqlite3.connect("vagas.db")

cursor = conexao.cursor()

cursor.execute("""
    INSERT INTO vagas (
        cargo,
        empresa,
        local,
        modalidade,
        link,
        site,
        area,
        situacao,
        chave_dedup,
        data_coleta
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (
    "Estagiário de Dados",
    "Banco ABC",
    "Rio de Janeiro",
    "Híbrido",
    "https://exemplo.com/vaga/123",
    "LinkedIn",
    "Dados",
    "nova",
    "estagiario_dados_banco_abc_rio",
    "2026-12-17"
))

conexao.commit()

print("Vaga cadastrada com sucesso!")

conexao.close()

