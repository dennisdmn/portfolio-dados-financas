# CLAUDE.md
Simulador educacional inspirado no Protheus (dados 100% sintéticos). Alimenta Brasil S.A., indústria alimentícia.
- Método: o usuário constrói tudo no Databricks; Claude guia uma etapa por vez (objetivo, local, notebook, código, resultado esperado, validação). Não entregar modelagem/dados prontos para upload.
- Código recupera/calcula/valida; IA orienta. Sem chamadas LLM em pipelines.
- Campos Protheus só do dicionário (ver knowledge/sources.json). Extensões do simulador devem ser marcadas.
- Custo: SOMENTE médio ponderado móvel. Sem FEFO/PEPS/UEPS. Decimal em Python, DECIMAL no Spark.
- Atualizar PROJECT_STATE.md ao final de cada etapa.
- Não versionar credenciais nem o dicionário bruto (_fontes/). Não publicar sem autorização.
