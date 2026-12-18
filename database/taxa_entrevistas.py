import sqlite3

conexao = sqlite3.connect("vagas.db")
cursor = conexao.cursor()

consulta = """
SELECT
    COUNT(DISTINCT historico_status.candidatura_id) * 100.0 /
    (SELECT COUNT(*) FROM candidaturas) AS taxa_entrevistas

FROM historico_status

WHERE historico_status.status = 'entrevista'
"""

cursor.execute(consulta)

resultado = cursor.fetchone()

print(f"Taxa de entrevistas: {resultado[0]:.2f}%")

conexao.close()