from database.conexao import conectar


def atualizar_status(candidatura_id, novo_status):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        # Atualiza o status da candidatura
        cursor.execute("""
            UPDATE candidaturas
            SET status = ?
            WHERE id = ?
        """, (novo_status, candidatura_id))

        if cursor.rowcount == 0:
            return False

        # Registra a mudança no histórico
        cursor.execute("""
            INSERT INTO historico_status (
                candidatura_id,
                status,
                data_mudanca
            )
            VALUES (?, ?, datetime('now', 'localtime'))
        """, (candidatura_id, novo_status))

        conexao.commit()

        return True

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


def atualizar_observacoes(candidatura_id, observacoes):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE candidaturas
            SET observacoes = ?
            WHERE id = ?
        """, (observacoes, candidatura_id))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()

def cadastrar_candidatura(vaga_id, curriculo_id, data_candidatura, observacoes=None):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO candidaturas (
                vaga_id,
                curriculo_id,
                data_candidatura,
                status,
                observacoes
            )
            VALUES (?, ?, ?, 'candidatado', ?)
        """, (
            vaga_id,
            curriculo_id,
            data_candidatura,
            observacoes
        ))

        candidatura_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO historico_status (
                candidatura_id,
                status,
                data_mudanca
            )
            VALUES (?, 'candidatado', datetime('now', 'localtime'))
        """, (candidatura_id,))

        conexao.commit()

        return candidatura_id

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()