import requests

import pprint

import os

BASE_URL = "https://api.weatherapi.com/v1/current.json"


def buscar_clima():
    api_key = os.getenv("WEATHER_API_KEY")
    parametros = {
        "key": api_key,
        "q": "-10.01361,-37.89417",
        "lang": "pt"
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


    return temperatura, sensacao_termica, condicao, umidade,  vento, cidade, regiao, pais, ultima_atualizacao

temperatura, sensacao_termica, condicao, umidade, vento, cidade, regiao, pais, ultima_atualizacao = buscar_clima()
