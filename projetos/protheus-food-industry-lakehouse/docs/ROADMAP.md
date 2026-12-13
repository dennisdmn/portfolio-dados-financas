# Roteiro de desenvolvimento

Em todas as etapas, Dennis cria e executa cada parte manualmente com o Claude como tutor. Siga o [guia](APRENDIZADO.md).

A primeira entrega de negócio será um mês fechado da Alimenta Brasil S.A. A proposta abaixo orienta as próximas sessões. As decisões operacionais ainda precisam ser definidas com Dennis. Consulte o [estado](../PROJECT_STATE.md) para saber onde retomar.

| Etapa | Entrega | Critério de aceite |
|---|---|---|
| 1 | Ambiente | Catálogo, quatro schemas e volume acessíveis |
| 2 | Dicionário | 830 campos, sem duplicidade por tabela e com ordem preservada |
| 3 | DDL Bronze | Cinco tabelas Delta conferidas em duas execuções e histórico sem duplicação |
| 4 | NNR, SB1, SA1 e SA2 | Cadastros sintéticos reproduzíveis, chaves e compartilhamento documentados |
| 5 | SG1 multinível | Componentes existentes, vigência válida, unidades compatíveis e ausência de ciclos |
| 6 | Integridade SQL | Casos válidos passam e casos com órfãos, duplicatas e exclusão lógica indevida falham |
| 7 | Compras e recebimento | Quantidades e valores de entrada conciliados por documento e item |
| 8 | Estoque e média móvel | Saldo físico e financeiro conferido após cada movimento, incluindo estornos |
| 9 | Produção | Consumo previsto e real, rendimento e perda explicados por ordem |
| 10 | Absorção | Materiais, mão de obra e custos indiretos conciliados, com ociosidade evidenciada |
| 11 | Faturamento e CPV | Venda, devolução, baixa de estoque e custo vinculados por item |
| 12 | Financeiro e contabilidade | Títulos e baixas reconciliados, débitos iguais a créditos por lote |
| 13 | Fechamento | Estoques, produção em processo, CPV e DRE reconciliados no mês |
| 14 | Gold | Granularidade declarada, chaves validadas e totais iguais aos da Silver |
| 15 | Power BI | DRE e margem por produto e cliente conferidas com consultas de referência |
| 16 | Cenários tributários | Premissas versionadas e diferença para o cenário-base demonstrada |

## Regras de negócio a validar antes de gerar movimentos

1. Escolher um mês, uma filial piloto, locais de estoque, produtos e unidades. Fixar a semente dos geradores e documentar o saldo inicial.
2. Definir a sequência de movimentos por data, hora e desempate estável. Especificar como tratar saldo zero, estoque negativo, frete, impostos recuperáveis, devoluções, perdas e arredondamento.
3. Na entrada comum, calcular a nova média dividindo o valor anterior mais o custo da entrada pela quantidade anterior mais a quantidade recebida. Na saída comum, aplicar a média vigente. Usar Decimal e DECIMAL. Testar separadamente as exceções.
4. Definir o direcionador de rateio, a capacidade normal e o tratamento da ociosidade. Separar o custo dos produtos concluídos do saldo em elaboração.
5. Rastrear cada indicador até documento, item, ordem e movimento. Registrar diferenças em quantidade e valor, com causa e tolerância de arredondamento aprovada.

## Provas do fechamento

- Por item e local, saldo inicial mais entradas menos saídas deve coincidir com o saldo final, em quantidade e valor, considerando ajustes com sinal.
- Em elaboração, saldo inicial mais custos incorporados menos transferências e baixas deve coincidir com o saldo final.
- Conciliar as baixas por venda líquidas de devoluções com o CPV contábil. Isolar outras baixas.
- Conferir se a receita líquida menos o CPV resulta na margem bruta apresentada na DRE e se os recortes por produto somam o total.

A primeira demonstração deve explicar a margem de um produto, o impacto de uma variação de preço de insumo e a diferença entre consumo previsto e real.
