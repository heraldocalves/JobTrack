import streamlit as st
import pandas as pd
from datetime import date

from database.consultar_vagas import obter_vagas
from database.gerenciar_vagas import salvar_vaga, descartar_vaga
from database.gerenciar_candidaturas import cadastrar_candidatura
from database.gerenciar_curriculos import obter_curriculos


def exibir_banco_vagas():

    # ==========================================
    # CABEÇALHO
    # ==========================================

    st.title("Banco de vagas")
    st.write("Consulte e organize as oportunidades encontradas.")

    vagas = obter_vagas()

    if not vagas:
        st.info("Nenhuma vaga encontrada.")
        return

    df = pd.DataFrame([dict(vaga) for vaga in vagas])

    # ==========================================
    # TRATAMENTO DOS DADOS
    # ==========================================

    df["situacao_exibicao"] = df["situacao"].map({
        "nova": "Nova",
        "interessado": "Salva"
    })

    df["modalidade"] = df["modalidade"].fillna("Não informada")
    df["local"] = df["local"].fillna("Não informado")
    df["area"] = df["area"].fillna("Não informada")

    # ==========================================
    # INDICADORES
    # ==========================================

    total_vagas = len(df)
    total_novas = len(df[df["situacao"] == "nova"])
    total_salvas = len(df[df["situacao"] == "interessado"])

    st.markdown("### Suas oportunidades")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total de vagas", total_vagas)
    col2.metric("Novas", total_novas)
    col3.metric("Salvas", total_salvas)

    st.markdown("---")

    # ==========================================
    # PESQUISA
    # ==========================================

    st.markdown("### Pesquisar oportunidades")

    pesquisa = st.text_input(
        "Buscar por cargo, empresa ou localização",
        placeholder="Ex.: Estagiário de Dados, IRB, Rio de Janeiro..."
    )

    col_filtro1, col_filtro2, col_filtro3 = st.columns(3)

    with col_filtro1:

        filtro_situacao = st.selectbox(
            "Situação",
            ["Todas", "Nova", "Salva"]
        )

    with col_filtro2:

        modalidades = ["Todas"] + sorted(
            df["modalidade"].unique().tolist()
        )

        filtro_modalidade = st.selectbox(
            "Modalidade",
            modalidades
        )

    with col_filtro3:

        areas = ["Todas"] + sorted(
            df["area"].unique().tolist()
        )

        filtro_area = st.selectbox(
            "Área",
            areas
        )

    # ==========================================
    # APLICAÇÃO DOS FILTROS
    # ==========================================

    df_filtrado = df.copy()

    if pesquisa:

        mascara = (
            df_filtrado["cargo"].str.contains(
                pesquisa, case=False, na=False
            )
            |
            df_filtrado["empresa"].str.contains(
                pesquisa, case=False, na=False
            )
            |
            df_filtrado["local"].str.contains(
                pesquisa, case=False, na=False
            )
        )

        df_filtrado = df_filtrado[mascara]

    if filtro_situacao != "Todas":

        situacao_original = {
            "Nova": "nova",
            "Salva": "interessado"
        }

        df_filtrado = df_filtrado[
            df_filtrado["situacao"] == situacao_original[filtro_situacao]
        ]

    if filtro_modalidade != "Todas":

        df_filtrado = df_filtrado[
            df_filtrado["modalidade"] == filtro_modalidade
        ]

    if filtro_area != "Todas":

        df_filtrado = df_filtrado[
            df_filtrado["area"] == filtro_area
        ]

    # ==========================================
    # TABELA
    # ==========================================

    st.markdown("### Oportunidades encontradas")

    st.caption(f"{len(df_filtrado)} oportunidades encontradas")

    colunas = [
        "cargo",
        "empresa",
        "local",
        "modalidade",
        "area",
        "situacao_exibicao",
        "data_coleta"
    ]
    st.dataframe(
        df_filtrado[colunas],
        use_container_width=True,
        hide_index=True
    )

    # ==========================================
    # DETALHES DA OPORTUNIDADE
    # ==========================================

    st.markdown("---")
    st.markdown("### Detalhes da oportunidade")
       # ==========================================
    # DETALHES DA OPORTUNIDADE
    # ==========================================

    st.markdown("---")
    st.markdown("### Detalhes da oportunidade")

    if not df_filtrado.empty:

        opcoes_vagas = df_filtrado["id"].tolist()

        vaga_selecionada = st.selectbox(
            "Selecione uma oportunidade",
            options=opcoes_vagas,
            format_func=lambda id: (
                f"{df_filtrado.loc[df_filtrado['id'] == id, 'cargo'].iloc[0]} "
                f"— {df_filtrado.loc[df_filtrado['id'] == id, 'empresa'].iloc[0]}"
            )
        )

        vaga = df_filtrado[
            df_filtrado["id"] == vaga_selecionada
        ].iloc[0]

        with st.container(border=True):

            st.subheader(vaga["cargo"])

            st.markdown(f"**Empresa:** {vaga['empresa']}")

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Localização:** {vaga['local']}")
                st.write(f"**Modalidade:** {vaga['modalidade']}")

            with col2:
                st.write(f"**Área:** {vaga['area']}")
                st.write(f"**Situação:** {vaga['situacao_exibicao']}")

            st.markdown("#### Descrição da vaga")

            descricao = vaga["descricao"]

            if pd.notna(descricao) and descricao.strip():
                st.write(descricao)
            else:
                st.info("Descrição não disponível.")

            st.markdown("#### Publicação original")

            link = vaga["link"]

            if pd.notna(link) and link:
                st.link_button(
                    "Acessar oportunidade",
                    link
                )
            else:
                st.warning("Link da publicação não disponível.")

            # ==========================================
            # GERENCIAR OPORTUNIDADE
            # ==========================================

            st.markdown("---")
            st.markdown("#### Gerenciar oportunidade")

            col_salvar, col_descartar = st.columns(2)

            with col_salvar:

                if vaga["situacao"] == "nova":

                    if st.button(
                        "⭐ Salvar vaga",
                        use_container_width=True
                    ):
                        salvar_vaga(int(vaga["id"]))
                        st.success("Vaga salva com sucesso!")
                        st.rerun()

                else:
                    st.success("Esta vaga já está salva.")

            with col_descartar:

                if st.button(
                    "🗑️ Descartar vaga",
                    use_container_width=True
                ):
                    descartar_vaga(int(vaga["id"]))
                    st.success("Vaga descartada.")
                    st.rerun()

                        # ==========================================
            # REGISTRAR CANDIDATURA
            # ==========================================

            st.markdown("---")
            st.markdown("#### Registrar candidatura")

            curriculos = obter_curriculos()

            if not curriculos:

                st.warning(
                    "Cadastre pelo menos um currículo antes de registrar uma candidatura."
                )

            else:

                opcoes_curriculos = {
                    f'{c["nome"]} — {c["area"]}': c["id"]
                    for c in curriculos
                }

                with st.form("form_registrar_candidatura"):

                    curriculo_selecionado = st.selectbox(
                        "Currículo utilizado",
                        options=list(opcoes_curriculos.keys())
                    )

                    data_candidatura = st.date_input(
                        "Data da candidatura",
                        value=date.today()
                    )

                    observacoes = st.text_area(
                        "Observações iniciais (opcional)"
                    )

                    registrar = st.form_submit_button(
                        "Registrar candidatura",
                        use_container_width=True
                    )

                    if registrar:

                        curriculo_id = opcoes_curriculos[
                            curriculo_selecionado
                        ]

                        cadastrar_candidatura(
                            vaga_id=int(vaga["id"]),
                            curriculo_id=int(curriculo_id),
                            data_candidatura=str(data_candidatura),
                            observacoes=observacoes
                        )

                        st.success(
                            "Candidatura registrada com sucesso!"
                        )

                        st.rerun()

    else:
        st.info("Nenhuma oportunidade corresponde aos filtros selecionados.")