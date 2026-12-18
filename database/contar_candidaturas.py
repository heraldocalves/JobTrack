import sqlite3

conexao = sqlite3.connect("vagas.db")
cursor = conexao.cursor()

consulta = """
SELECT
    status,
    COUNT(*) AS quantidade
FROM candidaturas
GROUP BY status
"""

cursor.execute(consulta)

resultados = cursor.fetchall()

for resultado in resultados:
    print(resultado)

conexao.close()
