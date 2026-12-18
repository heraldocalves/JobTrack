import streamlit as st
import pandas as pd
from pathlib import Path

from database.gerenciar_curriculos import (
    obter_curriculos,
    cadastrar_curriculo,
    excluir_curriculo,
    atualizar_curriculo
)

# Caminho da pasta de currículos
PASTA_CURRICULOS = Path(__file__).resolve().parent.parent / "curriculos"


def exibir_curriculos():

    st.title("Meus currículos")
    st.caption("Gerencie os currículos utilizados nas suas candidaturas.")

    # ==========================
    # CADASTRAR CURRÍCULO
    # ==========================

    st.subheader("Cadastrar novo currículo")

    with st.container(border=True):

        with st.form("form_curriculo"):

            nome = st.text_input("Nome do currículo")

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

            arquivo = st.file_uploader(
                "Selecione o currículo em PDF",
                type=["pdf"]
            )

            enviar = st.form_submit_button(
                "Cadastrar currículo",
                use_container_width=True
            )

            if enviar:

                if not nome.strip():
                    st.error("Informe um nome para o currículo.")

                elif arquivo is None:
                    st.error("Selecione um arquivo PDF.")

                else:

                    PASTA_CURRICULOS.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    nome_arquivo = Path(arquivo.name).name

                    caminho = PASTA_CURRICULOS / nome_arquivo

                    if caminho.exists():
                        st.error(
                            "Já existe um arquivo com esse nome. "
                            "Renomeie o PDF antes de enviar."
                        )

                    else:

                        with open(caminho, "wb") as f:
                            f.write(arquivo.getbuffer())

                        caminho_relativo = str(
                            Path("curriculos") / nome_arquivo
                        )

                        cadastrar_curriculo(
                            nome.strip(),
                            area,
                            caminho_relativo
                        )

                        st.success("Currículo cadastrado com sucesso!")
                        st.rerun()

    st.markdown("---")

    # ==========================
    # CURRÍCULOS CADASTRADOS
    # ==========================

    st.subheader("Currículos cadastrados")

    curriculos = obter_curriculos()

    if not curriculos:
        st.info("Nenhum currículo cadastrado.")
        return

    df = pd.DataFrame([dict(c) for c in curriculos])

    df_exibicao = df[
        ["nome", "area", "caminho_arquivo"]
    ].rename(
        columns={
            "nome": "Nome",
            "area": "Área",
            "caminho_arquivo": "Arquivo"
        }
    )

    st.dataframe(
        df_exibicao,
        use_container_width=True,
        hide_index=True
    )

    # ==========================
    # ATUALIZAR CURRÍCULO
    # ==========================

    st.markdown("---")

    st.subheader("Atualizar currículo")

    opcoes_atualizacao = {
        f'{linha["nome"]} — {linha["area"]}': linha["id"]
        for _, linha in df.iterrows()
    }

    selecionado_atualizacao = st.selectbox(
        "Selecione o currículo que deseja atualizar",
        options=list(opcoes_atualizacao.keys()),
        key="curriculo_atualizacao"
    )

    curriculo_id = opcoes_atualizacao[selecionado_atualizacao]

    curriculo_atual = df[
        df["id"] == curriculo_id
    ].iloc[0]

    with st.container(border=True):

        with st.form("form_atualizar_curriculo"):

            novo_nome = st.text_input(
                "Nome do currículo",
                value=curriculo_atual["nome"]
            )

            nova_area = st.selectbox(
                "Área profissional",
                [
                    "Análise de Dados",
                    "Risco",
                    "Atuarial",
                    "Financeiro",
                    "Administrativo",
                    "Outros"
                ],
                index=[
                    "Análise de Dados",
                    "Risco",
                    "Atuarial",
                    "Financeiro",
                    "Administrativo",
                    "Outros"
                ].index(curriculo_atual["area"])
                if curriculo_atual["area"] in [
                    "Análise de Dados",
                    "Risco",
                    "Atuarial",
                    "Financeiro",
                    "Administrativo",
                    "Outros"
                ] else 0
            )

            novo_arquivo = st.file_uploader(
                "Selecione o novo PDF",
                type=["pdf"],
                key="novo_pdf"
            )

            atualizar = st.form_submit_button(
                "Salvar alterações",
                use_container_width=True
            )

            if atualizar:

                if not novo_nome.strip():
                    st.error("Informe um nome para o currículo.")

                elif novo_arquivo is None:
                    st.error("Selecione o novo arquivo PDF.")

                else:
                    nome_arquivo = Path(novo_arquivo.name).name

                    caminho_novo = PASTA_CURRICULOS / nome_arquivo

                    if caminho_novo.exists():
                        st.error(
                            "Já existe um arquivo com esse nome. "
                            "Renomeie o PDF antes de continuar."
                        )

                    else:

                        caminho_antigo = (
                            Path(__file__).resolve().parent.parent
                            / curriculo_atual["caminho_arquivo"]
                        ).resolve()

                        caminho_relativo = str(
                            Path("curriculos") / nome_arquivo
                        )

                        PASTA_CURRICULOS.mkdir(
                            parents=True,
                            exist_ok=True
                        )

                        with open(caminho_novo, "wb") as f:
                            f.write(novo_arquivo.getbuffer())

                        resultado = atualizar_curriculo(
                            int(curriculo_id),
                            novo_nome.strip(),
                            nova_area,
                            caminho_relativo
                        )

                        if resultado:

                            if (
                                caminho_antigo != caminho_novo.resolve()
                                and caminho_antigo.is_relative_to(
                                    PASTA_CURRICULOS.resolve()
                                )
                                and caminho_antigo.is_file()
                            ):
                                caminho_antigo.unlink()

                            st.success(
                                "Currículo atualizado com sucesso!"
                            )
                            st.rerun()

                        else:
                            caminho_novo.unlink(missing_ok=True)
                            st.error("Não foi possível atualizar o currículo.")


    # ==========================
    # EXCLUIR CURRÍCULO
    # ==========================

    st.markdown("---")

    st.subheader("Excluir currículo")

    opcoes = {
        f'{linha["nome"]} — {linha["area"]}': linha["id"]
        for _, linha in df.iterrows()
    }

    selecionado = st.selectbox(
        "Selecione o currículo",
        options=list(opcoes.keys())
    )

    if st.button("Excluir currículo", type="primary"):

        curriculo_id = opcoes[selecionado]

        resultado = excluir_curriculo(int(curriculo_id))

        if resultado:
            st.success("Currículo excluído com sucesso!")
            st.rerun()

        else:
            st.error(
                "Não foi possível excluir. "
                "Este currículo está vinculado a uma candidatura."
            )