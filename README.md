# Dashboard de Vendas Porsche

Dashboard interativa em HTML (arquivo único) que transforma uma planilha de 100 vendas da Porsche em indicadores, gráficos e filtros, publicada no GitHub Pages. Projeto do desafio da DIO no curso de Criando Agentes de Tratamento de Dados.

**Dashboard publicada:** https://SEU-USUARIO.github.io/dashboard-vendas-porsche/

![Tela da dashboard](docs/print-dashboard.png)
![Filtro aplicado](docs/print-filtro.png)

## Perguntas de negócio

| Pergunta | Visual | Por que importa |
|---|---|---|
| Quais modelos trazem mais receita? | Barras horizontais (líder em vermelho) | Mostra onde concentrar estoque e esforço comercial; volume e receita nem sempre andam juntos. |
| A receita está crescendo ano a ano? | Linha dupla: receita e número de vendas | Separa crescimento por volume de crescimento por ticket. |
| Como os clientes pagam? | Rosca com participação e ticket médio no tooltip | Orienta parcerias com bancos, consórcio e leasing. |

Indicadores de topo: total de vendas, receita total, ticket médio e modelo que mais fatura.

Filtros: modelo, estado, cidade (a lista se ajusta ao estado escolhido), ano e forma de pagamento, todos combináveis, com botão para limpar.

## Tratamento da base

1. Mantive só as colunas sanitizadas: `id, modelo, cidade, estado, ano, preco, pagamento`.
2. Converti `preco` e `ano` em número e colei como valores, sem fórmulas.
3. Exportei para `data/vendas_porsche.csv` (UTF-8).
4. Conferi que não há dado sensível (nome, CPF, telefone, e-mail), já que a base fica embutida no HTML.
5. Rodei `python scripts/csv_para_html.py` para embutir o CSV no `index.html`.

## Prompt usado

```
Crie uma dashboard em HTML, em um único arquivo, para 100 vendas da Porsche
com as colunas modelo, cidade, estado, ano, preco e pagamento.
Ela deve responder três perguntas de negócio:
1. Quais modelos trazem mais receita?
2. A receita está crescendo ano a ano?
3. Como os clientes pagam?
Inclua indicadores de topo (vendas, receita, ticket médio, modelo líder) e
filtros combináveis por modelo, estado, cidade, ano e pagamento.
Visual inspirado na Porsche: cinza claro, vermelho como destaque, petróleo
como cor secundária, tipografia Barlow. Use Chart.js e suporte a modo escuro.
```

**O que mudou até a versão final:**
- A pergunta "qual cidade vende mais" virou "como os clientes pagam", que gera decisão mais clara.
- O filtro de cidade passou a depender do estado escolhido.
- O gráfico por ano ganhou a linha de número de vendas, para separar volume de preço.
- Mensagem amigável quando o recorte não tem vendas.

## Ferramenta usada

<!-- Ajuste para o seu caso: ChatGPT com Canvas, agente com skill ou os dois -->
Gerei e refinei a dashboard com IA em linguagem natural e publiquei o `index.html` no GitHub Pages.

## Estrutura

```
├── index.html                 # dashboard (dados embutidos)
├── data/vendas_porsche.csv    # base tratada
├── scripts/csv_para_html.py   # embute o CSV no index.html
├── scripts/gerar_exemplo.py   # gera base de exemplo para testes
└── docs/                      # prints da dashboard
```

## Como rodar e publicar

1. Abra o `index.html` no navegador (precisa de internet para fontes e Chart.js).
2. Para trocar a base: substitua `data/vendas_porsche.csv` mantendo os nomes das colunas e rode `python scripts/csv_para_html.py`.
3. Publicação: Settings → Pages → Deploy from a branch → `main` / `root`.

## Próximos passos

- Comparar a versão do Canvas com a do agente com skill.
- Tratar os registros `INVALID` da base crua com uma segunda regra.
- Criar uma versão no estilo dos componentes do Power BI.
