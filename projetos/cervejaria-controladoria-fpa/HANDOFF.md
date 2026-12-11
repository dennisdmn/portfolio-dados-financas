# HANDOFF — como retomar o projeto sem contexto anterior

Atualizado em 2026-12-09. Escrito para qualquer agente (LLM) ou pessoa que assuma o projeto
sem acesso às conversas anteriores. Leia este arquivo inteiro antes de agir.

## 1. Ordem de leitura
1. `HANDOFF.md` (este arquivo): estado atual, como trabalhar, armadilhas.
2. `agents.md`: papel, portões de aprovação, regras de construção (Excel, SQL, Python, GitHub).
3. `memory.md`: decisões D01–D131, premissas P01–P09, glossário. Consulte pelo ID.
4. `progress.md`: etapa atual, pendências e log por data.
5. `docs/modelo_dados.md`: dimensões, fatos, PK/FK e relações para a silver e o Power BI.

Precedência: instrução do Dennis na conversa > `agents.md` > `memory.md` > `progress.md` > este arquivo.

## 2. Quem é quem
- Dennis (GitHub `dennisdmn`): dono do projeto. Revisa e aprova. Fala português do Brasil.
- Agente: constrói, valida e registra (D20). Não aprova nada sozinho.
- Toda decisão nova vira Dxx em `memory.md` (próximo ID livre: **D175**).

## 3. Estado atual (2026-12-11)
Etapa 2 (Excel v1, cadastros) ENCERRADA. Dimensões aprovadas, todas com release publicada:

| Dimensão | Versão | Arquivo | Release (tag) | Decisões | Resumo |
|---|---|---|---|---|---|
| CT1 plano de contas | v1.2 | `CT1_plano_contas_v1.2.xlsx` | `etapa-2-ct1-v1.2` | D33, D34, D40, D53 | 288 contas (287 da v1 + 110301006); máscara 11223; grupos 1 Ativo, 2 Passivo/PL, 3 Receitas, 4 Custos, 5 Despesas, 6 Financeiro e IR; CMV da revenda em 4105 |
| SM0 empresas e filiais | v1 | `SM0_empresas_filiais_v1.xlsx` | `etapa-2-sm0-v1` | D35–D39 | 0101 Matriz Campinas/SP, 0102 Filial Ribeirão Preto/SP, 0201 Subsidiária comercial São Paulo/SP; empresa 01 Lucro Real, 02 Presumido; chave EMPFIL |
| CTT centros de custo | v1 | `CTT_centros_custo_v1.xlsx` | `etapa-2-ctt-v1` | D41–D45 | 48 centros (28 analíticos), máscara 1-2-3; lotação em CTT_ZEMPFI; centros de lucro 301101/301201/301301 |
| ZGE gestores | v2 (cadastro mínimo, sem alçada) | `ZGE_gestores_v2.xlsx` | `etapa-2-zge-v2`; v1 = `etapa-2-zge-v1` (histórico) | D46–D52, D125, D126 | 18 gestores: código, nome, cargo, lotação, e-mail, usuário; sem níveis, limites nem ZGE_SUPER; CTT_RESP é campo customizado (D126) |
| SB1 produtos | v1 | `SB1_produtos_v1.xlsx` | `etapa-2-sb1-v1` | D54–D63 | 62 itens: 14 PA, 4 PI, 15 MP, 16 EM, 13 ME; B1_ZPERF liga ao Configurador de Tributos; cronograma LC 214/2025 em Premissas |
| SE4 condições de pagamento | v1.2 | `SE4_condicoes_pagamento_v1.2.xlsx` | `etapa-2-se4-v1.2` | D64–D72, D93–D97, D132–D137 | 12 condições de venda (001–012, canal CTH) + 5 de compra (013, 014, 016, 017, 018; E4_ZCANAL vazio; 015 descartado sem renumerar); finalidade derivada do canal (na silver, do uso real); aba FK_ref confere A1_COND e A2_COND |
| SA3 vendedores | v1.1 | `SA3_vendedores_v1.1.xlsx` | `etapa-2-sa3-v1.1` | D73–D81 | 11 vendedores (7 internos, 4 externos com fornecedor reservado na SA2); comissão paga na baixa (D30); teto por canal em Premissas; A3_ZGESTOR → ZGE |
| SA1 clientes | v1.2 | `SA1_clientes_v1.2.xlsx` | `etapa-2-sa1-v1.2` | D82–D92 | 93 linhas (90 clientes, 3 lojas 02); cadastro compartilhado entre filiais; condição (SE4) e vendedor (SA3) do mesmo canal; segmento (ZSG) e região (ZRG) propostos; IBGE e Bacen NÃO verificados |
| CTH classes de valor (canal) | v1 | `CTH_classes_valor_v1.xlsx` | `etapa-2-cth-v1` | D127–D129 | 4 canais 1–4, compartilhada; lançamento liga por CT2_CLVLDB/CLVLCR; máscara e compartilhamento NÃO CONFIRMADOS na TOTVS |
| SX5 segmentos (tabela SG) | v1 | `SX5_segmentos_v1.xlsx` | `etapa-2-sx5-v1` | D130–D131 | 8 segmentos de 3 posições (1ª = canal); código SG provisório NÃO CONFIRMADO |
| SA2 fornecedores | v1.1 | `SA2_fornecedores_v1.1.xlsx` | `etapa-2-sa2-v1.1` | D98–D106, D137 | 40 fornecedores (4 representantes da SA3 + 36 por categoria); compartilhada; A2_CONTA nacional/estrangeiro (CT1); A2_NATUREZ → SED; A2_COND → SE4 compras (016 tem 32 fornecedores); só 10 campos A2_* confirmados na TOTVS |
| CC2 municípios | v1.1 | `CC2_municipios_v1.1.xlsx` | `etapa-2-cc2-v1.1` | D107–D112 | 42 municípios + Exterior; chave UF + código de 5 dígitos; IBGE de 7 dígitos fica na silver |
| SYA países | v1 | `SYA_paises_v1.xlsx` | `etapa-2-sya-v1` | — | só os países presentes na SA1/SA2 |
| SED naturezas | v1 | `SED_naturezas_v1.xlsx` | `etapa-2-sed-v1` | D116–D124 | 38 naturezas, 21 analíticas, máscara 9.99.99 |
| SF4 TES | v1 | `SF4_tes_v1.xlsx` | `etapa-2-sf4-v1` | D143–D165 | 19 TES, 13 colunas; conta contábil e sinal fora da SF4 (D165); campos CBS/IBS/IS NÃO CONFIRMADOS no TDN |
| SG1 estrutura de produto | v1 | `SG1_estrutura_v1.xlsx` | `etapa-2-sg1-bom-v1` | D166–D174 | 89 linhas, 2 níveis (PA → PI + embalagens; PI → MP); receita por 1.000 L; perdas em G1_PERDA; campos G1_* confirmados no TDN; a `etapa-2-sg1-v1` é a SG1 de 08/12 |

Versões anteriores ainda em Releases: `etapa-2-ct1-v1`, `etapa-2-ct1-v1.1`.

### Próximos passos
Etapa 3 (gerador Python: fatos, semente 42). Ficam para a Etapa 3: NNR (armazéns, D63), a ZJD enxuta e o Configurador de Tributos (FISA170; perfis P001–P004 da SB1; tabelas já verificadas no TDN em 2026-12-10). Nada começa sem o "pode iniciar" do Dennis.

### Pendências abertas
- **Conflito de fórmula (decidir com o Dennis):** `agents.md` e D07 pedem PROCX e proíbem ÍNDICE/CORRESP,
  mas os geradores da CTT, ZGE e SB1 usam INDEX/MATCH, porque o LibreOffice do ambiente de validação
  não calcula XLOOKUP. CT1 e SM0 usam XLOOKUP. Proposta: migrar para PROCX numa próxima versão e validar
  só no Excel 365, ou registrar exceção em nova decisão.
- SE4 e SA3 usam INDEX/MATCH (mesmo conflito com D07). Todas as releases da Etapa 2 foram publicadas em 2026-12-11.
- SA1: códigos IBGE e Bacen não verificados contra as tabelas oficiais. Fiscal simplificado por decisão do Dennis (portfólio). Premissas tributárias P06–P09 (CBS 10,5%, IBS 18,7%, IS cerveja 4,2%, IPI zero em 2027). Consolidação: nota em `docs/modelo_dados.md` seção 8 (roteiro CTB a confirmar).
- CTT v1: a Checagem 16 (CTT_RESP existe na ZGE) ficou ALERTA no arquivo, porque a ZGE não existia.
  A Checagem 13 da ZGE v1 confirma o vínculo. Atualizar numa CTT v1.1.
- SB1 v1: ALERTA conhecido de NCM sem IPI verificado; alíquotas de IBS/CBS sem fonte oficial ficam vazias.
- GitHub: `.gitignore` e tag `etapa-1-v0.1` ainda não aplicados; pastas vazias do README entram com o 1º arquivo.

## 4. Onde ficam as coisas
| O quê | Onde |
|---|---|
| Arquivos Excel de trabalho | Google Drive do Dennis: `G:\Meu Drive\02_Financas_Corporativas_FPnA\Portfolio_Cervejaria\excel\` (ele abre direto dali) |
| Clone Git | `C:\dev\portfolio-dados-financas\` no PC do Dennis (fora do Drive; nunca rodar git no Drive) |
| Geradores Python | `excel/scripts/` deste repositório (versão canônica) |
| Arquivos .xlsx versionados | GitHub Releases (não no histórico do git, D18) |

## 5. Como cada dimensão é construída (padrão vigente)
1. Proponha o esquema (campos Protheus reais, PK/FK, domínios) e as decisões em aberto. Espere o OK.
2. Escreva o gerador `excel/scripts/gera_<tab>.py` (openpyxl; padrão do gerador anterior; semente 42 se houver sorteio).
3. Gere a revisão `<TAB>_<nome>_r1.xlsx`. Cada correção vira `_r2`, `_r3`... Nunca sobrescreva arquivo aberto
   no Excel do Dennis (se houver `~$` na pasta, salve nova revisão).
4. Abas padrão: `<TAB>` (dados), `LEIAME`, `Premissas`, `Dominios`, `Dicionario`, `Checagens` (OK/ERRO/ALERTA),
   `Decisoes` (decisão, alternativa descartada, justificativa, status "Proposta"/"Aprovada"). Abas `_ref`
   (ex.: `CTT_ref`, `CT1_ref`) só copiam chaves de outra dimensão para checar FK (D45).
5. Todo cabeçalho de tabela, em todas as abas, leva comentário (nota) descrevendo o campo.
6. Quando o Dennis aprovar: gere `_v1`, registre as decisões em `memory.md` (Dxx), atualize `progress.md`
   e `docs/modelo_dados.md`, faça um commit na main (`etapa 2 v1: ...`) com o gerador.
7. Release: passe ao Dennis um bloco PowerShell completo para ele rodar no PC (ver seção 7).
8. Só então proponha a próxima dimensão.

### Rodar os geradores (testado em 2026-12-07, Python 3 + openpyxl 3.1.5)
```bash
cd excel/scripts
python3 gera_ct1.py CT1_plano_contas_v1.2.xlsx
python3 gera_sm0.py SM0_empresas_filiais_v1.xlsx
python3 gera_ctt.py CTT_centros_custo_v1.xlsx
python3 gera_zge.py CTT_centros_custo_v1.xlsx ZGE_gestores_v2.xlsx v2   # lê a CTT (v1: gera_zge_v1.py)
python3 gera_sb1.py CT1_plano_contas_v1.2.xlsx SB1_produtos_v1.xlsx v1  # lê a CT1
python3 gera_se4.py SE4_condicoes_pagamento_v1.xlsx v1
python3 gera_sa3.py ZGE_gestores_v1.xlsx SA3_vendedores_v1.xlsx v1       # lê a ZGE
python3 gera_sa1.py SE4_condicoes_pagamento_v1.xlsx SA3_vendedores_v1.xlsx SA1_clientes_v1.xlsx v1   # lê SE4 e SA3
```
Os cinco primeiros rodaram (SE4, SA3 e SA1 foram validados no LibreOffice) sem erro neste ambiente. Os arquivos gerados não têm valores calculados em cache:
abra no Excel 365 (ou recalcule) para ver as Checagens.

## 6. Preferências do Dennis (essenciais)
- Entregas ao Dennis **somente em Excel e Pacote Office** (.xlsx, .docx, .pptx). Não anexe scripts nem
  outros formatos; os geradores ficam no repositório.
- Uma dimensão por vez: entregar, ele visualiza e aprova, só então a próxima.
- Comentário em todo cabeçalho de tabela do Excel.
- Fórmulas compatíveis com Excel 365; nenhuma constante de negócio dentro de fórmula (tudo em Premissas).
- Respostas em português, frases curtas e técnicas; separar testado, premissa e não verificado.
- Ele quer o motivo de cada escolha (alternativa descartada) e prefere padrões reais do Protheus.
- Tarefas simples sem burocracia; complexidade só onde agrega.

## 7. Armadilhas conhecidas
- **Releases**: o ambiente em nuvem recebe 403 ao criar release, e o modo automático do PC bloqueia
  `gh release create`. O Dennis roda o comando. Formato:
  ```powershell
  cd C:\dev\portfolio-dados-financas
  git pull
  gh release create etapa-2-<tab>-v1 "G:\Meu Drive\02_Financas_Corporativas_FPnA\Portfolio_Cervejaria\excel\<ARQUIVO>.xlsx" --target <SHA de 40 caracteres> --title "Etapa 2 — <TAB> v1" --notes "<resumo>"
  ```
  SHA curto dá erro 422; sem `--notes` o gh fica interativo; fora do clone dá "not a git repository".
- **CONT.SES (COUNTIFS)** com critério `"<>"&código` numérico em texto: o Excel compara como número
  (o LibreOffice não). Use contagens com `"="`.
- **LibreOffice 24.2** não calcula XLOOKUP (#NAME?). Validação no LibreOffice só funciona com INDEX/MATCH;
  ver o conflito com D07 na seção 3.
- **IDs de decisão**: dê `git pull` antes de numerar Dxx novas; várias frentes podem gravar no mesmo dia.
- **Repositório público**: não publique segredos, e-mails pessoais, IDs de pasta do Drive ou de workspace.
  E-mails fictícios usam o domínio `lupularia.example` (D52).

## 8. Etapas seguintes (visão geral)
Etapa 3 gerador Python (fatos, mesma semente) → Etapa 4 Excel de planejamento (orçamento, DRE, DFC, BP,
dívida, CAPEX, IFRS 16) → Etapa 5 Databricks (bronze/silver/gold; relações da seção 7 do modelo) →
Etapa 6 Power BI → Etapa 7 publicação. Critério de pronto de cada etapa em `agents.md`.
Estrutura multiagente aprovada: na Etapa 2, um construtor e um revisor independente; da Etapa 3 em diante,
frentes em paralelo (Python, Power BI). Cada etapa só começa com "pode iniciar" do Dennis.
