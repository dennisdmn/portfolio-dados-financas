# PROJECT_STATE
## Fontes
- Dicionário: Johnnni/protheus-dicionario @ bdefa03 (2026-03-12). 10.630 tabelas. Sem LICENSE. Release 12.1.2610 não confirmada.
- Pasta local: C:\Projetos\protheus-food-industry-lakehouse (dicionário em _fontes\protheus-dicionario, fora do Git).
- Repositório: monorepo dennisdmn/portfolio-dados-financas, pasta projetos/protheus-food-industry-lakehouse/ (repositório PÚBLICO, licença MIT).

## Etapa 1 — Ambiente Databricks + dicionário (notebook 00_setup_ambiente)  [CONCLUÍDA]
- Catálogo protheus_lab, schemas metadata/bronze/silver/gold, volume metadata.landing; 5 JSONs (SB1, SA1, SA2, NNR, SG1) extraídos. Validado pelo usuário.

## Etapa 2 — metadata.dict_fields  [CONCLUÍDA]
- 830 campos (NNR 14, SA1 259, SA2 241, SB1 290, SG1 26); sem duplicidade; posições 1..N. Validado.

## Etapa 3 — Tipos Spark e DDL Bronze  [EM ANDAMENTO]
- Próximo: mapeamento C/D/M->STRING, N->DECIMAL(p,s), L->BOOLEAN; DDL com colunas de sistema.

## Plano das próximas etapas
2 metadata.dict_fields (PySpark) -> 3 DDL Bronze -> 4 cadastros (NNR, SB1, SA1, SA2) -> 5 SG1 (BOM) -> 6 testes SQL.

## Limitações conhecidas
- JSON não traz D_E_L_E_T_/R_E_C_N_O_/R_E_C_D_E_L_ (colunas de sistema a adicionar).
- `relacionamentos` do JSON = domínios SX9, não FKs.
- Tabelas-pai ainda inexistentes: SBM, SM0, SE4, SAH, CT1.
