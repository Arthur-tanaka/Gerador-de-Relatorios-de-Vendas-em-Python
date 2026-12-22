# 📊 Gerador de Relatórios de Vendas em Python

Lê um arquivo CSV com dados de vendas, calcula métricas e gera um relatório em PDF com gráfico mensal.

## 🔧 Funcionalidades

- Leitura de vendas a partir de um CSV de exemplo
- Cadastro opcional de novas vendas pelo terminal
- Cálculo de métricas:
  - total faturado
  - média de vendas
  - maior e menor venda
  - vendas agregadas por mês
- Gráfico mensal de vendas com Matplotlib
- Relatório em PDF com resumo e gráfico

## 💻 Como executar

É necessário ter o Python 3.12 ou superior instalado.

```bash
git clone https://github.com/Arthur-tanaka/Gerador-de-Relatorios-de-Vendas-em-Python.git
cd Gerador-de-Relatorios-de-Vendas-em-Python
pip install -r requirements.txt
python "Gerador de relatorios/src/main.py"
```

Ao iniciar, o programa pergunta se você quer cadastrar novas vendas:

- **n**: usa os dados de exemplo de `data/vendas.csv`;
- **s**: pede as vendas no terminal e salva em `data/vendas_cadastradas.csv`, sem alterar o exemplo. Um novo cadastro substitui o anterior.

O relatório é salvo em `Gerador de relatorios/reports/relatorio.pdf`, junto com o gráfico `vendas_por_mes.png`.

## 📄 Formato do CSV

| Coluna | Exemplo |
|--------|---------|
| `data` | `2024-01-05` |
| `produto` | `Teclado Mecânico` |
| `categoria` (opcional, não usada nos cálculos) | `Periféricos` |
| `quantidade` | `2` |
| `preco_unitario` | `350.00` |

## 🗂️ Estrutura

- `main.py`: ponto de entrada
- `input_csv.py`: cadastro de vendas pelo terminal
- `reader.py`: leitura do CSV
- `analyzer.py`: cálculo das métricas
- `charts.py`: geração do gráfico
- `pdf.py`: geração do PDF

## 🛠️ Tecnologias

Python, Pandas, Matplotlib e FPDF.

## 🧠 Aprendizados

- Manipulação e análise de dados com Pandas
- Tratamento de erros e depuração
- Organização de projetos em camadas
- Geração de relatórios automatizados
- Integração entre análise de dados, visualização e entrega final
