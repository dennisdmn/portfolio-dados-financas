[Alimenta Brasil](../README.md) / Decisões de arquitetura e negócio

# Integração dos estudos de controladoria

Em 13/12/2026, a Alimenta Brasil passou a concentrar o portfólio. A Cervejaria foi encerrada após a etapa de cadastros. A [memória de decisões](https://github.com/dennisdmn/portfolio-dados-financas/blob/eba336fb4f59cb7d0071c9c087f6f2e749246c31/projetos/cervejaria-controladoria-fpa/memory.md), o [modelo v0.8](https://github.com/dennisdmn/portfolio-dados-financas/blob/eba336fb4f59cb7d0071c9c087f6f2e749246c31/projetos/cervejaria-controladoria-fpa/docs/modelo_dados.md) e o [registro das 16 dimensões](https://github.com/dennisdmn/portfolio-dados-financas/blob/eba336fb4f59cb7d0071c9c087f6f2e749246c31/projetos/cervejaria-controladoria-fpa/progress.md) permanecem no histórico. A branch `arquivo/cervejaria-etapa-2` preserva a versão anterior. As releases históricas pertencem ao estudo encerrado.

## O que a fonte permite

O [dicionário consultado](https://github.com/Johnnni/protheus-dicionario/tree/bdefa039ced1ff5ca68cf72b0be77e980ec62f42) descreve 10.630 tabelas. Fornece metadados para construir estruturas. Os cadastros operacionais, documentos e movimentos da fábrica precisam ser simulados. Não há confirmação de licença de redistribuição nem da release do ERP.

A consulta por código encontrou 14 das 16 definições nos caminhos `tabelas/<inicial>/<código>.json`. A contagem abaixo é de campos na fonte. Coincidência de código não garante equivalência de chaves, campos customizados ou regras.

| Cadastro anterior | Campos | Uso na Alimenta Brasil |
|---|---:|---|
| SB1 · produtos | 290 | Contrato atual. Redefinir itens, unidades e embalagens para alimentos |
| SA1 · clientes | 259 | Contrato atual. Validar filial, código e loja |
| SA2 · fornecedores | 241 | Contrato atual. Separar cadastro e condição comercial |
| SG1 · estrutura | 26 | Contrato atual. Criar receitas próprias, vigência, perdas e controle de ciclos |
| CT1 · plano de contas | 81 | Mapear estoque, produção, CPV e linhas da DRE |
| CTT · centros de custo | 89 | Separar produção, apoio e despesas e documentar rateios |
| SE4 · condições de pagamento | 28 | Projetar parcelas e vencimentos |
| SED · naturezas | 111 | Conciliar títulos e fluxo de caixa |
| SF4 · tipos de entrada e saída | 287 | Qualificar operações e efeitos no estoque. Rever premissas fiscais |
| SA3 · vendedores | 95 | Avaliar na análise comercial |
| CC2 · municípios | 16 | Regionalização, quando necessária |
| SYA · países | 22 | Ativar apenas se a análise exigir países |
| CTH · classes de valores | 38 | Validar se o uso para canal é adequado antes de adotá-lo |
| SX5 · tabelas auxiliares | 6 | Conferir domínio e vigência antes de modelar segmentos |
| SM0 · empresas e filiais | Não localizada | Definir a filial piloto. Investigar outra fonte ou identificar extensão explícita |
| ZGE · gestores | Não localizada | Customização do estudo anterior. Adiar até existir requisito de responsabilidade orçamentária |

**NNR** acrescenta 14 campos de locais de estoque às quatro estruturas em comum. O [contrato ativo](../knowledge/sources.json) segue com cinco arquivos. As demais definições são candidatas. Antes de incorporar uma delas, verificar a origem e as chaves, adicionar testes, versionar o manifesto e preservar o histórico.

## Decisões de reaproveitamento

| Tema | O que aproveitar | O que rever |
|---|---|---|
| Indústria | Estrutura multinível, vigência, rendimento e perdas | Fórmulas, litros por receita, produtos e códigos da cervejaria |
| Custeio | Média móvel no estoque, absorção na produção e ponte para a visão gerencial | Critérios de rateio e custos fixos retidos em estoque |
| Planejamento | Orçamento por direcionadores, previsão revisada, análise de preço, volume e mix | Calendário, moeda, premissas e limites de materialidade |
| Caixa e investimentos | Fluxos direto e indireto, dívida e avaliação de investimentos | Taxas, prazos, indexadores, caixa mínimo e contratos |
| Controles | Validação de chaves, conciliações e rastreabilidade por documento | Executar verificações nas camadas de dados e no relatório |
| Escopo | Um mês, uma filial piloto e uma família de produtos | Consolidação, arrendamentos e tributação ficam para etapas posteriores |

Não importar planilhas, lançamentos ou premissas tributárias de bebidas como dados da fábrica. Não herdar as antigas instruções de execução por agentes. A [tutoria manual](../tutoria/CLAUDE.md) permanece em vigor.
