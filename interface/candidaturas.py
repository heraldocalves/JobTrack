import streamlit as st
import pandas as pd

from database.consultar_candidaturas import obter_candidaturas
from database.consultar_historico import obter_historico
from database.gerenciar_candidaturas import (
    atualizar_status,
    atualizar_observacoes
)


STATUS = {
    "candidatado": "Candidatado",
    "teste": "Teste",
    "entrevista": "Entrevista",
    "oferta": "Oferta",
    "recusada": "Recusada"
}


def exibir_candidaturas():

    st.title("Minhas candidaturas")
    st.caption("Acompanhe seus processos seletivos.")

    candidaturas = obter_candidaturas()

    if not candidaturas:
        st.info("Você ainda não possui candidaturas registradas.")
        return

    df = pd.DataFrame([dict(c) for c in candidaturas])

    df["status_exibicao"] = df["status"].map(STATUS)

    # ==========================
    # TABELA DE CANDIDATURAS
    # ==========================

    st.subheader("Processos seletivos")

    df_exibicao = df[
        [
            "id",
            "empresa",
            "cargo",
            "data_candidatura",
            "status_exibicao",
            "curriculo"
        ]
    ].rename(
        columns={
            "id": "ID",
            "empresa": "Empresa",
            "cargo": "Cargo",
            "data_candidatura": "Data da candidatura",
            "status_exibicao": "Status",
            "curriculo": "Currículo utilizado"
        }
    )

    st.dataframe(
        df_exibicao,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # ==========================
    # SELEÇÃO DA CANDIDATURA
    # ==========================

    st.subheader("Detalhes do processo")

    opcoes = {
        f'{linha["empresa"]} — {linha["cargo"]} (ID {linha["id"]})':
        linha["id"]
        for _, linha in df.iterrows()
    }

    selecionado = st.selectbox(
        "Selecione uma candidatura",
        options=list(opcoes.keys())
    )

    candidatura_id = opcoes[selecionado]

    candidatura = df[
        df["id"] == candidatura_id
    ].iloc[0]

    # ==========================
    # INFORMAÇÕES DO PROCESSO
    # ==========================

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Empresa**")
            st.write(candidatura["empresa"])

            st.markdown("**Cargo**")
            st.write(candidatura["cargo"])

            st.markdown("**Data da candidatura**")
            st.write(candidatura["data_candidatura"])

        with col2:
            st.markdown("**Currículo utilizado**")
            st.write(candidatura["curriculo"])

            st.markdown("**Status atual**")
            st.write(STATUS.get(candidatura["status"]))

    st.markdown("---")

    # ==========================
    # ATUALIZAR STATUS
    # ==========================

    st.subheader("Atualizar status")

    status_atual = candidatura["status"]

    novo_status = st.selectbox(
        "Novo status",
        options=list(STATUS.keys()),
        format_func=lambda x: STATUS[x],
        index=list(STATUS.keys()).index(status_atual),
        key="novo_status"
    )

    if st.button("Atualizar status"):

        if novo_status == status_atual:
            st.warning("O status selecionado já é o atual.")

        else:
            atualizar_status(
                int(candidatura_id),
                novo_status
            )

            st.success("Status atualizado com sucesso!")
            st.rerun()

    st.markdown("---")

    # ==========================
    # OBSERVAÇÕES
    # ==========================

    st.subheader("Observações")

    observacoes = st.text_area(
        "Anotações sobre o processo seletivo",
        value=(
            candidatura["observacoes"]
            if candidatura["observacoes"]
            else ""
        ),
        height=150,
        key=f"observacoes_{candidatura_id}"
    )

    if st.button("Salvar observações"):

        atualizar_observacoes(
            int(candidatura_id),
            observacoes
        )

        st.success("Observações salvas com sucesso!")
        st.rerun()

    st.markdown("---")

    # ==========================
    # HISTÓRICO DE MOVIMENTAÇÕES
    # ==========================

    st.subheader("Histórico de movimentações")

    historico = obter_historico(int(candidatura_id))

    if not historico:
        st.info("Nenhuma movimentação registrada.")

    else:

        for registro in historico:

            status_legivel = STATUS.get(
                registro["status"],
                registro["status"]
            )

            with st.container(border=True):

                st.markdown(f"**{status_legivel}**")
                st.caption(registro["data_mudanca"])
            