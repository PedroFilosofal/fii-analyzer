from pathlib import Path

import pandas as pd


CAMINHO_PADRAO = Path("data/fundamentos_fii.csv")
COLUNAS_OBRIGATORIAS = [
    "ticker",
    "valor_patrimonial_por_cota",
    "dividendos_12m",
]


def obter_fundamentos_fii(ticker, caminho=CAMINHO_PADRAO):
    """Obtém fundamentos cadastrados localmente para um FII.

    O CSV permite registrar a data de referência de cada dado, para que a
    análise não confunda informações históricas com dados atuais de mercado.
    """
    fundamentos = carregar_fundamentos(caminho)
    ticker = ticker.upper().strip()
    encontrado = fundamentos[fundamentos["ticker"] == ticker]

    if encontrado.empty:
        raise ValueError(f"Fundamentos não encontrados para: {ticker}")

    dados = encontrado.iloc[0]

    if pd.isna(dados["valor_patrimonial_por_cota"]) or pd.isna(
        dados["dividendos_12m"]
    ):
        raise ValueError(f"Fundamentos incompletos para: {ticker}")

    return {
        "valor_patrimonial_por_cota": float(
            dados["valor_patrimonial_por_cota"]
        ),
        "dividendos_12m": float(dados["dividendos_12m"]),
        "data_referencia": _normalizar_data(dados.get("data_referencia")),
    }


def carregar_fundamentos(caminho=CAMINHO_PADRAO):
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    fundamentos = pd.read_csv(caminho)
    colunas_faltando = set(COLUNAS_OBRIGATORIAS) - set(fundamentos.columns)

    if colunas_faltando:
        nomes = ", ".join(sorted(colunas_faltando))
        raise ValueError(f"Colunas obrigatórias ausentes: {nomes}")

    fundamentos = fundamentos.copy()
    fundamentos["ticker"] = fundamentos["ticker"].str.upper().str.strip()

    return fundamentos


def _normalizar_data(data_referencia):
    if pd.isna(data_referencia):
        return None

    return str(data_referencia)
