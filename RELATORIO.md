# Relatório exploratório | Loja Vetor (dados fictícios)

**Período simulado:** setembro de 2026. **Origem:** `gerar_dados.py` (semente fixa). Nenhum número abaixo representa uma empresa real.

## 1. Tratamento dos dados

214 linhas foram geradas: 210 vendas válidas e quatro casos intencionalmente problemáticos. O pipeline descartou 1 pedido sem identificador, 1 pedido cancelado, 1 quantidade igual a zero e 1 pedido duplicado. A sequência de filtros é explícita e auditável em `auditoria_limpeza.csv`.

## 2. Indicadores gerais

- **210 pedidos válidos**, totalizando **352 unidades**.
- **Faturamento:** R$ 50.474,80.
- **Custo dos produtos:** R$ 26.324,00.
- **Lucro bruto:** R$ 24.150,80; margem bruta de aproximadamente **47,85%**.
- A soma do faturamento e do lucro bruto por canal e por produto concilia com os totais da base limpa (testes automatizados).

## 3. Análise por canal

| Canal | Pedidos | Faturamento | Lucro bruto |
|---|---:|---:|---:|
| Loja física | 112 | R$ 25.492,20 | R$ 12.119,40 |
| Site | 61 | R$ 14.449,60 | R$ 7.164,00 |
| Marketplace | 37 | R$ 10.533,00 | R$ 4.867,40 |

**Interpretação:** na simulação, a loja física concentrou a maior receita. Sem dados reais e custos operacionais de canal, não é possível afirmar qual canal seria o melhor negócio.

## 4. Ranking de produtos

Por **unidades**, o primeiro foi **Microfone USB (49 unidades)**, seguido de **Cabo USB-C (44)** e **Teclado mecânico (42)**. O ranking de unidades não deve ser confundido com ranking de margem ou lucratividade.

## 5. Metas simuladas por categoria

| Categoria | Meta | Faturamento | Resultado |
|---|---:|---:|---|
| Periféricos | R$ 10.000,00 | R$ 13.989,40 | Atingida |
| Acessórios | R$ 9.000,00 | R$ 7.369,80 | Abaixo |
| Armazenamento | R$ 10.000,00 | R$ 9.674,50 | Abaixo |
| Áudio | R$ 8.000,00 | R$ 19.441,10 | Atingida |

**Interpretação:** categorias Acessórios e Armazenamento ficaram abaixo de suas metas fictícias. Isso é uma propriedade do conjunto sintético, não uma recomendação comercial real.

## 6. Preparação para ML

A agregação `saida/diaria_ml.csv` tem **30 observações diárias** com pedidos, unidades, faturamento e lucro bruto. Na próxima versão, uma hipótese exploratória será prever a demanda futura a partir de dias anteriores, usando divisão temporal. Trinta pontos são insuficientes para conclusões robustas; o experimento deve ser apresentado como didático.
