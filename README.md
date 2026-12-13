# Dennis | Controladoria, FP&A e dados

Sou analista de controladoria e estudo como integrar dados de estoque, produção e contabilidade para explicar a margem de um produto. Neste portfólio, documento as decisões de negócio, o código e as verificações que sustentam cada resultado.

## [Alimenta Brasil S.A. · Custos industriais e análise de margem](projetos/protheus-food-industry-lakehouse/README.md)

**Quando o preço de um insumo sobe, quanto do aumento chega ao custo dos produtos vendidos e quanto fica no estoque?** O projeto simula uma indústria alimentícia e acompanha essa pergunta desde a estrutura dos dados até o fechamento mensal.

[Ver exemplo de cálculo](projetos/protheus-food-industry-lakehouse/docs/CASO.md) · [Examinar o código](projetos/protheus-food-industry-lakehouse/src/dictionary_ddl.py) · [Conferir os testes](projetos/protheus-food-industry-lakehouse/docs/VALIDACAO.md)

### O que já pode ser avaliado

| Competência | Evidência disponível |
|---|---|
| Controladoria industrial | [Exemplo de média móvel e conciliação de estoque](projetos/protheus-food-industry-lakehouse/docs/CASO.md), com premissas e cálculo manual |
| Modelagem de dados | [Cinco estruturas inspiradas no Protheus](projetos/protheus-food-industry-lakehouse/README.md#estruturas-de-dados), com 830 campos de origem e 15 colunas técnicas |
| Python e qualidade de dados | [Oito testes executados localmente](projetos/protheus-food-industry-lakehouse/tests/test_dictionary.py), incluindo arquivos divergentes, campos duplicados e precisão decimal |
| Databricks e SQL | [Notebook de desenvolvimento](projetos/protheus-food-industry-lakehouse/notebooks/00_setup_ambiente.ipynb) e [consulta de comparação de versões](projetos/protheus-food-industry-lakehouse/sql/comparar_versoes.sql) |

### Em desenvolvimento

O próximo marco técnico é confirmar a criação das cinco tabelas Delta no Databricks. O primeiro marco de negócio será conciliar estoque, produção, custo dos produtos vendidos e resultado de um mês. A [sequência de entregas](projetos/protheus-food-industry-lakehouse/docs/ROADMAP.md) inclui orçamento, projeções e Power BI.

**Autoria e contato** · [Dennis no GitHub](https://github.com/dennisdmn)  
**Escopo** · Estudo com empresa fictícia, dados operacionais sintéticos e metadados de fonte externa. Sem vínculo oficial com a TOTVS.  
**Licença** · [MIT](LICENSE) para o material autoral do repositório. Consulte a [origem dos metadados](projetos/protheus-food-industry-lakehouse/knowledge/sources.json).
