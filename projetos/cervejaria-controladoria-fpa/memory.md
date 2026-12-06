# Memória do projeto — decisões estáveis

| ID | Tema | Decisão | Alternativa descartada |
|---|---|---|---|
| D01 | Cenário | Cervejaria artesanal fictícia | Café, chocolate |
| D02 | Estrutura | Matriz + Filial + subsidiária comercial 100% (eliminações de consolidação) | Só Matriz + Filial |
| D03 | Canais | Distribuidores, bares/restaurantes, taproom/e-commerce, exportação | Canal único |
| D04 | Produtos | MP, MI e PA com estrutura (BOM) | — |
| D05 | Período | Histórico 2024–2026; orçamento 2027–2029 | — |
| D06 | Forecast | 2027, jan–mar fictícios como realizado (3+9) | 1 mês de realizado |
| D07 | Fórmulas | Excel 365: PROCX e SOMASES | SOMARPRODUTO, ÍNDICE/CORRESP |
| D08 | Checagens | Só no Excel | Replicar no Databricks e no Power BI |
| D09 | DRE | Gerencial (custeio variável) e Societária (custo médio, CPC 51) + ponte | Só uma DRE |
| D10 | DFC | Direto e indireto, juros em financiamento, caixa mínimo que aciona captação | Caixa mínimo só monitorado |
| D11 | Dívida | SAC (CAPEX, CDI + spread) e PRICE (giro, prefixado, acionado pelo caixa mínimo) | Contrato único |
| D12 | Plano de contas | Multifuncional, sem plano referencial do SPED | Com referencial |
| D13 | Plataforma | Excel → Python → Databricks → Power BI; sem SQLite | SQLite |
| D14 | Idioma | README em português, sem versão bilíngue | Bilíngue |
| D15 | Granularidade | Excel agregado + amostra de documentos; grão completo no Databricks | Tudo no Excel |
| D16 | Power BI | Import com detalhe completo e drill-through; público; RLS em versão não pública | DirectQuery puro |
| D17 | GitHub | Monorepo público `portfolio-dados-financas`; projeto em `projetos/cervejaria-controladoria-fpa/` | Repositório separado |
| D18 | Versionamento | Commits por etapa; binários em Releases | Binários no histórico |
| D19 | Pastas | Pasta de trabalho no Drive; clone Git fora do Drive | Clone dentro do Drive |
| D20 | Modo de trabalho | Claude constrói, Dennis revisa; esquema das tabelas aprovado antes de materializar | — |
| D21 | Justificativas de desvios | Tabela fato ZJD no grão conta × centro de custo × mês × efeito; canal e produto só em receita e CPV | Texto livre fora do modelo |
| D22 | Materialidade | Limites (% e R$) por grupo de contas em Premissas (ZPR) | Sem limite |
| D23 | Segmento e região | ZSG (8 segmentos sob o canal), ZRG (6 regiões), CC2 (municípios); ZDR no grão segmento × região × produto; fora do razão contábil | Só canal |
| D24 | Segmento e região nas fatos | Fatos levam só a chave do cliente; segmento e região vêm da ZHC (histórico com vigência) pela data da NF | Gravar na NF; join com cadastro atual (distorce histórico) |
| D25 | Proxy de produto e canal na contabilidade | Item contábil (CTD) = produto + COMUM; classe de valor (CTH) = canal; em CT2, CTI, ZOR (receita e CPV) e ZJD | Conta por produto |
| D26 | Qualidade da justificativa | ZJD_QUALIDADE (Boa, Vaga, Sem evidência) por 3 critérios, fórmula + ajuste manual | Só status |
| D27 | Nomes de campos | Nomes do Protheus no bronze; nomes amigáveis no Power BI; chaves SK na silver | Nomes amigáveis em toda a cadeia |

## Premissas fixas (Pxx)
Status: "proposta" = sugerida pelo Claude, aguarda confirmação do Dennis.

| ID | Tema | Valor | Status |
|---|---|---|---|
| P01 | Semente aleatória | 42 (gerador Python e amostras do Excel) | Confirmada (2026-12-06) |
| P02 | Séries macro reais | BCB/SGS: IPCA (433), IGP-M (189), SELIC meta (432), PTAX venda (1); data de corte registrada na aba Premissas | Confirmada (2026-12-06) |
| P03 | Macro 2027–2029 | Mediana do Boletim Focus na data de corte; sem Focus para a série, premissa própria justificada na aba Decisoes | Confirmada (2026-12-06) |
| P04 | Clone Git local | `C:\dev\portfolio-dados-financas` (fora do Google Drive); commits e push só a partir daqui | Confirmada (2026-12-06) |

## Glossário
MC = margem de contribuição · CoefVar = coeficiente de variação · PVM = preço/volume/mix ·
MP = matéria-prima · MI = material intermediário · PA = produto acabado.
