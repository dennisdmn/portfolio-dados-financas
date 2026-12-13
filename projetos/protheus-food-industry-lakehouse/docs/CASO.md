[Alimenta Brasil](../README.md) / Exemplo de negócio

# Quanto da alta de um insumo chega ao resultado?

**Dos R$ 200 adicionais pagos na compra, R$ 60 chegam ao custo dos produtos vendidos no mês. Os R$ 140 restantes ficam no estoque.**

Este é um exemplo calculado manualmente para testar a futura implementação. Os valores são fictícios. O pipeline ainda não processa movimentos.

## Premissas

A fábrica começa com 100 kg de um insumo a R$ 10/kg. Compra outros 100 kg a R$ 12/kg, em vez dos R$ 10/kg previstos. Depois, consome 80 kg para produzir 80 unidades e vende 60 delas a R$ 20 por unidade.

Para isolar o efeito do preço, cada unidade consome 1 kg. Não há estoque inicial de produto acabado, perdas, impostos, custos de transformação ou produção em andamento. A receita é a mesma nos dois cenários.

## Memória de cálculo

Após a compra, o custo médio ponderado móvel é (R$ 1.000 + R$ 1.200) ÷ 200 kg = **R$ 11/kg**. A produção transfere R$ 880 da matéria-prima para produtos acabados. A venda leva 60 × R$ 11 ao resultado.

| Indicador | Compra a R$ 10/kg | Compra a R$ 12/kg | Variação |
|---|---:|---:|---:|
| Matéria-prima final · 120 kg | R$ 1.200 | R$ 1.320 | +R$ 120 |
| Produtos acabados finais · 20 un. | R$ 200 | R$ 220 | +R$ 20 |
| CPV · 60 un. | R$ 600 | R$ 660 | +R$ 60 |
| Receita · 60 un. | R$ 1.200 | R$ 1.200 | R$ 0 |
| Lucro bruto | R$ 600 | R$ 540 | −R$ 60 |
| Margem bruta | 50% | 45% | −5 p.p. |

## Controles para o futuro fechamento

- **Conciliação do custo** — R$ 1.320 de insumo + R$ 220 de produto acabado + R$ 660 de CPV = R$ 2.200 disponíveis. O consumo de R$ 880 é uma transferência interna.
- **Conciliação do desvio** — R$ 120 + R$ 20 + R$ 60 = R$ 200. Atribuir todo o aumento ao mês reduziria o resultado em R$ 140 a mais.
- **Decisão gerencial** — ao revisar a margem projetada, considerar os R$ 140 já incorporados aos estoques e o ritmo previsto de consumo e venda. O efeito futuro depende das compras e movimentações seguintes.

O primeiro teste integrado deverá reproduzir os dois cenários antes de introduzir perdas, custos indiretos ou vendas parciais de outros lotes.
