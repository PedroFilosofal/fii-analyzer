import sys
from unittest.mock import patch

import pandas as pd

import main


def test_analise_fiis_atualiza_cotacao_da_carteira(monkeypatch, tmp_path):
    carteira = pd.DataFrame(
        {
            "ticker": ["MXRF11"],
            "quantidade": [10],
            "preco_medio": [9.0],
            "cotacao_atual": [8.0],
        }
    )
    analise = pd.DataFrame(
        {
            "ticker": ["MXRF11"],
            "cotacao": [10.0],
        }
    )
    caminho_saida = tmp_path / "resultado.xlsx"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "carteira.csv",
            "--analise-fiis",
            "--saida",
            str(caminho_saida),
        ],
    )

    with patch("main.carregar_carteira", return_value=carteira), patch(
        "main.validar_carteira"
    ), patch("main.analisar_carteira", return_value=carteira) as analisar, patch(
        "main.analisar_carteira_fiis", return_value=analise
    ), patch("main.exportar_excel"), patch("main.exportar_analise_fiis"):
        main.main()

    carteira_analisada = analisar.call_args.args[0]
    assert carteira_analisada.loc[0, "cotacao_atual"] == 10.0
