COLUNAS_OBRIGATORIAS = [
    "ticker",
    "quantidade",
    "preco_medio",
    "cotacao_atual",
]


def validar_colunas(carteira):
    colunas_faltantes = [
        coluna
        for coluna in COLUNAS_OBRIGATORIAS
        if coluna not in carteira.columns
    ]

    if colunas_faltantes:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {colunas_faltantes}"
        )


def validar_valores(carteira):
    if carteira.empty:
        raise ValueError("A carteira está vazia.")

    if carteira["ticker"].isna().any():
        raise ValueError("Existem FIIs sem ticker.")

    if (carteira["quantidade"] <= 0).any():
        raise ValueError(
            "A quantidade de cotas deve ser maior que zero."
        )

    if (carteira["preco_medio"] <= 0).any():
        raise ValueError(
            "O preço médio deve ser maior que zero."
        )

    if (carteira["cotacao_atual"] <= 0).any():
        raise ValueError(
            "A cotação atual deve ser maior que zero."
        )


def validar_carteira(carteira):
    validar_colunas(carteira)
    validar_valores(carteira)

    return True