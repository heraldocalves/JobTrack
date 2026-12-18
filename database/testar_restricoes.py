import sqlite3

conexao = sqlite3.connect("vagas.db")

cursor = conexao.cursor()

cursor.execute("""
    INSERT INTO historico_status (
        candidatura_id,
        status,
        data_mudanca
    )
    VALUES (?, ?, ?)
""", (
    1,
    "contratado",
    "2026-12-24"
))

conexao.commit()

conexao.close()