import sqlite3
from pathlib import Path

# Localização do banco de dados
CAMINHO_BANCO = Path(__file__).resolve().parent.parent / "vagas.db"


def conectar():
    conexao = sqlite3.connect(CAMINHO_BANCO)

    conexao.execute("PRAGMA foreign_keys = ON")

    conexao.row_factory = sqlite3.Row

    return conexao