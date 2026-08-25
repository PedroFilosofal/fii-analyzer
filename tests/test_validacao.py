import pandas as pd
import pytest

from src.validacao import validar_carteira


def carteira_valida():
    return pd.DataFrame(
        {
            "ticker": ["MXRF11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [9.85],
        }
    )


def test_carteira_valida():
    carteira = carteira_valida()

    assert validar_carteira(carteira) is True


def test_coluna_obrigatoria_faltando():
    carteira = carteira_valida().drop(
        columns=["cotacao_atual"]
    )

    with pytest.raises(ValueError):
        validar_carteira(carteira)


def test_carteira_vazia():
    carteira = pd.DataFrame(
        columns=[
            "ticker",
            "quantidade",
            "preco_medio",
            "cotacao_atual",
        ]
    )

    with pytest.raises(ValueError):
        validar_carteira(carteira)


def test_quantidade_negativa():
    carteira = carteira_valida()
    carteira.loc[0, "quantidade"] = -5

    with pytest.raises(ValueError):
        validar_carteira(carteira)


def test_preco_medio_negativo():
    carteira = carteira_valida()
    carteira.loc[0, "preco_medio"] = -10

    with pytest.raises(ValueError):
        validar_carteira(carteira)


def test_cotacao_negativa():
    carteira = carteira_valida()
    carteira.loc[0, "cotacao_atual"] = -9

    with pytest.raises(ValueError):
        validar_carteira(carteira)