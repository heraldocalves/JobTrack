from database.conexao import conectar


def obter_indicadores():

    conexao = conectar()
    cursor = conexao.cursor()

    consulta = """
    SELECT
        (SELECT COUNT(*) FROM vagas) AS total_vagas,

        (SELECT COUNT(*) FROM vagas
         WHERE situacao = 'interessado') AS vagas_salvas,

        (SELECT COUNT(*) FROM candidaturas) AS total_candidaturas,

        (SELECT COUNT(*) FROM candidaturas
         WHERE status = 'entrevista') AS total_entrevistas
    """

    cursor.execute(consulta)
    resultado = cursor.fetchone()

    conexao.close()

    return resultado


def obter_candidaturas_por_status():

    conexao = conectar()
    cursor = conexao.cursor()

    consulta = """
    SELECT
        status,
        COUNT(*) AS quantidade
    FROM candidaturas
    GROUP BY status
    """

    cursor.execute(consulta)
    resultados = cursor.fetchall()

    conexao.close()

    return resultados


def obter_candidaturas_por_periodo():

    conexao = conectar()
    cursor = conexao.cursor()

    consulta = """
    SELECT
        strftime('%Y-%m', data_candidatura) AS periodo,
        COUNT(*) AS quantidade
    FROM candidaturas
    GROUP BY periodo
    ORDER BY periodo
    """

    cursor.execute(consulta)
    resultados = cursor.fetchall()

    conexao.close()

    return resultados

def obter_atividades_recentes():

    conexao = conectar()
    cursor = conexao.cursor()

    consulta = """
    SELECT
        vagas.empresa,
        vagas.cargo,
        historico_status.status,
        historico_status.data_mudanca

    FROM historico_status

    INNER JOIN candidaturas
        ON historico_status.candidatura_id = candidaturas.id

    INNER JOIN vagas
        ON candidaturas.vaga_id = vagas.id

    ORDER BY historico_status.data_mudanca DESC

    LIMIT 5
    """

    cursor.execute(consulta)
    resultados = cursor.fetchall()

    conexao.close()

    return resultados