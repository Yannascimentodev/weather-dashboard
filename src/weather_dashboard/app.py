
import streamlit as st

from weather_dashboard.api import buscar_clima


st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

st.title("Weather Dashboard")
st.write("Consulte as condições climáticas de qualquer cidade.")

with st.form("pesquisa_clima"):
    local = st.text_input(
        "Pesquisar cidade",
        placeholder="Ex.: São Paulo"
    )

    pesquisar = st.form_submit_button("Buscar clima")

if pesquisar and local.strip():
    dados_clima = buscar_clima(local.strip())

    st.subheader(f"{dados_clima[5]}, {dados_clima[6]}")
    st.caption(f"Última atualização: {dados_clima[8]}")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Temperatura", f"{dados_clima[0]} °C")

    with col2:
        st.metric("Sensação térmica", f"{dados_clima[1]} °C")

    with col3:
        st.metric("Condição", dados_clima[2])

    col4, col5 = st.columns(2)

    with col4:
        st.metric("Umidade", f"{dados_clima[3]}%")

    with col5:
        st.metric("Vento", f"{dados_clima[4]} km/h")
