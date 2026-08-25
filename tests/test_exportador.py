from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

from src.exportador import exportar_analise_fiis, exportar_excel


def test_exportar_excel(tmp_path):
    carteira = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [12.00],
            "valor_investido": [100.00],
            "valor_atual": [120.00],
            "resultado": [20.00],
            "rentabilidade": [0.20],
            "peso": [1.00],
        }
    )

    caminho = tmp_path / "teste.xlsx"

    exportar_excel(carteira, caminho)

    assert Path(caminho).exists()

    workbook = load_workbook(caminho)

    assert "Carteira" in workbook.sheetnames
    assert "Resumo" in workbook.sheetnames

    workbook.close()


def test_resumo_excel(tmp_path):
    carteira = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [12.00],
            "valor_investido": [100.00],
            "valor_atual": [120.00],
            "resultado": [20.00],
            "rentabilidade": [0.20],
            "peso": [1.00],
        }
    )

    caminho = tmp_path / "teste_resumo.xlsx"

    exportar_excel(carteira, caminho)

    resumo = pd.read_excel(
        caminho,
        sheet_name="Resumo",
    )

    assert resumo.loc[0, "Valor"] == 100
    assert resumo.loc[1, "Valor"] == 120
    assert resumo.loc[2, "Valor"] == 20


def test_exportar_analise_fiis_cria_aba_comparativa(tmp_path):
    carteira = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "quantidade": [10],
            "preco_medio": [10.00],
            "cotacao_atual": [12.00],
            "valor_investido": [100.00],
            "valor_atual": [120.00],
            "resultado": [20.00],
            "rentabilidade": [0.20],
            "peso": [1.00],
        }
    )
    analise = pd.DataFrame(
        {
            "ticker": ["TEST11"],
            "cotacao": [12.00],
            "p_vp": [0.9],
            "dividend_yield": [0.1],
            "classificacao": ["Oportunidade"],
        }
    )
    caminho = tmp_path / "teste_analise.xlsx"

    exportar_excel(carteira, caminho)
    exportar_analise_fiis(analise, caminho)

    resultado = pd.read_excel(caminho, sheet_name="Análise FIIs")

    assert list(resultado["ticker"]) == ["TEST11"]
    assert resultado.loc[0, "classificacao"] == "Oportunidade"
