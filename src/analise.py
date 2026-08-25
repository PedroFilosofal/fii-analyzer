"""Cálculos e classificação transparente de FIIs."""

import pandas as pd

from src.calculos import calcular_rentabilidade
from src.mercado import obter_dados_fii


def analisar_fii(ticker, preco_medio=None):
    dados = obter_dados_fii(ticker)
    cotacao = dados["cotacao"]
    valor_patrimonial = dados["valor_patrimonial_por_cota"]
    dividendos_12m = dados["dividendos_12m"]

    p_vp = cotacao / valor_patrimonial
    dividend_yield = dividendos_12m / cotacao
    desconto_premio = (valor_patrimonial - cotacao) / valor_patrimonial

    return {
        **dados,
        "preco_medio": _converter_para_float(preco_medio),
        "p_vp": p_vp,
        "dividend_yield": dividend_yield,
        "rentabilidade": _calcular_rentabilidade(cotacao, preco_medio),
        "desconto_premio": desconto_premio,
        "classificacao": classificar_oportunidade(p_vp, dividend_yield),
        "risco": "Não avaliado",
    }


def analisar_carteira_fiis(carteira):
    """Atualiza as cotações e compara todos os FIIs da carteira.

    A consulta de cotação é feita dentro de ``analisar_fii``. O preço médio,
    quando presente, é usado somente para a rentabilidade da posição.
    """
    if "ticker" not in carteira.columns:
        raise ValueError("A carteira deve conter a coluna: ticker")

    analises = []

    for _, posicao in carteira.iterrows():
        preco_medio = posicao.get("preco_medio")

        if pd.isna(preco_medio):
            preco_medio = None

        analises.append(
            analisar_fii(posicao["ticker"], preco_medio=preco_medio)
        )

    return pd.DataFrame(analises)


def classificar_oportunidade(p_vp, dividend_yield):
    """Classifica somente por valuation e DY; não é recomendação de compra."""
    if p_vp <= 0.95 and dividend_yield >= 0.08:
        return "Oportunidade"

    if p_vp > 1.10 or dividend_yield < 0.06:
        return "Atenção"

    return "Neutro"


def _calcular_rentabilidade(cotacao, preco_medio):
    if preco_medio is None:
        return None

    preco_medio = float(preco_medio)

    if preco_medio == 0:
        return None

    return calcular_rentabilidade(cotacao, preco_medio)


def _converter_para_float(valor):
    if valor is None:
        return None

    return float(valor)
