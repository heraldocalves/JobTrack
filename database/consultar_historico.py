from database.conexao import conectar


def obter_historico(candidatura_id):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                id,
                candidatura_id,
                status,
                data_mudanca
            FROM historico_status
            WHERE candidatura_id = ?
            ORDER BY data_mudanca DESC
        """, (candidatura_id,))

        resultados = cursor.fetchall()

        return resultados

    finally:
        conexao.close()