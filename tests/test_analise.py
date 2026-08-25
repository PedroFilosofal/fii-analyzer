import math
from unittest.mock import patch

import pandas as pd
import pytest

from src.analise import analisar_carteira_fiis, analisar_fii


def test_analisar_fii_calcula_metricas_e_classificacao():
    dados_brutos = {
        "ticker": "MXRF11",
        "cotacao": 10.0,
        "valor_patrimonial_por_cota": 12.5,
        "dividendos_12m": 1.0,
        "data_referencia": "2026-08-01",
    }

    with patch("src.analise.obter_dados_fii", return_value=dados_brutos):
        analise = analisar_fii("MXRF11", preco_medio=9.0)

    assert analise["p_vp"] == 0.8
    assert analise["dividend_yield"] == 0.1
    assert math.isclose(analise["rentabilidade"], 1 / 9)
    assert analise["desconto_premio"] == 0.2
    assert analise["classificacao"] == "Oportunidade"
    assert analise["risco"] == "Não avaliado"


def test_analisar_fii_classifica_atencao():
    dados_brutos = {
        "ticker": "RBVA11",
        "cotacao": 12.0,
        "valor_patrimonial_por_cota": 10.0,
        "dividendos_12m": 0.6,
        "data_referencia": "2026-08-01",
    }

    with patch("src.analise.obter_dados_fii", return_value=dados_brutos):
        analise = analisar_fii("RBVA11")

    assert analise["classificacao"] == "Atenção"


def test_analisar_carteira_fiis_compara_todas_as_posicoes():
    carteira = pd.DataFrame(
        {
            "ticker": ["MXRF11", "VGHF11"],
            "preco_medio": [9.0, 8.0],
        }
    )

    with patch(
        "src.analise.analisar_fii",
        side_effect=[
            {"ticker": "MXRF11", "classificacao": "Neutro"},
            {"ticker": "VGHF11", "classificacao": "Atenção"},
        ],
    ) as analisar:
        comparacao = analisar_carteira_fiis(carteira)

    assert list(comparacao["ticker"]) == ["MXRF11", "VGHF11"]
    assert list(comparacao["classificacao"]) == ["Neutro", "Atenção"]
    assert analisar.call_args_list[0].args == ("MXRF11",)
    assert analisar.call_args_list[0].kwargs == {"preco_medio": 9.0}
    assert analisar.call_args_list[1].args == ("VGHF11",)
    assert analisar.call_args_list[1].kwargs == {"preco_medio": 8.0}


def test_analisar_carteira_fiis_exige_ticker():
    with pytest.raises(ValueError, match="ticker"):
        analisar_carteira_fiis(pd.DataFrame({"preco_medio": [10.0]}))
