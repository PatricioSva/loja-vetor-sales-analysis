# Loja Vetor | Da Planilha ao Python (Projeto 002)

**Análise exploratória e automatização de dados de vendas de uma loja fictícia de produtos de tecnologia.** Projeto complementar à trilha de Matemática & Machine Learning, inspirado nas competências exercitadas na formação **Amazing Data & IA Lab (Nerd Data Lab)**. **Não** utiliza os dados, o nome ou os resultados do caso Café Tambaú.

> **Transparência:** os dados da Loja Vetor são **100% sintéticos**, gerados por código para fins educacionais. Não são vendas reais nem resultados observados de qualquer empresa. Projeto desenvolvido com assistência de IA; execução, análise crítica e experimentos próprios do estudante serão documentados nas próximas versões.

## Perguntas respondidas

1. Quanto faturou a loja e qual foi o lucro bruto calculado?
2. Qual canal gerou maior faturamento?
3. Quais produtos lideraram o ranking em unidades e quanto renderam de lucro bruto?
4. Quais categorias atingiram as metas **simuladas** de faturamento?
5. Como preparar uma série diária de vendas para experimentos futuros de Machine Learning?

## Resultados sintéticos de referência (setembro/2026)

| Indicador | Resultado |
|---|---:|
| Linhas brutas | 214 |
| Registros removidos na limpeza | 4 |
| Pedidos válidos | 210 |
| Unidades vendidas | 352 |
| Faturamento | R$ 50.474,80 |
| Lucro bruto | R$ 24.150,80 |
| Canal com maior faturamento | Loja física: R$ 25.492,20 |
| Produto líder por unidades | Microfone USB: 49 unidades |
| Metas atingidas | Periféricos e Áudio |

**Lucro bruto** = receita de vendas − custo de aquisição dos produtos. Não inclui impostos, frete, despesas fixas, comissões ou devoluções, portanto **não é lucro líquido**.

## Estrutura

```text
loja_vetor_analise_vendas/
├── dados/
│   ├── vendas_brutas.csv          # dados simulados com ruídos intencionais
│   └── metas.csv                  # metas fictícias por categoria
├── saida/
│   ├── vendas_limpas.csv
│   ├── canais.csv
│   ├── produtos.csv
│   ├── metas.csv
│   ├── diaria_ml.csv              # base diária para futuro ML
│   ├── auditoria_limpeza.csv
│   ├── faturamento_canais.png
│   └── lucro_produtos.png
├── entrega/
│   └── Loja_Vetor_Analise_Setembro_2026.xlsx
├── tests/test_analise.py
├── gerar_dados.py                 # reproduz os dados fictícios
├── analise.py                     # limpeza, agregação e gráficos
├── RELATORIO.md
├── REGISTRO.md
└── requirements.txt
```

## Como executar no Linux Mint

Abra esta pasta no terminal do VS Code:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analise.py
python -m unittest discover -s tests -v
```

Para reconstruir os CSVs fictícios de entrada, execute `python gerar_dados.py` antes de `python analise.py`.

A planilha `entrega/Loja_Vetor_Analise_Setembro_2026.xlsx` é um **artefato de entrega já preparado**, com abas de resumo, dados brutos, dados limpos, canais, produtos, metas, auditoria e série diária. Suas fórmulas de totais recalculam quando as vendas são editadas na própria planilha; ela não é regenerada automaticamente pelo script `analise.py`. Os arquivos CSV e gráficos em `saida/` são regenerados pelo script.

## Relação com Machine Learning

Este projeto **não treina um modelo preditivo**. Ele desenvolve a base de dados e a análise exploratória necessária para um próximo experimento. O arquivo `saida/diaria_ml.csv` contém receita, pedidos e unidades por dia; a próxima versão poderá construir uma previsão simples de demanda, com corte temporal entre treino e teste. Evitaremos prever receita a partir de variáveis que contenham a própria receita para não criar vazamento de informação.

Projeto complementar: [Regressão Linear do Zero](https://github.com/PatricioSva/regressao-linear-do-zero).

## Limitações

- A amostra foi gerada artificialmente, portanto os padrões não representam um negócio real.
- Os registros representam pedidos com um único tipo de produto cada, simplificação explícita.
- Metas também foram inventadas e não refletem metas de uma organização real.
- Alguns valores monetários são calculados em ponto flutuante; para sistemas financeiros reais, adotaríamos inteiros em centavos ou `Decimal`.
- A apresentação da planilha na atividade acadêmica depende dos requisitos e da aceitação do docente; isto **não é** uma substituição automaticamente autorizada para a planilha oficial da aula.

## Créditos e método

Desenvolvido como projeto educacional e de portfólio, com assistência de IA. O trabalho de revisão, execução no ambiente do estudante, interpretação de resultados e melhorias independentes é registrado em `REGISTRO.md`.
