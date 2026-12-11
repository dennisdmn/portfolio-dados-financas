# Modelo de dados — v0.8

Convenções: **PK** = chave primária (índice 1 do Protheus). **FK** = chave estrangeira.
Secundárias = FKs + índices alternativos (ordem 2 e 3, como o SIX). Códigos reais do Protheus
(SA1, SD2...). **Z*** = tabela customizada. Toda tabela transacional leva a FILIAL na PK.
Camada silver gera chaves inteiras (SK) para o modelo estrela do Power BI.
Itens da v0.1 aprovados pelo Dennis em 2026-12-05. v0.3 (2026-12-07): status das dimensões da Etapa 2 (CT1 v1.2, SM0, CTT, ZGE e SB1 v1) e relações da SB1 na seção 7. v0.4 (2026-12-09): SE4, SA3 e SA1 v1 aprovadas (D64–D92) e nota de consolidação na seção 8. v0.5 (2026-12-10): canal = CTH e segmento = SX5 (tabela SG), sem ZCN nem ZSG (D93–D97). v0.6 (2026-12-10): ZGE v2 mínima sem alçada nem hierarquia (D125); CTT_RESP customizado e mapa nativo do orçamento (D126, seção 7). v0.8 (2026-12-11): SF4 v1 aprovada na Etapa 2 (D143–D165), SG1 v1 aprovada (D166–D174), ZOC removida (conta orçamentária = PCOA010). v0.7 (2026-12-10): SE4 v1.2 com condições de compra (D132–D137) e SA2 v1.1 (condição 015 → 016).

## 1. Dimensões
| Tabela | Descrição | PK | FK / secundárias |
|---|---|---|---|
| SM0 | Empresas e filiais (01-01 Matriz, 01-02 Filial, 02-01 subsidiária) — v1 aprovada (D35–D39) | M0_CODIGO + M0_CODFIL (EMPFIL na silver, D36) | idx2: M0_CGC; M0_ZCONTR → SM0; M0_CODMUN → CC2 |
| SA1 | Clientes (com segmento e município) — v1 aprovada (D82–D92) | A1_COD + A1_LOJA | FK: A1_ZCANAL → CTH; A1_ZSEG → SX5 (SG, 3 posições); A1_EST + A1_COD_MUN → CC2; país → SYA |
| CC2 | Municípios — v1 aprovada (D107–D112); CC2_CODMUN com 5 dígitos, IBGE de 7 na silver | CC2_EST + CC2_CODMUN | CC2_ZREGIAO: domínio de 6 regiões na Premissas da CC2 (ZRG extinta, D138) |
| SYA | Países — v1 aprovada (D113–D115; 7 países de SA1/SA2) | YA_CODGI | FK: A1_PAIS e A2_PAIS → SYA; região = Exterior (UF EX) = domínio de regiões da CC2 (D138) |
| SA2 | Fornecedores — v1.1 aprovada (D98–D106, D137): 40 fornecedores (4 representantes da SA3 + 36 em MP, EMB, UTIL, SERV, IND), compartilhada; A2_ZCATEG customizado | A2_COD + A2_LOJA | idx2: A2_CGC; FK: A2_COND → SE4 (compras 013, 014, 016, 017, 018; sem 015); A2_CONTA → CT1; A2_NATUREZ → SED; A2_COD_MUN → CC2; A2_PAIS → SYA; A3_FORNECE (SA3) → SA2 |
| SE4 | Condições de pagamento (à vista, a prazo, parcelas) — D29; v1.2 aprovada (D64–D72, D93–D97, D132–D137): 12 de venda (001–012, canal CTH) + 5 de compra (013, 014, 016, 017, 018; E4_ZCANAL vazio; finalidade = canal vazio, na silver derivar do uso) | E4_CODIGO | usada em A1_COND (venda), A2_COND (compra), F2_COND, E1 (parcelas) |
| SA3 | Vendedores e representantes (A3_ALEMISS, A3_ALBAIXA) — D30; v1 aprovada (D73–D81) | A3_COD | FK: A1_VEND → SA3; F2_VEND1 → SA3 |
| SB1 | Produtos — v1 aprovada (D54–D63): 62 itens, tipos PA, PI, MP, EM, ME | B1_COD | idx2: B1_TIPO + B1_GRUPO; B1_ZEMPFI → SM0 (EMPFIL); B1_ZSKUMA → SB1 (ME → PA); B1_CONTA → CT1; B1_ZPERF → perfil do Configurador de Tributos |
| SG1 | Estrutura de produto, nativa (MATA200/PCPA200, TDN) — v1 aprovada (D166–D174): 89 linhas, 2 níveis (PA → PI + embalagens; PI → MP), receita por 1.000 L, perdas em G1_PERDA, vigência G1_INI/G1_FIM; sem campo Z | G1_COD + G1_COMP + G1_TRT | FK: G1_COD, G1_COMP → SB1; consumida por ordem de produção e custeio (Etapa 3) |
| SF4 | TES, nativa — v1 aprovada na Etapa 2 (D143–D165): 19 TES, 13 colunas; conta contábil e sinal NÃO se modelam na SF4 (D165), ficam no lançamento padrão e na silver; campos CBS/IBS/IS na SF4 NÃO CONFIRMADOS no TDN | F4_CODIGO | F2_/D2_TES e D1_TES → SF4 |
| SX5 | Tabelas genéricas: CFOP, CST, natureza e SG (segmentos de cliente — v1 aprovada, 8 segmentos, D130–D131; código SG provisório; chave de 3 posições = canal + segmento; D94) | X5_TABELA + X5_CHAVE | 1ª posição de X5_CHAVE → CTH_CLVL |
| CT1 | Plano de contas — v1.2 aprovada (D33, D34, D40, D53): 288 contas, máscara 11223 — multifuncional (BP, DRE gerencial e societária, CPC 51, DFC, EBITDA, IFRS 16, conta orçamentária, pacote) | CT1_CONTA | FK: CT1_CTASUP → CT1; CT1_CTAORC → conta orçamentária do PCO (PCOA010; tabela AK5 NÃO CONFIRMADA) |
| CTT | Centros de custo e de lucro — v1 aprovada (D41–D44): 48 centros, máscara 1-2-3 | CTT_CUSTO | FK: CTT_CCSUP → CTT; CTT_RESP → ZGE (CTT_RESP é campo customizado, sem equivalente nativo confirmado, D126); CTT_ZEMPFI → SM0 (EMPFIL) |
| CTD | Item contábil = proxy de centro de resultado por produto (mais "COMUM" para indiretos) | CTD_ITEM | FK: CTD_PRODUTO → SB1 |
| CTH | Classe de valor = canal de venda — v1 aprovada (D127–D129): 4 classes analíticas 1–4, compartilhada; lançamentos ligam por CT2_CLVLDB/CT2_CLVLCR (não CT2_CLVL) | CTH_FILIAL + CTH_CLVL | — |
| CTS | Layout de BP, DRE e DFC (visões) | CTS_CODPLA + CTS_ORDEM | faixa de contas → CT1 |
| SED | Naturezas financeiras — v1 aprovada (D116–D124): 38 naturezas, 21 analíticas, máscara 9.99.99; ED_ZDFC = grupo do DFC | ED_CODIGO | FK: ED_PAI → SED; ED_CONTA → CT1 (7 naturezas); A2_NATUREZ (SA2) → SED; receitas 1.01.01–04 ↔ CTH 1–4 (silver) |
| SA6 | Bancos | A6_COD + A6_AGENCIA + A6_NUMCON | — |
| SM2 | PTAX diário | M2_DATA | — |
| SN1 | Ativo imobilizado (cadastro) | N1_FILIAL + N1_CBASE + N1_ITEM | FK: filial → SM0 |
| ZGE | Gestores (responsáveis) — v2 mínima (D125): 18 gestores, sem alçada nem hierarquia | ZGE_CODIGO | FK: ZGE_CUSTO → CTT |
| ZVR | Versões e cenários (ORC, FC 3+9, REAL...) | ZVR_CODIGO | — |
| ZIX | Índices macro (IPCA, IGP-M, CDI, PTAX) | ZIX_CODIGO | — |
| ZTR | Alíquotas por tributo, ano e UF de destino (ICMS interestadual; IBS no destino) | ZTR_TRIBUTO + ZTR_ANO + ZTR_UF + ZTR_CST | FK: CST → SX5; UF → CC2 |
| DIM_TEMPO | Calendário | DATA | ano, mês, trimestre |

## 2. Fatos operacionais e fiscais
| Tabela | Descrição | PK | FK / secundárias | Linhas (completo → Excel) |
|---|---|---|---|---|
| SF2 | NF de saída, cabeçalho | F2_FILIAL + F2_DOC + F2_SERIE + F2_CLIENTE + F2_LOJA | SA1 (segmento e região atuais, ZHC extinta, D142) | ~40 mil → agregado |
| SD2 | NF de saída, itens (CPV, CBS, IBS, IS) | D2_FILIAL + D2_DOC + D2_SERIE + D2_CLIENTE + D2_LOJA + D2_ITEM | SF2, SB1, SF4, CTT, lote; idx2: D2_COD + D2_EMISSAO | ~150 mil → ~1,3 mil |
| SF1 | NF de entrada, cabeçalho | F1_FILIAL + F1_DOC + F1_SERIE + F1_FORNECE + F1_LOJA | SA2 | ~15 mil → agregado |
| SD1 | NF de entrada, itens | D1_FILIAL + D1_DOC + D1_SERIE + D1_FORNECE + D1_LOJA + D1_ITEM | SF1, SB1, SF4 | ~40 mil → agregado |
| SC2 | Ordens de produção | C2_FILIAL + C2_NUM + C2_ITEM + C2_SEQUEN | SB1 | ~3 mil → mesmo grão |
| SD3 | Movimentos internos | D3_FILIAL + D3_NUMSEQ + D3_COD | SB1, SC2 (D3_OP); idx2: D3_COD + D3_EMISSAO | ~100 mil → agregado |
| SB9 | Saldo mensal de estoque | B9_FILIAL + B9_COD + B9_LOCAL + B9_DATA | SB1 | ~2 mil → mesmo grão |
| SB2 | Saldo e custo médio atual | B2_FILIAL + B2_COD + B2_LOCAL | SB1 | pequena |
| KARDEX | Visão derivada de SD1 + SD2 + SD3 | filial + cód + local + data + seq + origem | SB1 | ~200 mil → mensal |
| ZCU | Custo unitário e CPV (relatório de margem) | ZCU_FILIAL + ZCU_ANOMES + ZCU_COD | SB1 | ~1,5 mil → mesmo grão |
| SF3 | Livro fiscal, cabeçalho | F3_FILIAL + F3_NFISCAL + F3_SERIE + F3_CLIEFOR + F3_LOJA + F3_CFO + F3_ALIQICM | SA1/SA2 | ~55 mil → agregado |
| SFT | Livro fiscal, itens | FT_FILIAL + FT_TIPOMOV + FT_SERIE + FT_NFISCAL + FT_CLIEFOR + FT_LOJA + FT_ITEM + FT_PRODUTO | SF3, SB1 | ~190 mil → agregado |
| ZAP | Apuração de impostos (ICMS por UF, para ST) | ZAP_FILIAL + ZAP_ANOMES + ZAP_TRIBUTO + ZAP_UF | ZTR, CC2 | ~1,5 mil → mesmo grão |

## 3. Fatos financeiros e contábeis
| Tabela | Descrição | PK | FK / secundárias | Linhas |
|---|---|---|---|---|
| SE1 | Títulos a receber | E1_FILIAL + E1_PREFIXO + E1_NUM + E1_PARCELA + E1_TIPO | SA1 | ~45 mil → aging mensal |
| SE2 | Títulos a pagar | E2_FILIAL + E2_PREFIXO + E2_NUM + E2_PARCELA + E2_TIPO + E2_FORNECE + E2_LOJA | SA2 | ~30 mil → aging mensal |
| SE3 | Comissões (base, %, emissão e baixa) — D30 | E3_FILIAL + E3_VEND + E3_PREFIXO + E3_NUM + E3_PARCELA + E3_SEQ | SA3, SE1 | ~45 mil → mensal por vendedor |
| SE5 | Movimento bancário (fonte do DFC direto) | E5_FILIAL + E5_DATA + E5_SEQ | SA6, SED; título → SE1/SE2 | ~90 mil → mensal por natureza |
| CT2 | Lançamentos contábeis (+ item e classe de valor: CT2_ITEMD/ITEMC, CT2_CLVLDB/CLVLCR) | CT2_FILIAL + CT2_DATA + CT2_LOTE + CT2_SBLOTE + CT2_DOC + CT2_LINHA + CT2_TPSALD | CT1 (déb. e créd.), CTT, CTD, CTH; CT2_ORIGEM → documento | ~1 milhão |
| CT3 | Saldo mensal conta × centro de custo | CT3_FILIAL + CT3_CONTA + CT3_CUSTO + CT3_DATA + CT3_MOEDA + CT3_TPSALD | CT1, CTT | ~50 mil → mesmo grão |
| CTI | Saldo mensal conta × centro de custo × item × classe | CTI_FILIAL + CTI_CONTA + CTI_CUSTO + CTI_ITEM + CTI_CLVL + CTI_DATA + CTI_MOEDA + CTI_TPSALD | CT1, CTT, CTD, CTH | ~100 mil |
| SN3 | Bem: saldos e taxa de depreciação | N3_FILIAL + N3_CBASE + N3_ITEM + N3_TIPO | SN1, CT1 | pequena |
| SN4 | Movimento mensal do imobilizado | N4_FILIAL + N4_CBASE + N4_ITEM + N4_DATA + N4_OCORR | SN1 | ~3 mil → mesmo grão |
| ZDV | Contratos de dívida (SAC ou PRICE) | ZDV_CONTRATO | ZIX (indexador) | pequena |
| ZDP | Cronograma da dívida | ZDP_CONTRATO + ZDP_PARCELA | ZDV | ~200 |
| ZAR | Contratos de arrendamento (IFRS 16) | ZAR_CONTRATO | SM0 | pequena |
| ZAC | Cronograma do arrendamento | ZAR_CONTRATO + ZAC_PARCELA | ZAR | ~300 |
| ZIC | Intercompany e eliminações | ZIC_ANOMES + ZIC_TIPO + ZIC_SEQ | SM0 (origem e destino), CT1 | ~500 |

Removida na v0.2: ZCO (ajustes de cut-off), pela D32.

## 4. Fatos de FP&A
| Tabela | Descrição | PK | FK / secundárias |
|---|---|---|---|
| ZIV | Séries macro | ZIV_INDICE + ZIV_DATA | ZIX |
| ZDR | Drivers de preço e volume (grão segmento × região × produto; canal vem do segmento; ~11 mil linhas) | ZDR_VERSAO + ZDR_ANOMES + ZDR_FILIAL + ZDR_SEGMENTO + ZDR_REGIAO + ZDR_PRODUTO | ZVR, SM0, SX5 (SG), domínio de regiões da CC2 (D138), SB1 |
| ZOR | Orçamento e forecast mensal (+ ZOR_ITEM e ZOR_CLVL em receita, CPV e despesas variáveis de venda — D31) | ZOR_VERSAO + ZOR_ANOMES + ZOR_FILIAL + ZOR_CONTA + ZOR_CUSTO | ZVR, CT1, CTT, CTD, CTH |
| ZPR | Premissas versionadas (com justificativa e **limites de materialidade**) | ZPR_VERSAO + ZPR_ID | ZVR |
| ZCX | Projetos de CAPEX | ZCX_PROJ | SM0 |
| ZCF | Fluxo do CAPEX (TIR, VPL, payback) | ZCX_PROJ + ZCF_ANOMES | ZCX |
| ZJD | Justificativas de desvios, enxuta (D141; seção 5); ZAJ, ZSV e ZPA extintas (D139, D140) | ZJD_ID | ver seção 5 |

## 5. ZJD — Justificativas de desvios
Grão: desvio (mês × conta × centro de custo × par de versões) × efeito. Um desvio pode ter várias linhas.

| Campo | Papel |
|---|---|
| ZJD_ID | **PK** |
| ZJD_ANOMES + ZJD_FILIAL + ZJD_CONTA + ZJD_CUSTO + ZJD_VERSAO_BASE + ZJD_VERSAO_COMP + ZJD_EFEITO | Chave natural única (índice 2) |
| ZJD_FILIAL, ZJD_CONTA, ZJD_CUSTO | FK → SM0, CT1, CTT |
| ZJD_VERSAO_BASE, ZJD_VERSAO_COMP | FK → ZVR |
| ZJD_ITEM e ZJD_CLVL (receita, CPV e despesas variáveis de venda — D31) | FK → CTD (proxy de produto) e CTH (canal) |
| ZJD_GESTOR, ZJD_REVISOR | FK → ZGE |
| ZJD_PLANOACAO | Texto livre do plano de ação (ZPA extinta, D140); ZJD_AJUSTE removido (ZAJ extinta, D139) |
| ZJD_TABORIG + ZJD_CHAVEORIG | Referência ao documento de origem (drill-through) |
| ZJD_VLRBASE, ZJD_VLRCOMP, ZJD_DESVIO, ZJD_VLRJUST | Valores (foto do desvio e parcela explicada) |
| ZJD_EFEITO | Volume, preço/taxa, custo variável, custo fixo, timing, evento, mix, câmbio, reclassificação |
| ZJD_NATUREZA | Recorrente ou pontual; permanente ou timing |
| ZJD_TEXTO, ZJD_EVIDENCIA | Justificativa e evidência |
| ZJD_STATUS | Rascunho, enviada, aceita, contestada, rejeitada |
| ZJD_QUALIDADE | Boa (3 critérios: causa, valor igual ao desvio, evidência), vaga (1 ou 2) ou sem evidência (nenhum); calculada por fórmula, com ajuste manual da Controladoria |
| ZJD_DTCRIA, ZJD_DTREV | Datas |

Regras: justificativa obrigatória se |desvio| passar do limite de materialidade (% e R$, por grupo de contas, em ZPR);
cobertura = % dos desvios materiais justificados; % explicado = soma de ZJD_VLRJUST ÷ desvio (meta 100%);
aging das pendentes por gestor.

## 5.1 Segmento e região
- Hierarquias: Canal → Segmento → Cliente; Região → UF → Município → Cliente (exportação: país).
- Fatos fiscais e comerciais (SF2, SD2, SF3, SFT) levam só a chave do cliente. Segmento, município e região vêm da SA1 e da CC2 (estado atual; ZHC extinta, D142).
- O razão contábil (CT2, CTI) **não** carrega segmento nem região: só produto (item) e canal (classe de valor), em receita, CPV e despesas variáveis de venda (D25 + D31).
  Rentabilidade por segmento e região sai da fato comercial (SD2 + ZCU).
- Segmentos iniciais (8): atacadista regional, distribuidor exclusivo, bar, restaurante, casa de eventos, taproom, e-commerce, importador.
- Regiões iniciais (6): Grande SP; Interior e litoral de SP; Sudeste (exceto SP); Sul; Centro-Oeste/Nordeste/Norte; Exterior.

## 6. Ligações principais
- Receita e custo: SD2 → SB1/SA1/CTH/SF4 → CT2 (CT2_ORIGEM) → CT1/CTT.
- Caixa: SE1 e SE2 → SE5 (baixa) → SED (classe do DFC).
- Orçamento: ZOR e ZDR → ZVR (versão); ajuste de gestor = nova versão no ZVR (ZAJ extinta, D139).
- Drill-through no Power BI: CT3/CTI → CT2 → documento de origem (SD2, SD1, SD3); desvio → ZJD.

## 7. Relações a modelar na silver e no Power BI (D45)
No Excel, cada dimensão é um arquivo próprio; abas de referência só copiam chaves para checagem. As relações abaixo são implementadas como FK na silver (Etapa 5) e como relacionamento no modelo do Power BI (Etapa 6).

| De | Para | Cardinalidade | Observação |
|---|---|---|---|
| CTT.CTT_ZEMPFI | SM0.EMPFIL | N:1 | Lotação do centro (D36, D42) |
| CTT.CTT_CCSUP | CTT.CTT_CUSTO | N:1 | Hierarquia (pai-filho; no Power BI, coluna de caminho com PATH) |
| CTT.CTT_RESP | ZGE.ZGE_CODIGO | N:1 | Gestor responsável pelo centro |
| ZGE.ZGE_CUSTO | CTT.CTT_CUSTO | N:1 | Centro de lotação do gestor; com CTT_RESP forma um ciclo: no Power BI, só uma das duas fica ativa (a outra via USERELATIONSHIP) |
| CT1.CT1_CTASUP | CT1.CT1_CONTA | N:1 | Hierarquia do plano |
| CT1.CT1_CTAORC | conta orçamentária do PCO (PCOA010) | N:1 | Conta orçamentária; ZOC extinta em 2026-12-10, tabela do PCOA010 NÃO CONFIRMADA |
| SB1.B1_ZEMPFI | SM0.EMPFIL | N:N | Estabelecimentos que usam o item (D55); o campo aceita lista ("0101;0102"): na silver, explodir em tabela ponte SB1 × SM0 |
| SB1.B1_ZSKUMA | SB1.B1_COD | N:1 | Mercadoria de revenda (ME) → produto acabado (PA) de origem (D56) |
| SB1.B1_CONTA | CT1.CT1_CONTA | N:1 | Conta de estoque (grupo 1103) |
| Fatos (CT2, CT3, CTI, ZOR, ZJD) | CT1, CTT, SM0 (EMPFIL) | N:1 | Esquema estrela; dimensões filtram os fatos |

Orçado × realizado (D126): usa as tabelas nativas do SIGAPCO (TDN, lista de tabelas pageId 271667086): AK5 contas orçamentárias, AK6 classes, AK1 planilha, AK3 estrutura, AK2 itens, AKE revisões, AKD lançamentos (movimentos e realizado), AL2 tipos de saldo, com CTT e CT1. O responsável por centro vem da CTT (CTT_RESP → ZGE). Alçada de aprovação (SAL/SAK em Compras; ALK/ALL/ALM no PCO) fora do escopo (D125). Campos dessas tabelas NÃO CONFIRMADOS: só os nomes foram lidos no TDN.

## 8. Consolidação no Protheus (nota, 2026-12-09)
- Consolidação nativa do Protheus: rotina **CTBA220**, com o parâmetro **MV_CONSOLD** (a empresa consolidadora fica à parte das consolidadas).
- **Consolidação Geral** exige o mesmo plano de contas, centro de custo, item contábil e classe de valor nas empresas (no projeto: CT1, CTT, CTD e CTH compartilhados).
- **Consolidação Configurada** usa um roteiro de consolidação (**CTBA240**).
- **ZIC** é tabela customizada do projeto (não nativa) para as eliminações intercompany (D38).
- Roteiro CTB a usar: **a confirmar**. Fontes consultadas: TDN (CTB0017) e artigo da Central TOTVS sobre MV_CONSOLD. Não verificado na documentação oficial além dessas fontes.
- Escopo: no portfólio a consolidação é feita na silver e no Power BI; esta nota só registra como o Protheus nativo faria.
