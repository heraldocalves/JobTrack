from database.conexao import conectar


def obter_vagas():

    conexao = conectar()
    cursor = conexao.cursor()

    consulta = """
    SELECT
        id,
        cargo,
        empresa,
        local,
        modalidade,
        link,
        site,
        descricao,
        area,
        situacao,
        data_publicacao,
        data_coleta

    FROM vagas

    WHERE situacao IN ('nova', 'interessado')

    AND NOT EXISTS (
        SELECT 1
        FROM candidaturas
        WHERE candidaturas.vaga_id = vagas.id
    )

    ORDER BY data_coleta DESC
    """

    cursor.execute(consulta)

    resultados = cursor.fetchall()

    conexao.close()

    return resultados