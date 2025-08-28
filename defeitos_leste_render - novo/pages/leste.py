import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from geopy.distance import geodesic
import os

def show_leste():
    st.title("Área do Usuário Leste")

    if not os.path.exists("data/defeitos_leste.csv"):
        st.warning("Arquivo de defeitos ainda não foi importado pelo administrador.")
        return

    df = pd.read_csv("data/defeitos_leste.csv")

    estrutura = st.text_input("Buscar estrutura pelo nome")
    if estrutura:
        resultados = df[df["ESTRUTURA"].astype(str).str.contains(estrutura, case=False, na=False)]
        st.write(f"{len(resultados)} resultados encontrados.")
        for _, row in resultados.iterrows():
            st.markdown(f"**Estrutura:** {row['ESTRUTURA']}")
            st.markdown(f"**Defeito:** {row['DEFEITO']}")
            st.markdown(f"**Instalação:** {row['INSTALACAO']}")
            st.markdown(f"**Data de Detecção:** {row['DATA_DETECCAO']}")
            lat = str(row["LATITUDE"]).replace(",", ".")
            lon = str(row["LONGITUDE"]).replace(",", ".")
            if lat and lon:
                url = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
                st.markdown(f"[Abrir no Google Maps]({url})", unsafe_allow_html=True)

    st.subheader("Localização atual")
    user_lat = st.number_input("Latitude atual", format="%.6f")
    user_lon = st.number_input("Longitude atual", format="%.6f")

    if st.button("Estou aqui"):
        mapa = folium.Map(location=[user_lat, user_lon], zoom_start=15)
        folium.Marker([user_lat, user_lon], tooltip="Você está aqui", icon=folium.Icon(color="blue")).add_to(mapa)

        for _, row in df.iterrows():
            try:
                lat = float(str(row["LATITUDE"]).replace(",", "."))
                lon = float(str(row["LONGITUDE"]).replace(",", "."))
                distancia = geodesic((user_lat, user_lon), (lat, lon)).meters
                if distancia <= 300:
                    popup = folium.Popup(f"""
                        <b>ESTRUTURA:</b> {row['ESTRUTURA']}<br>
                        <b>DEFEITO:</b> {row['DEFEITO']}<br>
                        <b>QUANTIDADE:</b> {row['QUANTIDADE']}<br>
                        <b>INSTALACAO:</b> {row['INSTALACAO']}<br>
                        <b>DATA_DETECCAO:</b> {row['DATA_DETECCAO']}<br>
                        <button onclick="window.location.href='/fechar?estrutura={row['ESTRUTURA']}'">Fechar</button>
                    """, max_width=300)
                    folium.Marker([lat, lon], tooltip=row["ESTRUTURA"], popup=popup, icon=folium.Icon(color="red")).add_to(mapa)
            except:
                continue

        st_folium(mapa, width=700, height=500)

    st.subheader("Fechar estrutura manualmente")
    estrutura_fechar = st.text_input("Nome da estrutura para fechar")
    if estrutura_fechar:
        foto = st.file_uploader("Enviar foto da estrutura", type=["jpg", "jpeg", "png"])
        if foto:
            photo_path = f"photos/{estrutura_fechar}.jpg"
            with open(photo_path, "wb") as f:
                f.write(foto.getbuffer())
            st.success("Foto enviada com sucesso.")

            info = df[df["ESTRUTURA"].astype(str) == estrutura_fechar]
            if not info.empty:
                row = info.iloc[0]
                registro = {
                    "ESTRUTURA": row["ESTRUTURA"],
                    "DEFEITO": row["DEFEITO"],
                    "QUANTIDADE": row["QUANTIDADE"],
                    "INSTALACAO": row["INSTALACAO"],
                    "DATA_DETECCAO": row["DATA_DETECCAO"]
                }
                fechamentos_path = "data/fechamentos.csv"
                if os.path.exists(fechamentos_path):
                    df_fechamentos = pd.read_csv(fechamentos_path)
                    df_fechamentos = pd.concat([df_fechamentos, pd.DataFrame([registro])], ignore_index=True)
                else:
                    df_fechamentos = pd.DataFrame([registro])
                df_fechamentos.to_csv(fechamentos_path, index=False)
                st.success("Registro de fechamento salvo.")
