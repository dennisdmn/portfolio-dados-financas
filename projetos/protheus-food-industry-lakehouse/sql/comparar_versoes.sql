-- Databricks SQL. Selecione o catálogo do laboratório antes da consulta.
-- Informe os quatro parâmetros a partir das combinações listadas abaixo.
SELECT source_commit, schema_version, MIN(extracted_utc) AS primeira_extracao,
       COUNT(*) AS campos
FROM metadata.dict_fields_history
GROUP BY source_commit, schema_version;

WITH anterior AS (
  SELECT * FROM metadata.dict_fields_history
  WHERE source_commit = :commit_anterior AND schema_version = :versao_anterior
), nova AS (
  SELECT * FROM metadata.dict_fields_history
  WHERE source_commit = :commit_novo AND schema_version = :versao_nova
)
SELECT COALESCE(a.tabela, n.tabela) AS tabela, COALESCE(a.campo, n.campo) AS campo,
       CASE WHEN a.campo IS NULL THEN 'adicionado'
            WHEN n.campo IS NULL THEN 'removido' ELSE 'alterado' END AS evento,
       a.pos AS pos_antes, n.pos AS pos_depois,
       a.tipo AS tipo_antes, n.tipo AS tipo_depois,
       a.tam AS tamanho_antes, n.tam AS tamanho_depois,
       a.dec AS escala_antes, n.dec AS escala_depois
FROM anterior a FULL OUTER JOIN nova n
  ON a.tabela = n.tabela AND a.campo = n.campo
WHERE a.campo IS NULL OR n.campo IS NULL OR a.pos <> n.pos OR a.tipo <> n.tipo
   OR a.tam <> n.tam OR a.dec <> n.dec
ORDER BY 1, 2;
