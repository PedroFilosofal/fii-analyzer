import pandas as pd
import pytest

from src.fundamentos import obter_fundamentos_fii


def criar_arquivo_fundamentos(tmp_path):
    caminho = tmp_path / "fundamentos.csv"
    pd.DataFrame(
        {
            "ticker": ["MXRF11", "VGHF11"],
            "valor_patrimonial_por_cota": [10.0, 8.5],
            "dividendos_12m": [0.96, 0.72],
            "data_referencia": ["2026-08-01", "2026-08-01"],
        }
    ).to_csv(caminho, index=False)
    return caminho


def test_obter_fundamentos_fii_normaliza_ticker(tmp_path):
    caminho = criar_arquivo_fundamentos(tmp_path)

    assert obter_fundamentos_fii("mxrf11", caminho) == {
        "valor_patrimonial_por_cota": 10.0,
        "dividendos_12m": 0.96,
        "data_referencia": "2026-08-01",
    }


def test_obter_fundamentos_fii_ticker_inexistente(tmp_path):
    caminho = criar_arquivo_fundamentos(tmp_path)

    with pytest.raises(ValueError, match="Fundamentos não encontrados"):
        obter_fundamentos_fii("TRXF11", caminho)


def test_obter_fundamentos_fii_rejeita_dados_incompletos(tmp_path):
    caminho = tmp_path / "fundamentos.csv"
    pd.DataFrame(
        {
            "ticker": ["MXRF11"],
            "valor_patrimonial_por_cota": [None],
            "dividendos_12m": [0.96],
        }
    ).to_csv(caminho, index=False)

    with pytest.raises(ValueError, match="Fundamentos incompletos"):
        obter_fundamentos_fii("MXRF11", caminho)
