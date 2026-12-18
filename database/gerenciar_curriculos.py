from database.conexao import conectar
from pathlib import Path

def cadastrar_curriculo(nome, area, caminho_arquivo):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO curriculos (nome, area, caminho_arquivo)
            VALUES (?, ?, ?)
        """, (nome, area, caminho_arquivo))

        conexao.commit()

        return cursor.lastrowid

    finally:
        conexao.close()
def obter_curriculos():
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id, nome, area, caminho_arquivo
            FROM curriculos
            ORDER BY nome
        """)

        resultados = cursor.fetchall()

        return resultados

    finally:
        conexao.close()
def excluir_curriculo(curriculo_id):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        # Busca o currículo
        cursor.execute("""
            SELECT caminho_arquivo
            FROM curriculos
            WHERE id = ?
        """, (curriculo_id,))

        curriculo = cursor.fetchone()

        if curriculo is None:
            return False

        caminho_arquivo = curriculo["caminho_arquivo"]

        # Verifica se existem candidaturas vinculadas
        cursor.execute("""
            SELECT COUNT(*)
            FROM candidaturas
            WHERE curriculo_id = ?
        """, (curriculo_id,))

        quantidade = cursor.fetchone()[0]

        if quantidade > 0:
            return False

        # Verifica se outro currículo utiliza o mesmo arquivo
        cursor.execute("""
            SELECT COUNT(*)
            FROM curriculos
            WHERE caminho_arquivo = ?
            AND id != ?
        """, (caminho_arquivo, curriculo_id))

        arquivo_compartilhado = cursor.fetchone()[0] > 0

        # Exclui o registro do banco
        cursor.execute("""
            DELETE FROM curriculos
            WHERE id = ?
        """, (curriculo_id,))

        conexao.commit()

        # Remove o PDF somente se não estiver compartilhado
        if caminho_arquivo and not arquivo_compartilhado:

            pasta_projeto = Path(__file__).resolve().parent.parent

            caminho = (
                pasta_projeto / caminho_arquivo
            ).resolve()

            if caminho.is_relative_to(pasta_projeto.resolve()):
                if caminho.is_file():
                    caminho.unlink()

        return True

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()

def atualizar_curriculo(curriculo_id, nome, area, caminho_arquivo):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE curriculos
            SET nome = ?,
                area = ?,
                caminho_arquivo = ?
            WHERE id = ?
        """, (nome, area, caminho_arquivo, curriculo_id))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()