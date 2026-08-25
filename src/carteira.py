from pathlib import Path

import pandas as pd

from src.calculos import (
    calcular_valor_investido,
    calcular_valor_atual,
    calcular_resultado,
    calcular_rentabilidade,
    calcular_peso,
)


def carregar_carteira(caminho):
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {caminho}"
        )

    if caminho.suffix.lower() == ".csv":
        return pd.read_csv(caminho)

    if caminho.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(caminho)

    raise ValueError(
        "Formato de arquivo não suportado. "
        "Use CSV ou Excel."
    )

def analisar_carteira(carteira):
    carteira = carteira.copy()

    carteira["valor_investido"] = carteira.apply(
        lambda linha: calcular_valor_investido(
            linha["quantidade"],
            linha["preco_medio"],
        ),
        axis=1,
    )

    carteira["valor_atual"] = carteira.apply(
        lambda linha: calcular_valor_atual(
            linha["quantidade"],
            linha["cotacao_atual"],
        ),
        axis=1,
    )

    carteira["resultado"] = carteira.apply(
        lambda linha: calcular_resultado(
            linha["valor_atual"],
            linha["valor_investido"],
        ),
        axis=1,
    )

    carteira["rentabilidade"] = carteira.apply(
        lambda linha: calcular_rentabilidade(
            linha["valor_atual"],
            linha["valor_investido"],
        ),
        axis=1,
    )

    patrimonio_total = carteira["valor_atual"].sum()

    carteira["peso"] = carteira.apply(
        lambda linha: calcular_peso(
            linha["valor_atual"],
            patrimonio_total,
        ),
        axis=1,
    )

    return carteira