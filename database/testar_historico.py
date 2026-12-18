import sqlite3

# Conexão
conexao = sqlite3.connect("vagas.db")
conexao.execute("PRAGMA foreign_keys = ON")

# Criação do cursor
cursor = conexao.cursor()

# Registro 2
cursor.execute("""
    INSERT INTO historico_status (
        candidatura_id,
        status,
        data_mudanca
    )
    VALUES (?, ?, ?)
""", (1, "teste", "2026-12-20"))

# Registro 3
cursor.execute("""
    INSERT INTO historico_status (
        candidatura_id,
        status,
        data_mudanca
    )
    VALUES (?, ?, ?)
""", (1, "entrevista", "2026-12-23"))

# Salvar alterações
conexao.commit()

print("Histórico atualizado!")

conexao.close()