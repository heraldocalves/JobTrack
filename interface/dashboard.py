import streamlit as st
import pandas as pd
import altair as alt
import textwrap

from database.consultas_dashboard import (
    obter_indicadores,
    obter_candidaturas_por_status,
    obter_candidaturas_por_periodo,
    obter_atividades_recentes
)


def exibir_dashboard():

    # ==========================================
    # CABEÇALHO
    # ==========================================

    st.title("Visão geral")
    st.write("Bem-vindo ao JobTrack!")

    st.markdown("### Resumo das suas oportunidades")

        # ==========================================
    # INDICADORES
    # ==========================================

    indicadores = obter_indicadores()

    col1, col2, col3, col4 = st.columns(4)

    metricas = [
        ("Vagas encontradas", indicadores["total_vagas"]),
        ("Vagas salvas", indicadores["vagas_salvas"]),
        ("Candidaturas", indicadores["total_candidaturas"]),
        ("Entrevistas", indicadores["total_entrevistas"])
    ]

    for coluna, (titulo, valor) in zip(
        [col1, col2, col3, col4],
        metricas
    ):
        with coluna:
            st.metric(titulo, valor)

    st.markdown(" ")

    # ==========================================
    # GRÁFICOS
    # ==========================================

    col_grafico1, col_grafico2 = st.columns(2)

    # Candidaturas por período
    with col_grafico1:

        with st.container(border=True):

            st.markdown("### Candidaturas por período")

            dados_periodo = obter_candidaturas_por_periodo()

            if dados_periodo:

                df_periodo = pd.DataFrame(
                    [dict(linha) for linha in dados_periodo]
                )

                grafico_periodo = (
                    alt.Chart(df_periodo)
                    .mark_bar(
                        color="#F28C28",
                        cornerRadiusTopLeft=5,
                        cornerRadiusTopRight=5
                    )
                    .encode(
                        x=alt.X(
                            "periodo:N",
                            title=None,
                            axis=alt.Axis(
                                labelAngle=0,
                                labelColor="#737373",
                                domain=False,
                                tickSize=0
                            )
                        ),
                        y=alt.Y(
                            "quantidade:Q",
                            title=None,
                            axis=alt.Axis(
                                labelColor="#737373",
                                gridColor="#EEEEEE",
                                domain=False,
                                tickSize=0
                            )
                        ),
                        tooltip=[
                            alt.Tooltip("periodo:N", title="Período"),
                            alt.Tooltip("quantidade:Q", title="Candidaturas")
                        ]
                    )
                    .properties(
                        height=280,
                        background="#FFFFFF"
                    )
                    .configure_view(
                        strokeWidth=0
                    )
                )

                st.altair_chart(
                    grafico_periodo,
                    use_container_width=True
                )

            else:
                st.info("Ainda não existem candidaturas registradas.")

    # Candidaturas por status
    with col_grafico2:

        with st.container(border=True):

            st.markdown("### Candidaturas por status")

            dados_status = obter_candidaturas_por_status()

            if dados_status:

                df_status = pd.DataFrame(
                    [dict(linha) for linha in dados_status]
                )

                grafico_status = (
                    alt.Chart(df_status)
                    .mark_bar(
                        color="#F28C28",
                        cornerRadiusTopLeft=5,
                        cornerRadiusTopRight=5
                    )
                    .encode(
                        x=alt.X(
                            "status:N",
                            title=None,
                            axis=alt.Axis(
                                labelAngle=0,
                                labelColor="#737373",
                                domain=False,
                                tickSize=0
                            )
                        ),
                        y=alt.Y(
                            "quantidade:Q",
                            title=None,
                            axis=alt.Axis(
                                labelColor="#737373",
                                gridColor="#EEEEEE",
                                domain=False,
                                tickSize=0
                            )
                        ),
                        tooltip=[
                            alt.Tooltip("status:N", title="Status"),
                            alt.Tooltip("quantidade:Q", title="Candidaturas")
                        ]
                    )
                    .properties(
                        height=280,
                        background="#FFFFFF"
                    )
                    .configure_view(
                        strokeWidth=0
                    )
                )

                st.altair_chart(
                    grafico_status,
                    use_container_width=True
                )

            else:
                st.info("Ainda não existem candidaturas registradas.")

    st.markdown(" ")

     # ==========================================
    # ATIVIDADES RECENTES
    # ==========================================

    with st.container(border=True):

        st.markdown("### Atividades recentes")

        atividades = obter_atividades_recentes()

        nomes_status = {
            "candidatado": "Candidatura realizada",
            "teste": "Teste",
            "entrevista": "Entrevista",
            "oferta": "Oferta recebida",
            "recusada": "Candidatura recusada"
        }

        if atividades:

            for indice, atividade in enumerate(atividades):

                empresa = atividade["empresa"]
                cargo = atividade["cargo"]

                status = nomes_status.get(
                    atividade["status"],
                    atividade["status"]
                )

                data = pd.to_datetime(
                    atividade["data_mudanca"]
                ).strftime("%d/%m/%Y")

                col_info, col_data = st.columns([4, 1])

                with col_info:
                    st.markdown(f"**{empresa}**")
                    st.caption(cargo)

                    st.markdown(
                        f"<span style='color:#F28C28;'>{status}</span>",
                        unsafe_allow_html=True
                    )

                with col_data:
                    st.markdown(
                        f"<div style='text-align:right; color:#737373;'>{data}</div>",
                        unsafe_allow_html=True
                    )

                if indice < len(atividades) - 1:
                    st.divider()

        else:
            st.info("Nenhuma movimentação registrada.")