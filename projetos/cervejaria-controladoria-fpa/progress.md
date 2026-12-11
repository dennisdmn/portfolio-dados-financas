# Progresso

Etapa atual: 2 ENCERRADA em 2026-12-11; próxima, Etapa 3 (gerador Python: fatos, semente 42). Dimensões vigentes, todas com release publicada: CT1 v1.2, SM0 v1, CTT v1, ZGE v2 (mínima), SB1 v1.2, SE4 v1.2, SA3 v1.1, SA1 v1.2, SA2 v1.1, CC2 v1.1, SYA v1, SED v1, CTH v1, SX5 v1, SF4 v1 (19 TES, D143–D165) e SG1 v1 (89 linhas, D166–D174; tag `etapa-2-sg1-bom-v1`, a `etapa-2-sg1-v1` é a SG1 de 08/12). Próximo ID livre: D175.

| Etapa | Entrega | Status |
|---|---|---|
| 0 | Planejamento e decisões (ver `memory.md`) | Concluída |
| 1 | Modelo de dados: dimensões, fatos, PK e FK (`docs/modelo_dados.md`) | Concluída (v0.1 aprovada) |
| 2 | Excel v1: cadastros, plano de contas, premissas | Concluída (2026-12-11) |
| 3 | Gerador Python: dimensões e fatos | Pendente |
| 4 | Excel: orçamento, DRE, DFC, BP, dívida, CAPEX, IFRS 16 | Pendente |
| 5 | Databricks: bronze, silver e gold | Pendente |
| 6 | Power BI: modelo, DAX, drill-through | Pendente |
| 7 | GitHub e publicação | Pendente |

Critério de pronto de cada etapa: ver `agents.md`.

## Pendências
- Fórmulas: geradores da CTT, ZGE, SB1, SE4 e SA3 usam INDEX/MATCH (validação no LibreOffice), em conflito com D07 (PROCX). Decidir com o Dennis.
- CTT v1: Checagem 16 (CTT_RESP na ZGE) ainda ALERTA no arquivo; vínculo já confirmado pela Checagem 13 da ZGE v1. Corrigir numa CTT v1.1.
- SB1 v1: NCM sem IPI verificado (ALERTA); alíquotas de IBS/CBS sem fonte oficial vazias.
- GitHub: `.gitignore` (o upload pela web recusa arquivo oculto; enviar via git).
- GitHub: tag `etapa-1-v0.1` não aplicada.
- GitHub: pastas vazias (inputs, outputs, excel, data, databricks, powerbi) entram com o primeiro arquivo.

- Releases da Etapa 2: todas publicadas em 2026-12-11 (ver `HANDOFF.md`).
- SA1: códigos IBGE (38 municípios) e Bacen (países) NÃO conferidos contra as tabelas oficiais; confirmar na CC2 completa e na SYA.
- Fiscal simplificado por decisão do Dennis: portfólio sem detalhamento técnico fiscal excessivo (SE4 sem acréscimo financeiro, SA1 sem substituição tributária, sem natureza financeira até a SED).
- Dimensões da Etapa 2: nenhuma por fazer. CTH e SX5 SG no lugar de ZCN e ZSG; ZHC extinta (D142); SF4 e SG1 construídas em 2026-12-11.
- Roteiro CTB da consolidação: a confirmar (D38 e nota em `docs/modelo_dados.md`).

## Log
- 2026-12-05: planejamento fechado; estrutura local criada; esquema das tabelas apresentado para aprovação.
- 2026-12-05: `docs/modelo_dados.md` v0.1 gravado, com ZJD (justificativas de desvios) e limites de materialidade em ZPR. Pendentes: proxy de produto (CTD/CTH) e regra de ZJD_QUALIDADE. GitHub só após OK da pasta local.
- 2026-12-05: modelo de dados v0.1 sem pendências (D23–D27: segmento/região, ZHC, proxy CTD/CTH, ZJD_QUALIDADE, nomes de campos). Aguardando OK final da pasta local para criar o GitHub.
- 2026-12-05: repositório `dennisdmn/portfolio-dados-financas` criado e publicado em 3 commits pela interface web (git push deu 403 na sessão da instalação; nova conversa deve funcionar). Pendentes: `.gitignore`, tag `etapa-1-v0.1`, pastas vazias. Próximo: Etapa 2 (Excel v1) só com "pode iniciar".
- 2026-12-06: revisão do `agents.md` (rotina de início, gatilho "pode iniciar", precedência, critério de pronto por etapa, exceções de constantes, dialeto SQL, níveis de Python, briefing e checklist do revisor, controle entre camadas); `memory.md` com premissas P01–P04; status da Etapa 1 corrigido.
- 2026-12-06: "pode iniciar" da Etapa 2, começando pelas dimensões uma a uma. CT1 rascunho r1–r4 (243 contas, checagens OK; comentários nos cabeçalhos). D28 frete CIF/FOB, D29 prazo de venda (SE4), D30 comissão (SA3/SE3); modelo de dados v0.2.
- 2026-12-06: D31 (frete, comissão e taxas com produto e canal); CT1 r5.
- 2026-12-06: D32 — cut-off fora do escopo (ZCO removida do modelo). CT1 r6 (264 contas) com ajustes do Dennis na aba Decisoes.
- 2026-12-07: CT1 r10 (287 contas): grupos 4 Custos / 5 Despesas / 6 Financeiro e IR (D33); ACC, duplicatas descontadas, IR diferido no BP (D34); BP gerencial (CT1_ZBPGER) com Clientes líquido do desconto.
- 2026-12-07: CT1 v1 aprovado (287 contas, 167 analíticas, máscara 11223). Arquivo CT1_plano_contas_v1.xlsx na pasta excel/ e em Releases; gerador em excel/scripts/. Próxima dimensão: SM0.
- 2026-12-07: SM0 v1 aprovada (3 estabelecimentos; D35–D39). Arquivo SM0_empresas_filiais_v1.xlsx na pasta excel/ do Drive e em Releases; gerador em excel/scripts/. Entregas ao Dennis somente em Excel e Pacote Office.
- 2026-12-07: CT1 v1.1 (D40: CMV na revenda da subsidiária) e CTT v1 aprovados (48 centros, 28 analíticos; D41–D44). Arquivos CT1_plano_contas_v1.1.xlsx e CTT_centros_custo_v1.xlsx na pasta excel/ do Drive e em Releases; gerador gera_ctt.py em excel/scripts/.
- 2026-12-07: ZGE v1 aprovada (18 gestores, 4 níveis, alçada por nível; D46–D52). 14 checagens OK; Checagem 13 da ZGE confirma que todo CTT_RESP existe na ZGE (fecha a Checagem 16 da CTT). Arquivo ZGE_gestores_v1.xlsx na pasta excel/ do Drive e em Releases; gerador gera_zge.py em excel/scripts/.
- 2026-12-07: SB1 v1 aprovada (62 produtos: 14 PA, 4 PI, 15 MP, 16 EM, 13 ME com SKU-mãe; D54–D63) e CT1 v1.2 (D53: 110301006 e 110303001 renomeada). Reforma tributária na linha do Protheus (B1_ZPERF → Configurador de Tributos; D61). 19 checagens OK + alertas conhecidos (NCM sem IPI verificado; SG1 e fatos pendentes). Arquivos SB1_produtos_v1.xlsx e CT1_plano_contas_v1.2.xlsx na pasta excel/ do Drive e em Releases; gerador gera_sb1.py em excel/scripts/.
- 2026-12-07: releases etapa-2-ct1-v1.2 e etapa-2-sb1-v1 publicadas (7 releases da Etapa 2 conferidas). Documentação de handoff: `HANDOFF.md` criado; `agents.md`, `progress.md`, `memory.md`, `docs/modelo_dados.md` e READMEs atualizados para outro agente retomar sem contexto.
- 2026-12-09: SE4 v1 aprovada (12 condições por canal; D64–D72) e SA3 v1 aprovada (11 vendedores, comissão na baixa; D73–D81). Arquivos SE4_condicoes_pagamento_v1.xlsx e SA3_vendedores_v1.xlsx na pasta excel/ do Drive; geradores gera_se4.py e gera_sa3.py em excel/scripts/. Releases etapa-2-se4-v1 e etapa-2-sa3-v1 ainda não publicadas. Códigos de canal 1–4 propostos para a ZCN (D72). Próxima: SA1.
- 2026-12-09: SA1 v1 aprovada (93 linhas, 90 clientes; cadastro compartilhado entre filiais; D82–D92). Arquivo SA1_clientes_v1.xlsx na pasta excel/ do Drive; gerador gera_sa1.py em excel/scripts/. Premissas fixadas: P05 janela 2024–2026 real, 2027 orçamento, 2028–2029 forecast; P06 CBS 10,5%; P07 IBS 18,7%; P08 IS cerveja 4,2%; P09 IPI zero em 2027. Nota de consolidação (CTBA220, MV_CONSOLD) em `docs/modelo_dados.md` seção 8. Encerrado o dia; retoma em 2026-12-10.
- 2026-12-10: D93–D97 aprovadas (canal na CTH, segmento na SX5 tabela SG). Revisões SA1, SE4 e SA3 v1.1 no Drive; proposta em CANAL_SEGMENTO_CTH_SX5_r3.xlsx. Fontes oficiais lidas: TDN (SX5, compartilhamento da SX5, classe de valor) e Central de Atendimento (CTBA060). Não confirmado: máscara e compartilhamento da CTH, código da tabela SX5, uso em CT2_CLVL. Releases v1.1 não publicadas.
- 2026-12-10: CC2 v1 aprovada (43 linhas: 42 municípios + Exterior; chave UF + código de 5 dígitos; D107–D112). IBGE de 7 dígitos fica na silver (D108/D109). TDN lida pelo navegador do Dennis (boletim 118756). Arquivo CC2_municipios_v1.xlsx na pasta excel/ do Drive; gerador gera_cc2.py em excel/scripts/. Release etapa-2-cc2-v1 não publicada.
- 2026-12-10: SYA v1 aprovada (7 países usados em SA1/SA2; campos nativos YA_FILIAL, YA_CODGI, YA_SIGLA, YA_DESCR; D113–D115). Códigos Bacen e siglas ISO não verificados online. Arquivo SYA_paises_v1.xlsx na pasta excel/ do Drive; gerador gera_sya.py em excel/scripts/. Release etapa-2-sya-v1 não publicada.
- 2026-12-10: SED v1 aprovada (38 naturezas, 21 analíticas, máscara 9.99.99; D116–D124). Nenhum A2_NATUREZ da SA2 muda. ED_ZDFC: juros pagos = Financiamento; rendimento só vira Investimento se a aplicação não for equivalente de caixa (CPC 03 R2). TDN FINA010 lida; nomes ED_* além de ED_CODIGO NÃO CONFIRMADOS. Arquivo SED_naturezas_v1.xlsx em excel/ e na pasta excel do Drive; gerador gera_sed.py em excel/scripts/. Release etapa-2-sed-v1 não publicada.
- 2026-12-10: SA2 v1 aprovada (40 fornecedores: 4 representantes da SA3 + 36 por categoria MP/EMB/UTIL/SERV/IND; cadastro compartilhado; D98–D106; 12 checagens OK). A2_NATUREZ liga à SED v1 e nenhum código mudou (D124); texto da D104 ajustado. Campos A2_* além de 10 NÃO CONFIRMADOS na TOTVS (D105). Pendente: SE4 v1.2 com condições de compra 013–018 (D103). Arquivo SA2_fornecedores_v1.xlsx em excel/ e na pasta excel do Drive; gerador gera_sa2.py em excel/scripts/. Release etapa-2-sa2-v1 não publicada.
- 2026-12-10: CTH v1 e SX5 v1 aprovadas (4 canais e 8 segmentos; D127–D131; sem ZCN nem ZSG). Confirmado na TDN: chave e campos da CTH, CT2_CLVLDB/CT2_CLVLCR (não CT2_CLVL), campos da SX5. NÃO CONFIRMADO: máscara e compartilhamento da CTH, código SG. Checagens de FK de SA1, SE4 e SA3 sem divergência. Arquivos CTH_classes_valor_v1.xlsx e SX5_segmentos_v1.xlsx em excel/ e na pasta excel do Drive; gerador gera_cth_sx5.py em excel/scripts/. Release não publicada.
- 2026-12-10: SE4 v1.2 aprovada (17 condições: 12 de venda + 5 de compra; 015 descartado sem renumerar; D132–D137) e SA2 v1.1 aprovada (5 fornecedores 015 → 016; condição padrão da EMB 016). 10 checagens OK + ALERTA SE1 na SE4; 12 OK na SA2. SE4 v1.1 e SA2 v1 substituídas. Arquivos SE4_condicoes_pagamento_v1.2.xlsx e SA2_fornecedores_v1.1.xlsx em excel/ e na pasta excel do Drive; scripts de edição edita_se4_v12.py e edita_sa2_v11.py em excel/scripts/. Releases não publicadas.
- 2026-12-10: Cortes aprovados (D138–D141): ZRG, ZAJ, ZSV e ZPA extintas; ZJD mantida enxuta (fato da Etapa 3, não construída). CC2 v1.1 e SA1 v1.2 (só texto, ZRG virou domínio; 11 checagens CC2 com o ALERTA antigo de 6 municípios sem uso; SA1 14 OK). modelo_dados v0.6. Gerador excel/scripts/edita_zrg_d138.py. Dimensões ainda listadas por fazer em progress.md: ZHC, SF4 (decidir se fecham a Etapa 2).
- 2026-12-10: ZHC extinta (D142). SF4 (TES) sai da Etapa 2 e entra na Etapa 3 com a SD2: confirmar os campos no TDN antes de construir; escopo previsto = venda, devolução de venda, bonificação, compra de MP e embalagem, devolução de compra, transferência entre filiais. Modelo de dados v0.7. Etapa 2 sem dimensões pendentes.
- 2026-12-11: SF4 v1 aprovada (19 TES, 13 colunas; D143–D165; conta contábil e sinal fora da SF4, D165) e SG1 v1 aprovada (89 linhas em 2 níveis, campos G1_* confirmados no TDN, receita por 1.000 L, perdas em G1_PERDA; D166–D174). Etapa 2 encerrada. `modelo_dados.md` v0.8: ZOC removida (conta orçamentária = PCOA010). Commits `4ead075` e `3f03104`; releases SE4 v1.2, SA1 v1.2, SA2 v1.1, CC2 v1.1, SYA v1, SED v1, ZGE v2, CTH v1, SX5 v1, SF4 v1, SA3 v1.1 e SG1 (`etapa-2-sg1-bom-v1`) publicadas.
