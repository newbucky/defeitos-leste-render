import streamlit as st
import pandas as pd
import os

def show_admin():
    st.title("Área do Administrador")
    st.subheader("Importar arquivo Excel de defeitos")

    uploaded_file = st.file_uploader("Escolha o arquivo Excel", type=["xlsx"])
    if uploaded_file:
        df = pd.read_excel(uploaded_file, sheet_name="Relatorio", engine="openpyxl")
        df.to_csv("data/defeitos_leste.csv", index=False)
        st.success("Arquivo importado com sucesso!")

    st.subheader("Fotos enviadas pelo usuário 'leste'")
    photo_files = os.listdir("photos")
    for photo in photo_files:
        st.image(f"photos/{photo}", caption=photo, use_column_width=True)

    st.subheader("Registros de fechamento")
    if os.path.exists("data/fechamentos.csv"):
        df_fechamentos = pd.read_csv("data/fechamentos.csv")
        st.dataframe(df_fechamentos)
    else:
        st.info("Nenhum fechamento registrado ainda.")
