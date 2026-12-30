import requests

import os

import streamlit as st

BASE_URL = "https://api.weatherapi.com/v1/forecast.json"


def buscar_clima(local, dias=3):
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["WEATHER_API_KEY"]
        except (KeyError, FileNotFoundError):
            raise RuntimeError("Chave da API não configurada.")    
    parametros = {
        "key": api_key,
        "q": local,
        "lang": "pt",
        "days": dias
    }

    requisicao = requests.get(BASE_URL, params=parametros)
    dados = requisicao.json()

    temperatura = dados["current"]["temp_c"]
    sensacao_termica = dados["current"]["feelslike_c"]
    condicao = dados["current"]["condition"]["text"]
    umidade = dados["current"]["humidity"]
    vento = dados["current"]["wind_kph"]
    cidade = dados["location"]["name"]
    regiao = dados["location"]["region"]
    pais = dados["location"]["country"]
    ultima_atualizacao = dados["current"]["last_updated"]
    previsao = dados["forecast"]["forecastday"]
    return temperatura, sensacao_termica, condicao, umidade,  vento, cidade, regiao, pais, ultima_atualizacao, previsao
