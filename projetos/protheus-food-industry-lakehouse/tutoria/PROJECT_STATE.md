# Estado do projeto | Alimenta Brasil S.A.

**Retomada em 14/12/2026 — aulas 1 a 10 concluídas (cargas do NNR e da SB1 feitas).** O `00_setup_ambiente` (19 células; a 19 confere os DECIMAL da SG1) foi executado por Dennis de ponta a ponta no Databricks, sem erro: dicionário fixado por commit e hash, `metadata.dict_fields` com 830 campos e as 5 tabelas `bronze.*` criadas e conferidas (17, 262, 244, 293 e 29 colunas), todas vazias. Veja "Como retomar" abaixo.

## Fluxo de trabalho desde 14/12/2026

O GitHub é a fonte única. Dennis trabalha somente no notebook da Git folder do Databricks e envia cada etapa com Commit & Push. A cópia antiga do Workspace está descartada. O tutor lê o repositório após o push e não usa os resultados das células, que o Databricks não grava no commit. Dennis continua enviando saídas e dúvidas pelo chat. Documentação e estado podem ser publicados em main sem consulta prévia. Notebooks e código continuam sob autorização de Dennis.

## Portfólio consolidado em 13/12/2026

A Alimenta Brasil é o único projeto ativo. O [mapa de integração](../docs/INTEGRACAO.md) registra o que foi aproveitado no planejamento. Nenhum cadastro adicional foi carregado. O [caso de margem](../docs/CASO.md) é uma referência manual para uma aula futura. As decisões de FP&A não antecipam o encerramento da etapa 3.

## Próxima sessão com Dennis

**Primeira ação do tutor** — peça a Dennis que abra o próprio [notebook 00](../notebooks/00_setup_ambiente.ipynb) e mostre a última célula executada e a saída. Aguarde. Siga o [guia de aprendizagem](APRENDIZADO.md) durante todo o projeto.

**Confirmado por Dennis em 14/12/2026 (aulas 1 e 2, parte 1):** a célula 7 (CASE do SG1) retornou 26 campos sem `tipo_spark` vazio, com G1_QUANT DECIMAL(12,6), G1_PERDA DECIMAL(5,2), G1_INI STRING e G1_POTENCI DECIMAL(6,2). A célula 8 retornou C 650, D 36, L 2, M 10 e N 132 (total 830). Em 14/12/2026, Dennis criou o alerta (célula 12, `assert` sem tipo fora de C, D, M, N, L) e provou o disparo com um campo `X` numa view temporária: `AssertionError: ALERTA: 1 campo(s) com tipo sem regra no CASE`. Cabeçalhos das células padronizados (commit f002d97). **Aula 2 concluída.** Também em 14/12/2026, Dennis concluiu a aula 3 no Databricks: célula 13 (URLs do commit bdefa03), célula 14 (conferência do git blob dos 5 arquivos com `assert`, todos True) e célula 15 (gravação dos 5 JSONs verificados em `dict_pinned/bdefa03` no volume, tamanhos 23365, 105069, 79595, 112623 e 3979). **Aula 4 concluída (14/12/2026):** a leitura (célula 8) passou a usar `dict_pinned/bdefa03` com TABELAS definida na célula; a célula 9 valida as contagens por tabela (`ESPERADO_CAMPOS`) antes de gravar `metadata.dict_fields` (Linhas gravadas: 830); a falha deliberada numa cópia sem o campo 26 do SG1 parou com `AssertionError ... 'SG1': 25`. Cabeçalhos das 8 células de código padronizados e numerados pela posição (aviso: renumerar ao inserir células). A coluna `modo` do dicionário: SB1, SA1, SA2 = C (compartilhada); NNR, SG1 = E (exclusiva por filial). **Aula 5 concluída (14/12/2026, commit 83ab9c7):** Dennis montou as colunas da SG1 (29 = 26 do dicionário + D_E_L_E_T_, R_E_C_N_O_, R_E_C_D_E_L_; DECIMAL G1_QUANT (12,6), G1_PERDA (5,2), G1_POTENCI (6,2)), criou `bronze.sg1` e comparou a estrutura criada com a definida. Depois juntou o processo numa célula única (célula 20) que valida as 5 definições antes de criar e confere a estrutura de cada tabela: `bronze.nnr` 17, `sa1` 262, `sa2` 244, `sb1` 293 e `sg1` 29 colunas, todas com OK. A revisão visual dos DECIMAL (célula 21) somou 132 colunas, igual aos 132 campos tipo N. As tabelas Bronze estão vazias; nenhuma carga foi feita. **Aula 6 concluída (14/12/2026, commit a07723b):** Dennis enviou o .ipynb com as saídas de uma execução completa (Executar tudo) do notebook de 18 células. Lido no arquivo: célula 3 OK; célula 5 com 5 linhas True (23365, 105069, 79595, 112623, 3979) e OK; célula 8 com schema; célula 9 "Linhas gravadas: 830"; célula 15 OK; célula 17 com 5 linhas OK (17, 262, 244, 293 e 29 colunas); célula 18 com 0, 32, 14, 83 e 3 colunas DECIMAL (total 132). As saídas de display (células 2, 6, 8, 10, 13 e 14) não vêm no arquivo exportado e não foram conferidas por esta fonte. Não foi verificado no arquivo se o compute foi reiniciado antes. As tabelas Bronze seguem vazias. **Aula 7 concluída (14/12/2026, commits 16914fa e 3faf64d):** Dennis aposentou o download do main.zip: a célula 3 só define `VOL` e confere o volume (saída `/Volumes/protheus_lab/metadata/landing` e `OK: volume acessível`), e o Markdown da Etapa 1 passou a descrever a origem fixada. Depois disso rodou o notebook completo (Executar tudo) até a célula 18, sem o main.zip. A pasta `dict_raw/` do volume permanece com os arquivos antigos; nenhuma célula a usa e nada foi apagado. Notebook com 18 células. Decisão registrada: o histórico `metadata.dict_fields_history` previsto em docs/VALIDACAO.md foi adiado até haver troca de commit da fonte; o VALIDACAO.md foi ajustado. **Próximo passo:** reconstruir o PDF didático com o notebook final; depois, transformar os três DECIMAL da SG1 num assert (opcional) e seguir o roadmap com a carga do NNR, definindo antes granularidade por filial, código de local e regras de unicidade.

Já feito: execução completa do notebook sem erro. Falta a carga de dados, a partir do NNR, definindo antes com Dennis a granularidade por filial, o código de local e as regras de unicidade. Não gerar dados antes dessas definições.

## Como retomar

**Regras em vigor (de `CLAUDE.md` do projeto):** Dennis digita e executa tudo no notebook da Git folder do Databricks. O tutor orienta **uma ação por vez**, aguarda a saída, não executa nem importa nada no lugar dele e não marca como feito o que Dennis não confirmou. Notebooks e código só entram no `main` por Commit & Push de Dennis. O tutor pode publicar direto no `main` apenas documentação e estado. READMEs não são alterados. Respostas em português do Brasil, curtas e técnicas.

**Ciclo de trabalho:** Dennis edita e roda no Databricks, faz Commit & Push (se o painel mostrar Pull com número, faz o Pull antes), avisa, e o tutor faz `git pull` do clone e lê o `.ipynb` como JSON. As saídas das células não vão no commit, e Dennis as cola no chat. Dennis chama o envio de "Commit e PR", mas é push direto no `main`, sem pull request.

**Convenções do notebook:** todo código começa com o bloco de cabeçalho (`# ====`, `# Célula N — título`, `Objetivo`, opcionais `Faz`/`Regra`, `Depende`, `Esperado`, opcional `Repetir`). N é a posição que o Databricks mostra. Ao inserir, mover ou apagar células, revisar títulos e `Depende`: os números já envelheceram três vezes. O nome da célula no Databricks é curto, em maiúsculas, com hífen (ex.: `CRIAR BRONZE - 5 TABELAS`). SQL com vírgula à esquerda, `t1.` como alias e FROM/WHERE em linhas próprias.

**Estado do notebook `00_setup_ambiente` (commit d9268cb, 19 células):** células 2 (catálogo, schemas, volume), 3 (`VOL`), 4 a 6 (origem fixada, hash, gravação em `dict_pinned/bdefa03`), 8 a 10 (leitura, `dict_fields` com validação antes de gravar, validação), 13 a 15 (tipos Protheus → Spark e alerta), 17 (validar e criar as 5 tabelas Bronze) 18 (revisão dos DECIMAL, total 132) e 19 (assert dos três DECIMAL da SG1, `OK: DECIMAL da SG1 conferidos.`). Markdown de Etapa 1 a 4 nas células 1, 7, 12 e 16; o da célula 12 agora trata só dos tipos.

**Próximos passos, em ordem:**
1. Feito na aula 8: assert dos DECIMAL da SG1 (célula 19) e Markdown da célula 12 ajustado.
2. Feito na aula 9 (commit 5087ffa): notebook `01_bronze_cadastros` (Markdown de abertura + células `CAMPOS DO NNR`, `MONTAR NNR - VALIDAR`, `GRAVAR NNR - BRONZE`). `bronze.nnr` tem 7 linhas: filial 01 com locais 01 a 05 (matéria-prima, embalagens, prod. em processo, produto acabado, quarentena) e filial 02 com 04 e 05. `NNR_DESCRI` tem no máximo 20 caracteres; texto vazio = "", booleanos = false, `D_E_L_E_T_` vazio, `R_E_C_N_O_` de 1 a 7. `NNR_TIPO` e `NNR_MRP` ficam vazios (valores válidos não verificados).
3. Feito na aula 10 (commit 2870582): Markdown da Etapa 2, células 6 a 8 (`CAMPOS DO SB1`, `MONTAR SB1 - VALIDAR`, `GRAVAR SB1 - BRONZE`); cabeçalho da célula 2 corrigido. `bronze.sb1` tem 20 itens: 8 MP, 4 EM, 3 PI, 5 PA (`B1_COD` MP0001.., `B1_UM` KG para MP/PI e UN para EM/PA, `B1_LOCPAD` 01/02/03/04 = códigos do NNR, `B1_GRUPO` tipo+01, peso e preço só nos PA). Filial vazia (compartilhada). NCM, alíquotas, `B1_CUSTD` e `B1_UPRC` vazios/zero: entram no Configurador de Tributos e no custo médio. Linha de produtos: massas e biscoitos (BOM PA → PI → MP, EM no PA).
4. Próximo: Markdown da Etapa 3 e desenho do SA1 (clientes; compartilhada, `modo` C), depois SA2 (fornecedores) e SG1 (BOM), com `B1_COD` da SB1 como referência.
5. Quando pedido, atualizar o PDF (o PDF em `docs/` descreve 18 células; a célula 19 e o Markdown da célula 12 ainda não constam) didático e colocá-lo em `docs/` somente com autorização.

**Pendências e riscos conhecidos:** `dict_raw/` no volume contém arquivos antigos do `main.zip`, sem uso e não apagados; apagar só se Dennis pedir. O aviso do editor sobre `.schema` em laço (SCPAP001) é sugestão e foi mantido. A numeração "Etapa N" do notebook não coincide com a do roadmap (no roadmap, a etapa 3 é "DDL Bronze"). O CLAUDE.md da raiz manda ler as regras, este estado e o guia antes da primeira orientação. A branch `arquivo/cervejaria-etapa-2` e suas tags guardam o projeto descartado: não apagar sem pedido.

**Material de apoio:** o PDF "Guia didatico - Do dicionario ao Bronze" (18 páginas) descreve cada célula e o porquê; está em [docs/Guia didatico - Do dicionario ao Bronze.pdf](../docs/Guia%20didatico%20-%20Do%20dicionario%20ao%20Bronze.pdf) (versão de 14/12/2026, notebook com 18 células). Atualizar o PDF quando o notebook mudar de forma relevante.

## Evidências disponíveis

| Etapa | Estado |
|---|---|
| 1. Ambiente | Execução anterior validada pelo usuário em protheus_lab, schemas metadata, bronze, silver e gold, volume metadata.landing |
| 2. Dicionário | Execução anterior validada com 830 campos únicos por tabela e posições contínuas. Contagens reconfirmadas localmente |
| 3. DDL | Oito testes Python passaram com os arquivos fixados. Em 14/12/2026 Dennis criou as 5 tabelas bronze no Databricks, com estrutura conferida (17, 262, 244, 293 e 29 colunas). Execução completa do notebook sem erro (14/12/2026). Histórico dict_fields_history e carga de dados pendentes |
| 4 a 20 | [Planejamento e critérios de aceite](../docs/ROADMAP.md). Carga de dados ainda não iniciada |

## Decisões e limites

- Todo notebook novo abre com Markdown (objetivo, finalidade, circunstâncias, regras, etapas, saídas). Todo pedido de Commit & Push vem com mensagem e descrição.
- Notebooks ficam dentro do Git folder (`notebooks/`); fora dele não há botão de Git.

- Fonte Johnnni/protheus-dicionario, commit bdefa03. O [manifesto](../knowledge/sources.json) é a referência de versão. A release 12.1.2610 e a licença da fonte não foram confirmadas.
- A referência técnica usa download direto de cada arquivo, validação de blob, pasta exclusiva, prévia e histórico por versão. O histórico começa na primeira aplicação desta revisão. Não reconstrói cargas anteriores.
- Os três campos de sistema são acréscimos do simulador. As relações do JSON são domínios SX9. SBM, SM0, SE4, SAH e CT1 ainda não estão implementadas neste projeto.
- A pasta _fontes/ é local e ignorada pelo Git. Não publicar o dicionário bruto.
