from database.conexao import conectar


def salvar_vaga(vaga_id):

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE vagas
            SET situacao = 'interessado'
            WHERE id = ?
        """, (vaga_id,))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()


def descartar_vaga(vaga_id):

    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE vagas
            SET situacao = 'descartada'
            WHERE id = ?
        """, (vaga_id,))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()