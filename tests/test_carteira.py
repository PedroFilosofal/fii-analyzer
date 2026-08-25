import math
import pandas as pd
import pytest

from src.carteira import analisar_carteira, carregar_carteira


def test_analisar_carteira():
    dados = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [12.00],
        }
    )

    resultado = analisar_carteira(dados)

    assert resultado.loc[0, "valor_investido"] == 100
    assert resultado.loc[0, "valor_atual"] == 120
    assert resultado.loc[0, "resultado"] == 20
    assert math.isclose(resultado.loc[0, "rentabilidade"], 0.20)
    assert resultado.loc[0, "peso"] == 1.0

def test_carregar_carteira():
    caminho = "data/carteira_exemplo.csv"

    carteira = pd.read_csv(caminho)

    assert len(carteira) == 4
    assert list(carteira["ticker"]) == [
        "MXRF11",
        "VGHF11",
        "TRXF11",
        "RBVA11",
    ]

def test_carregar_carteira_excel(tmp_path):
    caminho = tmp_path / "carteira.xlsx"

    dados = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [12.00],
        }
    )

    dados.to_excel(caminho, index=False)

    resultado = carregar_carteira(caminho)

    assert len(resultado) == 1
    assert resultado.loc[0, "ticker"] == "TEST11"

def test_formato_nao_suportado(tmp_path):
    caminho = tmp_path / "carteira.txt"

    caminho.write_text("dados")

    with pytest.raises(ValueError):
        carregar_carteira(caminho)