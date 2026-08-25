import argparse

from src.carteira import carregar_carteira, analisar_carteira
from src.validacao import validar_carteira
from src.analise import analisar_carteira_fiis
from src.exportador import exportar_analise_fiis, exportar_excel


def main():
    parser = argparse.ArgumentParser(
        description="Analisa uma carteira de Fundos Imobiliários."
    )

    parser.add_argument(
        "arquivo",
        help="Caminho para a carteira em CSV ou Excel.",
    )

    parser.add_argument(
        "-o",
        "--saida",
        default="output/carteira_analisada.xlsx",
        help="Caminho do arquivo Excel de saída.",
    )

    parser.add_argument(
        "--analise-fiis",
        action="store_true",
        help=(
            "Atualiza cotações pela Brapi e cria a aba 'Análise FIIs' "
            "no Excel."
        ),
    )

    args = parser.parse_args()

    print("📂 Carregando carteira...")

    carteira = carregar_carteira(args.arquivo)

    print("🔎 Validando dados...")

    validar_carteira(carteira)

    print("✅ Carteira válida!")

    analise = None

    if args.analise_fiis:
        print("📈 Atualizando cotações e analisando FIIs...")
        analise = analisar_carteira_fiis(carteira)
        cotacoes = analise.set_index("ticker")["cotacao"]
        carteira = carteira.copy()
        carteira["cotacao_atual"] = carteira["ticker"].map(cotacoes)

    print("📊 Analisando carteira...")

    resultado = analisar_carteira(carteira)

    print("📈 Gerando planilha Excel...")

    exportar_excel(resultado, args.saida)

    if analise is not None:
        exportar_analise_fiis(analise, args.saida)

    print(f"✅ Planilha criada: {args.saida}")


if __name__ == "__main__":
    main()
