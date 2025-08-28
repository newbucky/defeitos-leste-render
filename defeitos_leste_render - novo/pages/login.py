import streamlit as st
from pages import admin, leste

def show_login():
    st.markdown("<h1 style='text-align: center;'>Acesso ao Sistema</h1>", unsafe_allow_html=True)
    username = st.text_input("Usuário")
    password = st.text_input("Senha", type="password")
    if st.button("Entrar"):
        if username == "admin" and password == "admin":
            admin.show_admin()
        elif username == "leste" and password == "leste123":
            leste.show_leste()
        else:
            st.error("Usuário ou senha inválidos.")
