# Validação e operação

## Evidência local da revisão

Oito testes passaram com Python e os cinco arquivos do commit fixado. Os hashes Git foram conferidos antes da leitura. O conjunto tem 650 campos C, 36 D, 10 M, 2 L e 132 N. Foram gerados cinco comandos DDL em memória. As cinco células de código do exemplo integrado passaram pela compilação Python. Não há evidência de execução Spark desta versão.

Os [testes](../tests/test_dictionary.py) cobrem mapeamento, limites decimais, lotes incorretos, ordem e campos de sistema, diferenças de schema, hash incorreto, falha de rede e integração com a fonte.

Para repetir a integração no PowerShell, coloque NNR.json, SA1.json, SA2.json, SB1.json e SG1.json diretamente em `_fontes/`, sem reformatar ou mudar as quebras de linha.

```powershell
$env:DICT_DIR = "_fontes"
python -m unittest discover -s tests -v
```

Sem DICT_DIR, sete testes rodam e o de integração é ignorado.

## Aceite no Databricks

- [ ] Dennis confere permissões, catálogo explícito e acesso à fonte. A lista é para o tutor acompanhar a execução manual, um passo de cada vez. Execute no notebook da Git folder.
- [ ] Na prévia, confirmar cinco arquivos do mesmo commit. As contagens em ordem NNR, SA1, SA2, SB1 e SG1 devem ser 14, 259, 241, 290 e 26, com nomes únicos e posições de 1 a N.
- [ ] Conferir na SG1 os tipos G1_QUANT DECIMAL(12,6), G1_PERDA DECIMAL(5,2) e G1_POTENCI DECIMAL(6,2). Checar as três colunas de sistema no fim de cada DDL.
- [ ] Aplicar. Verificar formato Delta, ordem e tipos nas cinco tabelas. As contagens de colunas devem ser 17, 262, 244, 293 e 29.
- [x] Repetir com a mesma versão (execução completa em 14/12/2026). Conferir 830 linhas em `metadata.dict_fields` e as 5 tabelas Bronze com a mesma estrutura. Nenhuma linha de negócio deve ser criada ou apagada na Bronze. O histórico por commit e versão (`metadata.dict_fields_history`) foi adiado: a fonte está fixada por commit e hash, e o histórico só será criado quando houver uma troca de commit.
- [ ] Registrar em tutoria/PROJECT_STATE.md data, commit do projeto, catálogo, versão, resultado das duas execuções e eventuais erros. Anexar apenas evidências sem informações sensíveis.

No catálogo escolhido, conferir a publicação com as consultas abaixo.

```sql
SELECT tabela, COUNT(*) AS campos, COUNT(DISTINCT campo) AS unicos,
       MIN(pos) AS primeira, MAX(pos) AS ultima, COUNT(DISTINCT pos) AS posicoes
FROM metadata.dict_fields GROUP BY tabela ORDER BY tabela;

-- Adiada: depende de metadata.dict_fields_history, que ainda não existe.
-- SELECT source_commit, schema_version, COUNT(*) AS total,
--        COUNT(DISTINCT tabela, pos) AS chaves
-- FROM metadata.dict_fields_history GROUP BY source_commit, schema_version;
```

## Alterações e falhas

- Se a rede, o hash ou a gravação falhar, interrompa e corrija a causa. Reinicie pelo início. Não recicle arquivos de outra execução.
- A comparação com a Bronze verifica nomes, ordem e tipos. Uma divergência bloqueia a criação. Analise o impacto e prepare uma migração separada. O notebook não altera automaticamente o schema existente.
- Para mudar a fonte, revise commit, hashes e contagens no manifesto, incremente a versão do contrato e rode os testes em ambiente isolado. Compare o DDL em prévia com o schema atual. Para duas versões já registradas, use [comparar_versoes.sql](../sql/comparar_versoes.sql) com pares existentes de commit e versão. A consulta também identifica alterações de comprimento que não mudam o tipo STRING.
- Cada tabela é gravada separadamente. Uma falha pode deixar publicação parcial. Confira quais tabelas foram criadas, evite execuções simultâneas e repita após corrigir a causa. A tabela atual é substituída após conferir o histórico. Se precisar da versão anterior, preserve-a antes da primeira aplicação.
- O volume acumula pastas por execução. Defina retenção antes de agendar cargas recorrentes.
