import os

import requests
from dotenv import load_dotenv

from src.fundamentos import obter_fundamentos_fii

load_dotenv()

BASE_URL = "https://brapi.dev/api/quote"
API_KEY = os.getenv("BRAPI_TOKEN")


def obter_cotacao(ticker):
    ticker = ticker.upper().strip()

    if not API_KEY:
        raise RuntimeError(
            "BRAPI_TOKEN não configurada."
        )

    url = f"{BASE_URL}/{ticker}"

    resposta = requests.get(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
        },
        timeout=10,
    )

    resposta.raise_for_status()

    dados = resposta.json()
    resultados = dados.get("results", [])

    if not resultados:
        raise ValueError(
            f"Ticker não encontrado: {ticker}"
        )

    cotacao = resultados[0].get("regularMarketPrice")

    if cotacao is None:
        raise ValueError(
            f"Cotação não disponível para: {ticker}"
        )

    return float(cotacao)


def obter_dados_fii(ticker):
    """Reúne a cotação atual e os fundamentos locais de um FII."""
    ticker = ticker.upper().strip()
    fundamentos = obter_fundamentos_fii(ticker)

    return {
        "ticker": ticker,
        "cotacao": obter_cotacao(ticker),
        **fundamentos,
    }
