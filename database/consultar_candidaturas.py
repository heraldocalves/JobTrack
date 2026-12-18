from database.conexao import conectar


def obter_candidaturas():
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        consulta = """
        SELECT
            candidaturas.id,
            candidaturas.vaga_id,
            vagas.cargo,
            vagas.empresa,
            curriculos.nome AS curriculo,
            candidaturas.data_candidatura,
            candidaturas.status,
            candidaturas.observacoes
        FROM candidaturas

        INNER JOIN vagas
        ON candidaturas.vaga_id = vagas.id

        INNER JOIN curriculos
        ON candidaturas.curriculo_id = curriculos.id

        ORDER BY candidaturas.data_candidatura DESC
        """

        cursor.execute(consulta)
        resultados = cursor.fetchall()

        return resultados

    finally:
        conexao.close()
    