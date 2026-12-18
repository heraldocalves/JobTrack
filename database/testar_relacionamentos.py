import sqlite3

conexao = sqlite3.connect("vagas.db")
conexao.execute("PRAGMA foreign_keys = ON")

cursor = conexao.cursor()

cursor.execute("""
    INSERT INTO candidaturas (
        vaga_id,
        curriculo_id,
        data_candidatura,
        status,
        observacoes
    )
    VALUES (?, ?, ?, ?, ?)
""", (
    999,
    1,
    "2026-12-17",
    "candidatado",
    "Candidatura de teste"
))

conexao.commit()

print("Candidatura cadastrada!")

conexao.close()