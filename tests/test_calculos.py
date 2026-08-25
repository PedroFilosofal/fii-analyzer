import math
from src.calculos import (
    calcular_valor_investido,
    calcular_valor_atual,
    calcular_resultado,
    calcular_rentabilidade,
    calcular_peso,
)


def test_valor_investido():
    assert calcular_valor_investido(10, 10) == 100


def test_valor_atual():
    assert calcular_valor_atual(10, 12) == 120


def test_resultado():
    assert calcular_resultado(120, 100) == 20


def test_rentabilidade():
    assert math.isclose(calcular_rentabilidade(120, 100), 0.20)


def test_peso():
    assert calcular_peso(200, 1000) == 0.20