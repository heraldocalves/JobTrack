# teste de versionamento do git
import sqlite3

# Conexão com o banco de dados
conexao = sqlite3.connect("vagas.db")

# Ativação das chaves estrangeiras
conexao.execute("PRAGMA foreign_keys = ON")

cursor = conexao.cursor()

cursor.executescript("""

CREATE TABLE IF NOT EXISTS vagas (
    id INTEGER PRIMARY KEY,
    cargo TEXT NOT NULL,
    empresa TEXT NOT NULL,
    local TEXT,
    modalidade TEXT,
    link TEXT NOT NULL UNIQUE,
    site TEXT,
    descricao TEXT,
    termo_busca TEXT,
    area TEXT,
    situacao TEXT NOT NULL DEFAULT 'nova'
        CHECK (situacao IN ('nova', 'interessado', 'descartada', 'encerrada')),
    chave_dedup TEXT NOT NULL UNIQUE,
    data_publicacao TEXT,
    data_coleta TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS curriculos (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    area TEXT,
    caminho_arquivo TEXT
);

CREATE TABLE IF NOT EXISTS candidaturas (
    id INTEGER PRIMARY KEY,
    vaga_id INTEGER NOT NULL UNIQUE,
    curriculo_id INTEGER NOT NULL,
    data_candidatura TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'candidatado'
        CHECK (status IN ('candidatado', 'teste', 'entrevista', 'oferta', 'recusada')),
    observacoes TEXT,

    FOREIGN KEY (vaga_id) REFERENCES vagas(id),
    FOREIGN KEY (curriculo_id) REFERENCES curriculos(id)
);

CREATE TABLE IF NOT EXISTS historico_status (
    id INTEGER PRIMARY KEY,
    candidatura_id INTEGER NOT NULL,
    status TEXT NOT NULL
        CHECK (status IN ('candidatado', 'teste', 'entrevista', 'oferta', 'recusada')),
    data_mudanca TEXT NOT NULL,

    FOREIGN KEY (candidatura_id)
        REFERENCES candidaturas(id)
        ON DELETE CASCADE
);

""")

conexao.commit()
conexao.close()

print("Banco de dados criado com sucesso!")