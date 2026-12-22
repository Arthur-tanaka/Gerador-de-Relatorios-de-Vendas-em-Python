from pathlib import Path

from reader import carregar_csv
from analyzer import analisar_dados
from pdf import gerar_pdf
from charts import gerar_grafico_vendas_por_mes
from input_csv import criar_csv_interativo

# Caminhos relativos ao projeto, para funcionar a partir de qualquer pasta
BASE = Path(__file__).resolve().parent.parent
CSV_EXEMPLO = BASE / "data" / "vendas.csv"
CSV_CADASTRADO = BASE / "data" / "vendas_cadastradas.csv"
PASTA_RELATORIOS = BASE / "reports"


def escolher_csv():
    resposta = input("Cadastrar novas vendas? (s = cadastrar / n = usar data/vendas.csv): ")
    if resposta.strip().lower() == "s":
        criar_csv_interativo(CSV_CADASTRADO)
        return CSV_CADASTRADO
    return CSV_EXEMPLO


def main():
    df = carregar_csv(escolher_csv())

    metricas = analisar_dados(df)

    print("Total faturado", metricas["total_faturado"])
    print("Media", metricas["media"])
    print("Maior venda", metricas["maior_venda"])
    print("Menor venda", metricas["menor_venda"])
    print("\nVendas por mês:")
    print(metricas["vendas_por_mes"])

    PASTA_RELATORIOS.mkdir(exist_ok=True)
    grafico = PASTA_RELATORIOS / "vendas_por_mes.png"
    relatorio = PASTA_RELATORIOS / "relatorio.pdf"
    gerar_grafico_vendas_por_mes(metricas["vendas_por_mes"], grafico)
    gerar_pdf(metricas, grafico, relatorio)
    print(f"\nRelatório gerado em: {relatorio}")

if __name__ == "__main__":
    main()
