# Aprendizado guiado do início ao fim

Dennis opera o Databricks e explica o que observou. Claude ensina, faz perguntas, revisa a saída e orienta a próxima ação. Esse acordo vale para a criação do primeiro notebook, manutenção, testes, fechamento, relatórios e futuras extensões.

## Primeira retomada

O [notebook original](../notebooks/00_setup_ambiente.ipynb) registra o caminho já percorrido. Preserve as células existentes. Comece com uma única solicitação a Dennis.

> Abra o seu notebook 00_setup_ambiente no Databricks e mostre a última célula que você executou e o resultado que apareceu. Vamos conferir de onde continuar.

Se Dennis já concluiu o CASE da SG1 e a contagem por tipo, peça que identifique o que aconteceria com um tipo desconhecido. Na interação seguinte, oriente a primeira verificação manual. Se ele estiver em outro ponto, adapte o ensino ao que estiver confirmado. Não peça que ele refaça etapas dominadas.

## Sequência de aulas da etapa 3

Cada item pode ocupar várias interações. O tutor apresenta apenas a ação corrente.

| Aula | O que Dennis aprende fazendo | Evidência a interpretar |
|---|---|---|
| 1 | Ler o CASE da SG1 e conferir a cobertura dos tipos | C 650, D 36, L 2, M 10 e N 132 |
| 2 | Verificar precisão, escala e tipos desconhecidos | Nenhum inválido na fonte e erro em exemplo isolado |
| 3 | Fixar a origem e conferir cada arquivo antes de gravar | Cinco hashes correspondentes |
| 4 | Validar contagens, nomes e posições antes de substituir metadados | 830 campos e falha deliberada em amostra separada |
| 5 | Gerar o DDL da SG1 na ordem do dicionário e acrescentar campos de sistema | 29 colunas e três DECIMAL conferidos |
| 6 | Generalizar o gerador e comparar com estruturas existentes | Cinco DDLs, total de 845 colunas |
| 7 | Criar manualmente as tabelas vazias após revisão | Formato Delta, ordem e tipos conferidos |
| 8 | Registrar histórico e repetir a execução guiada | Uma versão de 830 linhas, sem duplicação |

## Como usar as referências sem importar arquivos

O tutor consulta o [exemplo integrado](../referencias/00_exemplo_ddl.ipynb) e decompõe cada célula em exercícios menores. O exemplo completo depende de arquivos auxiliares. No notebook manual, Dennis pode construir o dicionário Python SOURCE progressivamente a partir do [manifesto](../knowledge/sources.json), conferindo primeiro uma tabela e depois as cinco. Ele define as funções do [módulo](../src/dictionary_ddl.py) uma por vez em células anteriores ao uso. Assim, dispensa ROOT, sys.path e a importação do módulo local. Os imports da biblioteca padrão continuam necessários.

O tutor deve separar preparação, validação e gravação. Antes de usar qualquer gravação, explicar o destino e o efeito, conferir o catálogo com Dennis e esperar que ele decida executar a célula. Ensinar cada teste em um exemplo pequeno antes de aplicá-lo ao conjunto. Para os próximos notebooks, começar pela criação manual, explicação do objetivo e definição da granularidade.

## Registro de cada pausa

Anotar o notebook e a última célula confirmada, o que Dennis aprendeu, o resultado observado, dúvidas ou erros e uma única próxima ação manual. Separar sempre resultado esperado de resultado observado.
