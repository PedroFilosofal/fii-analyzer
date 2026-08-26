import pandas as pd

from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.chart import PieChart, BarChart, Reference

def exportar_excel(carteira, caminho):
    caminho = Path(caminho)

    caminho.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(
        caminho,
        engine="openpyxl",
    ) as writer:

        carteira.to_excel(
            writer,
            sheet_name="Carteira",
            index=False,
        )

        resumo = {
    "Indicador": [
        "Total investido",
        "Patrimônio atual",
        "Resultado total",
        "Rentabilidade",
        "Número de FIIs",
        "Total de cotas",
        "Melhor desempenho",
        "Pior desempenho",
        "Maior posição",
        "Concentração da maior posição",
    ],
    "Valor": [
        carteira["valor_investido"].sum(),
        carteira["valor_atual"].sum(),
        carteira["resultado"].sum(),
        (
            carteira["valor_atual"].sum()
            / carteira["valor_investido"].sum()
        ) - 1,
        len(carteira),
        carteira["quantidade"].sum(),
        carteira.loc[
            carteira["rentabilidade"].idxmax(),
            "ticker",
        ],
        carteira.loc[
            carteira["rentabilidade"].idxmin(),
            "ticker",
        ],
        carteira.loc[
            carteira["valor_atual"].idxmax(),
            "ticker",
        ],
        carteira["peso"].max(),
    ],
}
    

        pd.DataFrame(resumo).to_excel(
            writer,
            sheet_name="Resumo",
            index=False,
        )

    formatar_excel(caminho)


def exportar_analise_fiis(analise, caminho):
    """Acrescenta a comparação de FIIs a uma planilha já exportada."""
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError(
            "Exporte a carteira antes de adicionar a análise de FIIs."
        )

    with pd.ExcelWriter(
        caminho,
        engine="openpyxl",
        mode="a",
        if_sheet_exists="replace",
    ) as writer:
        analise.to_excel(
            writer,
            sheet_name="Análise FIIs",
            index=False,
        )

    _formatar_aba_analise(caminho)


def _formatar_aba_analise(caminho):
    workbook = load_workbook(caminho)
    worksheet = workbook["Análise FIIs"]
    worksheet.freeze_panes = "A2"

    for cell in worksheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")

    colunas_monetarias = {
        "cotacao",
        "valor_patrimonial_por_cota",
        "dividendos_12m",
        "preco_medio",
    }
    colunas_percentuais = {
        "p_vp",
        "dividend_yield",
        "rentabilidade",
        "desconto_premio",
    }

    for coluna in worksheet.iter_cols():
        cabecalho = coluna[0].value

        for cell in coluna[1:]:
            if cabecalho in colunas_monetarias:
                cell.number_format = 'R$ #,##0.00'
            elif cabecalho in colunas_percentuais:
                cell.number_format = "0.00%"

        largura = max(len(str(cell.value or "")) for cell in coluna) + 2
        worksheet.column_dimensions[coluna[0].column_letter].width = largura
    workbook.save(caminho)


def formatar_excel(caminho):
    workbook = load_workbook(caminho)

    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"

        for cell in worksheet[1]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")

        for column in worksheet.columns:
            max_length = 0

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value)),
                    )

            worksheet.column_dimensions[
                column[0].column_letter
            ].width = max_length + 2

    carteira = workbook["Carteira"]
    resumo = workbook["Resumo"]

    # Gráfico de distribuição da carteira
    grafico_pizza = PieChart()

    dados_pizza = Reference(
        carteira,
        min_col=9,
        min_row=1,
        max_row=carteira.max_row,
    )

    categorias_pizza = Reference(
        carteira,
        min_col=1,
        min_row=2,
        max_row=carteira.max_row,
    )

    grafico_pizza.add_data(
        dados_pizza,
        titles_from_data=True,
    )

    grafico_pizza.set_categories(categorias_pizza)

    grafico_pizza.title = "Distribuição da Carteira"
    grafico_pizza.height = 8
    grafico_pizza.width = 12

    resumo.add_chart(
        grafico_pizza,
        "D2",
    )

    # Formatação monetária
    colunas_monetarias = [
        "C",
        "D",
        "E",
        "F",
        "G",
    ]

    for coluna in colunas_monetarias:
        for cell in carteira[coluna][1:]:
            cell.number_format = "R$ #,##0.00"

    # Formatação percentual
    colunas_percentuais = [
        "H",
        "I",
    ]

    for coluna in colunas_percentuais:
        for cell in carteira[coluna][1:]:
            cell.number_format = "0.00%"

    # Formatação da aba Resumo
    for cell in resumo["B"][1:]:
        if cell.row in [1, 2, 3]:
            cell.number_format = "R$ #,##0.00"

        elif cell.row in [4, 10]:
            cell.number_format = "0.00%"

        elif cell.row in [5, 6]:
            cell.number_format = "0"

    # Gráfico de rentabilidade
    grafico_barras = BarChart()

    dados_rentabilidade = Reference(
        carteira,
        min_col=8,
        min_row=1,
        max_row=carteira.max_row,
    )

    categorias_rentabilidade = Reference(
        carteira,
        min_col=1,
        min_row=2,
        max_row=carteira.max_row,
    )

    grafico_barras.add_data(
        dados_rentabilidade,
        titles_from_data=True,
    )

    grafico_barras.set_categories(
        categorias_rentabilidade
    )

    grafico_barras.title = "Rentabilidade por FII"
    grafico_barras.y_axis.title = "Rentabilidade"
    grafico_barras.x_axis.title = "FII"

    grafico_barras.height = 8
    grafico_barras.width = 12

    resumo.add_chart(
        grafico_barras,
        "D20",
    )

    # Salva somente depois de adicionar os dois gráficos
    workbook.save(caminho)
