from unittest.mock import Mock, patch

import pytest

from src.mercado import obter_cotacao, obter_dados_fii


def test_obter_cotacao_com_sucesso():
    resposta_simulada = Mock()
    resposta_simulada.json.return_value = {
        "results": [
            {
                "regularMarketPrice": 9.26
            }
        ]
    }

    with patch("src.mercado.requests.get", return_value=resposta_simulada):
        assert obter_cotacao("MXRF11") == 9.26

    resposta_simulada.raise_for_status.assert_called_once()


def test_obter_cotacao_converte_ticker_para_maiusculo():
    resposta_simulada = Mock()
    resposta_simulada.json.return_value = {
        "results": [
            {
                "regularMarketPrice": 9.26
            }
        ]
    }

    with patch("src.mercado.requests.get", return_value=resposta_simulada) as requisicao:
        obter_cotacao("mxrf11")

    requisicao.assert_called_once()

    url = requisicao.call_args.args[0]

    assert url.endswith("/MXRF11")


def test_obter_cotacao_ticker_nao_encontrado():
    resposta_simulada = Mock()
    resposta_simulada.json.return_value = {
        "results": []
    }

    with patch("src.mercado.requests.get", return_value=resposta_simulada):
        with pytest.raises(ValueError, match="Ticker não encontrado"):
            obter_cotacao("XXXX11")


def test_obter_cotacao_sem_preco():
    resposta_simulada = Mock()
    resposta_simulada.json.return_value = {
        "results": [
            {}
        ]
    }

    with patch("src.mercado.requests.get", return_value=resposta_simulada):
        with pytest.raises(
            ValueError,
            match="Cotação não disponível"
        ):
            obter_cotacao("MXRF11")


def test_obter_dados_fii_reune_cotacao_e_fundamentos():
    fundamentos = {
        "valor_patrimonial_por_cota": 10.0,
        "dividendos_12m": 0.96,
        "data_referencia": "2026-08-01",
    }

    with patch("src.mercado.obter_cotacao", return_value=9.26), patch(
        "src.mercado.obter_fundamentos_fii", return_value=fundamentos
    ):
        assert obter_dados_fii("mxrf11") == {
            "ticker": "MXRF11",
            "cotacao": 9.26,
            **fundamentos,
        }
