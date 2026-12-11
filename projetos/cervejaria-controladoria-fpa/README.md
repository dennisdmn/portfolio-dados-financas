# Cervejaria Artesanal — Controladoria e FP&A

Projeto de portfólio com dados 100% sintéticos. Simula uma cervejaria artesanal
(Matriz, Filial e subsidiária comercial) para demonstrar Controladoria e FP&A com dados:
contabilidade, custos, fiscal, orçamento, forecast, caixa, dívida e consolidação.

> Status: Etapa 2 (Excel v1, cadastros) encerrada em 2026-12-11, com 16 dimensões aprovadas e publicadas em Releases (CT1, SM0, CTT, ZGE, SB1, SE4, SA3, SA1, SA2, CC2, SYA, SED, CTH, SX5, SF4 e SG1). Próxima: Etapa 3. Ver `progress.md` e `HANDOFF.md`.

## O que o projeto cobre
- Tabelas dimensão e fato no estilo Protheus.
- Plano de contas hierárquico e multifuncional.
- DRE Gerencial (custeio variável) e DRE Societária (custo médio, padrão CPC 51), com ponte entre elas.
- BP por rollforward (sem plug) e DFC direto e indireto, com caixa mínimo.
- Custo médio, Kardex, CPV e margem; livros fiscais de entrada e saída.
- Reforma tributária (CBS, IBS e Imposto Seletivo) por ano.
- IFRS 16; CAPEX com TIR, VPL e payback.
- Dívida: contrato SAC (CAPEX) e contrato PRICE (capital de giro).
- Orçamento, realizado e forecast, com drivers dinâmicos de preço e volume.
- Ajustes de gestores (savings e imprevistos) com versões do orçamento.
- Eliminações de consolidação, rentabilidade por SKU, canal e lote.

## Arquitetura
Excel (modelo e decisão, grão agregado) → gerador Python (grão completo) →
Databricks (Delta: bronze, silver, gold) → Power BI (Import, com drill-through até o documento).

## Estrutura da pasta
| Pasta | Conteúdo |
|---|---|
| `inputs/` | Fontes brutas (séries macro, planilhas de gestores, extratos) |
| `outputs/` | Entregas geradas |
| `docs/` | Modelo de dados, decisões, layouts |
| `excel/` | Modelo em Excel (versões v1, v2...) |
| `data/` | Gerador em Python e tabelas dimensão/fato |
| `databricks/` | Notebooks |
| `powerbi/` | Relatório, PDF e vídeo |

## Dados
Sintéticos e reproduzíveis (semente fixa). Séries macro (IPCA, IGP-M, SELIC, PTAX) vêm de fontes públicas.
Nenhum dado de empresa real.

## Licença
MIT.
