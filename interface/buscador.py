import streamlit as st
from pathlib import Path

from collector.coletor import executar_coleta


# Caminho do banco de dados
CAMINHO_BANCO = (
    Path(__file__).resolve().parent.parent / "vagas.db"
)


def exibir_buscador():

    st.title("Buscador de vagas")
    st.caption("Encontre novas oportunidades e armazene-as no JobTrack.")

    st.markdown("### Parâmetros da busca")

    with st.container(border=True):

        with st.form("form_busca"):

            termo_busca = st.text_input(
                "Cargo ou termo de pesquisa",
                placeholder="Ex.: Estagiário de Dados"
            )

            area = st.selectbox(
                "Área profissional",
                [
                    "Análise de Dados",
                    "Risco",
                    "Atuarial",
                    "Financeiro",
                    "Administrativo",
                    "Outros"
                ]
            )

            local = st.text_input(
                "Localização",
                value="Rio de Janeiro, RJ"
            )

            quantidade = st.number_input(
                "Quantidade de vagas desejada",
                min_value=1,
                max_value=100,
                value=10,
                step=1
            )

            executar = st.form_submit_button(
                "🔎 Buscar oportunidades",
                use_container_width=True
            )

            if executar:

                if not termo_busca.strip():
                    st.error("Informe um cargo ou termo de pesquisa.")

                elif not local.strip():
                    st.error("Informe uma localização.")

                else:

                    with st.spinner("Buscando e processando oportunidades..."):

                        try:

                            vagas_inseridas = executar_coleta(
                                termo_busca=termo_busca.strip(),
                                area=area,
                                local=local.strip(),
                                caminho_banco=str(CAMINHO_BANCO),
                                quantidade=int(quantidade)
                            )

                            st.success("Coleta finalizada!")

                            st.metric(
                                "Novas vagas adicionadas",
                                vagas_inseridas
                            )

                            st.info(
                                "Consulte as oportunidades na página Banco de vagas."
                            )

                        except Exception as erro:

                            st.error(
                                f"Não foi possível concluir a coleta: {erro}"
                            )
                            