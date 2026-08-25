def calcular_valor_investido(quantidade, preco_medio):
    return quantidade * preco_medio


def calcular_valor_atual(quantidade, cotacao_atual):
    return quantidade * cotacao_atual


def calcular_resultado(valor_atual, valor_investido):
    return valor_atual - valor_investido


def calcular_rentabilidade(valor_atual, valor_investido):
    if valor_investido == 0:
        return 0

    return (valor_atual / valor_investido) - 1


def calcular_peso(valor_atual, patrimonio_total):
    if patrimonio_total == 0:
        return 0

    return valor_atual / patrimonio_total