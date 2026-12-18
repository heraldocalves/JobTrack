import sqlite3
from pathlib import Path

# Localizando o banco na pasta principal do projeto
caminho_banco = Path(__file__).resolve().parent.parent / "vagas.db"

# Impedindo a criação acidental de um banco vazio
if not caminho_banco.exists():
    raise FileNotFoundError(
        f"Banco de dados não encontrado: {caminho_banco}"
    )

print(f"Banco localizado: {caminho_banco}")

conexao = sqlite3.connect(caminho_banco)
cursor = conexao.cursor()

# Verificando os registros existentes
cursor.execute("SELECT COUNT(*) FROM vagas")
total_antes = cursor.fetchone()[0]

# Verificando se a coluna já existe
cursor.execute("PRAGMA table_info(vagas)")
colunas = [coluna[1] for coluna in cursor.fetchall()]

if "tipo_contratacao" not in colunas:

    cursor.execute("""
        ALTER TABLE vagas
        ADD COLUMN tipo_contratacao TEXT
    """)

    conexao.commit()

    print("Coluna tipo_contratacao adicionada!")

else:
    print("A coluna tipo_contratacao já existe.")

# Verificando a estrutura atualizada
cursor.execute("PRAGMA table_info(vagas)")
colunas_atualizadas = cursor.fetchall()

print("\nEstrutura atual da tabela vagas:")

for coluna in colunas_atualizadas:
    print(coluna)

# Verificando os registros
cursor.execute("SELECT COUNT(*) FROM vagas")
total_depois = cursor.fetchone()[0]

print("\nVerificação dos registros:")
print(f"Registros antes: {total_antes}")
print(f"Registros depois: {total_depois}")

conexao.close()