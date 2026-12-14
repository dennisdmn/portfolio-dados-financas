# Estado do projeto | Alimenta Brasil S.A.

**Retomada — Etapa 3, validação no Databricks.** O DDL foi implementado e testado em Python. Não há confirmação de execução desta revisão no workspace.

## Fluxo de trabalho desde 14/12/2026

O GitHub é a fonte única. Dennis trabalha somente no notebook da Git folder do Databricks e envia cada etapa com Commit & Push. A cópia antiga do Workspace está descartada. O tutor lê o repositório após o push e não usa os resultados das células, que o Databricks não grava no commit. Dennis continua enviando saídas e dúvidas pelo chat. Documentação e estado podem ser publicados em main sem consulta prévia. Notebooks e código continuam sob autorização de Dennis.

## Portfólio consolidado em 13/12/2026

A Alimenta Brasil é o único projeto ativo. O [mapa de integração](../docs/INTEGRACAO.md) registra o que foi aproveitado no planejamento. Nenhum cadastro adicional foi carregado. O [caso de margem](../docs/CASO.md) é uma referência manual para uma aula futura. As decisões de FP&A não antecipam o encerramento da etapa 3.

## Próxima sessão com Dennis

**Primeira ação do tutor** — peça a Dennis que abra o próprio [notebook 00](../notebooks/00_setup_ambiente.ipynb) e mostre a última célula executada e a saída. Aguarde. Siga o [guia de aprendizagem](APRENDIZADO.md) durante todo o projeto.

O último commit didático contém o CASE para SG1 e a consulta de tipos. Ainda falta confirmar o ponto exato no Databricks. O material de referência está separado do notebook original. Dennis implementará manualmente as verificações, o DDL e o histórico, com orientação de uma ação por interação. Não importar ou executar a referência por ele.

Depois das duas execuções manuais guiadas, registrar as evidências da [validação](../docs/VALIDACAO.md). Só então encerrar a etapa 3 e iniciar NNR na etapa 4. Definir com Dennis a granularidade por filial, o código de local e as regras de unicidade antes de gerar dados.

## Evidências disponíveis

| Etapa | Estado |
|---|---|
| 1. Ambiente | Execução anterior validada pelo usuário em protheus_lab, schemas metadata, bronze, silver e gold, volume metadata.landing |
| 2. Dicionário | Execução anterior validada com 830 campos únicos por tabela e posições contínuas. Contagens reconfirmadas localmente |
| 3. DDL | Oito testes Python passaram com os arquivos fixados. Células Python compiladas. Spark, Delta e permissões pendentes |
| 4 a 20 | [Planejamento e critérios de aceite](../docs/ROADMAP.md) |

## Decisões e limites

- Fonte Johnnni/protheus-dicionario, commit bdefa03. O [manifesto](../knowledge/sources.json) é a referência de versão. A release 12.1.2610 e a licença da fonte não foram confirmadas.
- A referência técnica usa download direto de cada arquivo, validação de blob, pasta exclusiva, prévia e histórico por versão. O histórico começa na primeira aplicação desta revisão. Não reconstrói cargas anteriores.
- Os três campos de sistema são acréscimos do simulador. As relações do JSON são domínios SX9. SBM, SM0, SE4, SAH e CT1 ainda não estão implementadas neste projeto.
- A pasta _fontes/ é local e ignorada pelo Git. Não publicar o dicionário bruto.
