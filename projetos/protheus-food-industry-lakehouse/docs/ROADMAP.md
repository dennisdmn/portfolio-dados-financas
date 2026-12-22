# Roteiro de desenvolvimento

Em todas as etapas, Dennis cria e executa cada parte manualmente com o Claude como tutor. Siga o [guia](../tutoria/APRENDIZADO.md).

A primeira entrega de negócio será um mês fechado da Alimenta Brasil S.A. A proposta abaixo orienta as próximas sessões. As decisões operacionais ainda precisam ser definidas com Dennis. Consulte o [estado](../tutoria/PROJECT_STATE.md) para saber onde retomar.

| Etapa | Entrega | Critério de aceite | Status |
|---|---|---|---|
| 1 | Ambiente | Catálogo, quatro schemas e volume acessíveis | Concluída |
| 2 | Dicionário | 830 campos, sem duplicidade por tabela e com ordem preservada | Concluída |
| 3 | DDL Bronze | Cinco tabelas Delta conferidas em duas execuções e histórico sem duplicação | Concluída (parcial) |
| 4 | NNR, SB1, SA1 e SA2 | Cadastros sintéticos reproduzíveis, chaves e compartilhamento documentados | Concluída |
| 5 | SG1 multinível | Componentes existentes, vigência válida, unidades compatíveis e ausência de ciclos | Concluída |
| 6 | Integridade SQL | Casos válidos passam e casos com órfãos, duplicatas e exclusão lógica indevida falham | Concluída |
| 7 | Compras e recebimento | Pedidos (SC7), notas de entrada (SF1) e itens (SD1) de jan/2024 a dez/2026, com quantidades e valores conciliados por documento e item | Em planejamento |
| 8 | Estoque e média móvel | Saldo físico e financeiro conferido após cada movimento, incluindo estornos | Não iniciada |
| 9 | Produção | Consumo previsto e real, rendimento e perda explicados por ordem | Não iniciada |
| 10 | Absorção | Materiais, mão de obra e custos indiretos conciliados, com ociosidade evidenciada | Não iniciada |
| 11 | Faturamento e CPV | Venda, devolução, baixa de estoque e custo vinculados por item | Não iniciada |
| 12 | Financeiro e contabilidade | Títulos e baixas reconciliados, débitos iguais a créditos por lote | Não iniciada |
| 13 | Fechamento | Estoques, produção em processo, CPV e DRE reconciliados no mês | Não iniciada |
| 14 | Gold | Granularidade declarada, chaves validadas e totais iguais aos da Silver | Não iniciada |
| 15 | Power BI | DRE e margem por produto e cliente conferidas com consultas de referência | Não iniciada |
| 16 | DRE gerencial e contábil | Ponte entre margem de contribuição e resultado por absorção explica custos fixos em estoque e diferenças de classificação | Não iniciada |
| 17 | Balanço patrimonial e caixa | Ativo igual a passivo mais patrimônio líquido. DFC direta e indireta chegam à mesma variação de caixa | Não iniciada |
| 18 | Orçamento, realizado e forecast | Preservar versões por mês e centro de custo. Separar períodos fechados dos projetados e reconciliar preço, volume e mix com o desvio total | Não iniciada |
| 19 | CAPEX e dívida | Fluxos de investimento sustentam VPL, TIR quando aplicável e prazo de retorno. Saldo inicial da dívida, captações e amortizações reconciliam o saldo final | Não iniciada |
| 20 | Cenários tributários | Fontes, datas de vigência, premissas e diferenças para o cenário-base documentadas por produto | Não iniciada |

**Status em 18/12/2026.** Etapas 1, 2, 4, 5 e 6: concluídas (ambiente, dicionário, cadastros e BOM; veja [CADASTROS.md](CADASTROS.md)). Etapa 3: concluída em parte: as cinco tabelas Delta foram criadas, conferidas e executadas mais de uma vez, mas o histórico do dicionário (`metadata.dict_fields_history`) foi adiado. Etapa 5: os testes de vigência (`G1_INI` menor ou igual a `G1_FIM`) e de unidades compatíveis passaram a existir no notebook `02_integridade_bronze` (células 5 e 6). Etapa 6: o notebook `02_integridade_bronze` tem 5 verificações em SQL (chave duplicada, órfãos, exclusão lógica, vigência e unidades), todas sem problema nos dados reais, e 5 casos ruins com defeito injetado em views temporárias, todos detectados. Etapa 7: em preparação (decisões de 18/12/2026 abaixo): `bronze.sf4` com 4 TES de entrada e campos fiscais dos 12 insumos na `bronze.sb1` já gravados; SC7, SF1 e SD1 ainda sem carga. Demais etapas: não iniciadas. O detalhe de cada sessão fica em [PROJECT_STATE.md](../tutoria/PROJECT_STATE.md).

## Decisões de 18/12/2026 (etapa 7)

- **Escopo:** pedido de compra (SC7), cabeçalho da nota de entrada (SF1) e itens da nota de entrada (SD1), porque o forecast depende de pedidos e de notas com itens.
- **Histórico:** 36 meses, de jan/2024 a dez/2026. Isso exige recarregar a SG1 com `G1_INI` em 20240101 (vigência atual começa em 20260101). O mês fechado da etapa 13 será escolhido depois, dentro desse período.
- **Regime tributário:** Lucro Real, com PIS e Cofins não cumulativos. Impostos recuperáveis das compras não compõem o custo do estoque.
- **Impostos nas notas de entrada:** alíquotas fixas por item (ICMS, IPI, PIS e Cofins). A tabela de alíquotas e a regra do `D1_CUSTO` líquido de tributos recuperáveis serão aprovadas por Dennis antes de qualquer carga. As regras exatas do Protheus não foram verificadas no dicionário.
- **Etapa 20:** 2024 e 2025 no regime atual. 2026 no regime atual mais CBS 0,9% e IBS 0,1% de teste (informativos, compensados com PIS e Cofins). 2027 em diante como cenário de reforma. Alíquotas plenas serão buscadas em fonte oficial, com data de consulta, na própria etapa.

### Premissas fiscais e TES de entrada (aprovadas por Dennis em 18/12/2026)

- **Simplificação de vigência:** impostos fixos nos 36 meses, com o regime vigente até 31/03/2026. A LC 224/2025 passa a valer em 01/04/2026 (itens de alíquota zero pagam 10% da alíquota-padrão, ou seja, 0,165% de PIS e 0,76% de Cofins, exceto cesta básica). Efeito estimado de até 0,925% do custo do item, documentado como simplificação e tratado na etapa 20.
- **Alíquotas:** PIS/Cofins 1,65% e 7,6%; farinha de trigo e açúcar com 0% (fonte: agregadores, não oficial). ICMS 18% (SP interna) e 12% (interestadual para SP), sem benefícios estaduais. IPI conforme a TIPI (Planalto): zero para a maioria; filme BOPP 9,75% e caixa de papelão 15% vêm de agregadores. A NCM da gordura vegetal (1517.90.90) é escolha do projeto. Fontes consultadas em 18/12/2026.
- **TES de entrada na `bronze.sf4` (filial 01):** 101 (CFOP 1101, com crédito PIS/Cofins), 102 (1101, sem crédito), 201 (2101, com crédito) e 202 (2101, sem crédito). A regra de uso: 102/202 para farinha e açúcar, 101/201 para os demais. `B1_TE` guarda o TES de fornecedor em SP; fornecedor de outra UF usa 201/202 no `D1_TES`; `D1_CF` vem de `F4_CF`. A convenção real do Protheus para `F4_CF` ("101" ou "1101") não foi verificada.
- **IPI:** o crédito tem valor só nas embalagens (EM), porque os PA têm alíquota zero; a manutenção do crédito (Lei 9.779/1999, art. 11) é conhecimento do tutor e deve ser confirmada na etapa 11.
- **Devolução de venda (CFOP 1201/2201, `F1_TIPO` D):** fica para a etapa de vendas (11). Lá entram o par de TES e a taxa de devolução como parâmetro mensal por produto, na mesma tabela de premissas que alimenta a demanda. A decisão "modelar devolução: sim ou não" fica pendente. O dicionário não traz combo para `F1_TIPO` e `D1_TIPO`; o domínio (N, D, B, I, P, C) é conhecimento do tutor e entra como constante comentada na validação da SF1.

### Premissas do histórico e do forecast (decisão de 18/12/2026)

- **Histórico 2024–2026 é realizado sintético.** Os parâmetros do gerador (volume-base por PA em 2024, crescimento de 6% em 2025 e 5% em 2026, pesos mensais de sazonalidade por família, reajustes de preço, perda de 2% e estoque-alvo de 20%) ficam como constantes comentadas nos notebooks, versionadas no GitHub. O analista não edita o histórico: alterar um número reescreveria o passado e quebraria custos e fechamentos.
- **Cálculo por script.** O notebook `03_demanda_historica` calcula a demanda de 36 meses × 5 PA: base × (1 + crescimento do ano) × peso do mês, com os pesos normalizados pela média da família. Cadeia: demanda de vendas → plano de produção (produção = venda + variação do estoque-alvo de PA, pois um modelo industrial sem estoque de PA não teria custeio por absorção nem variação de estoque) → explosão da BOM → compras. O notebook `04_bronze_compras` parte do plano de produção. **Decisões aprovadas por Dennis em 22/12/2026:** estoque-alvo de PA = 25% da demanda do mês seguinte (cerca de uma semana); estoque-alvo de PI = 10% do consumo do mês seguinte (Dennis: fábrica de alimentos não opera com PI zerado; a proposta anterior, PI sem estoque, foi descartada); estoque-alvo de MP e EM = 20% do consumo do mês seguinte (notebook 04); estoques iniciais zero em jan/2024; em dez/2026 o "mês seguinte" repete o próprio dez/2026 (simplificação). Produção por nível: PA primeiro; o consumo de PI vem da produção de PA pela BOM; depois PI, e assim por diante. **Parâmetros da demanda (notebook 03):** bases mensais de 2024 PA0001 120.000, PA0002 80.000, PA0003 100.000, PA0004 150.000 e PA0005 130.000; famílias derivadas da BOM (PA0001 a PA0003 usam a película de biscoito, PA0004 e PA0005 a de macarrão); crescimento 0% (2024), 6% (2025) e 5% (2026), acumulado em fator 1,000, 1,060 e 1,113; pesos mensais de BISCOITO 0,90 0,85 0,90 0,95 0,95 0,95 0,95 0,95 1,00 1,10 1,30 1,20 e de MACARRAO 0,95 0,90 0,95 1,00 1,00 1,20 1,20 1,05 1,00 0,90 0,90 0,95 (ambos com média 1,00). Demanda = base × fator do ano × peso do mês ÷ média da família, arredondada para unidade inteira (ROUND_HALF_UP).
- **Excel é para premissas futuras.** Orçamento e forecast (2027 em diante) usarão um `.xlsx` editável pelo analista, criado na etapa de forecast. Teste de 18/12/2026: o Databricks Free Edition (serverless) leu uma aba do `.xlsx` do volume com `pandas.read_excel` depois de `%pip install openpyxl`; sem a biblioteca, a leitura falha com `ImportError`. A instalação vale por sessão, então a célula de instalação fica no notebook que ler o Excel.

## Como controlar o escopo

A primeira demonstração usa o [caso do insumo](CASO.md) como referência de cálculo. A etapa 13 exige também um mês completo com custos industriais. Só depois ampliar o modelo financeiro, usando os [critérios de integração](INTEGRACAO.md). O planejamento se conecta ao mesmo razão e às mesmas dimensões do fechamento.

Na etapa 18, investigar desvios por conta, centro de custo, mês e efeito. Registrar justificativas acima dos limites de materialidade definidos com Dennis. Avaliar Excel como interface de premissas e comparar os totais com a camada Gold. Manter as regras de negócio rastreáveis.

Consolidação entre empresas e arrendamentos só entram se o cenário da Alimenta Brasil justificar esses módulos. Não repetir automaticamente o desenho societário anterior.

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
