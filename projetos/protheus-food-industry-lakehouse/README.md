[Portfólio de Dennis](../../README.md) / Controladoria industrial

# Alimenta Brasil S.A. | Do estoque à margem

Uma compra mais cara pode reduzir a margem deste mês e ainda afetar os próximos. Para separar esses efeitos, o projeto acompanha o custo desde o recebimento de um insumo até a venda do produto acabado.

**Primeiro objetivo de negócio** — fechar um mês de uma fábrica fictícia e reconciliar o saldo de estoque, a produção em andamento, o custo dos produtos vendidos (CPV) e a demonstração do resultado (DRE).

[Exemplo numérico](docs/CASO.md) · [Evidências técnicas](docs/VALIDACAO.md) · [Plano de entregas](docs/ROADMAP.md)

## Situação das entregas

| Situação | Evidência |
|---|---|
| Validado localmente | [Gerador de definições de tabelas em Python](src/dictionary_ddl.py) e [oito testes](tests/test_dictionary.py) com a versão fixada do dicionário |
| Em validação no Databricks | A configuração e a leitura do dicionário foram confirmadas na etapa anterior. Falta criar e conferir as cinco tabelas Delta em duas execuções |
| Planejado | Movimentos sintéticos, estrutura multinível, custeio por absorção, fechamento, Power BI e planejamento financeiro |

## Como os dados sustentam a análise

```mermaid
flowchart TD
    A["Dicionário versionado"] --> B["Conferência dos arquivos e campos"]
    B --> C["Python · definição de cinco tabelas"]
    C -.-> D["Bronze · estruturas Delta"]
    E["Operações sintéticas"] -.-> D
    D -.-> F["Silver · estoque e produção"]
    D -.-> G["Silver · vendas e contabilidade"]
    F -.-> H["Gold · fechamento conciliado"]
    G -.-> H
    H -.-> I["Power BI · custos e margens"]
```

As linhas contínuas mostram o que foi testado localmente. Linhas tracejadas indicam integração pendente ou trabalho futuro.

## Estruturas de dados

| Estrutura | Conteúdo | Campos de origem | Colunas Bronze |
|---|---|---:|---:|
| NNR | Locais de estoque | 14 | 17 |
| SA1 | Clientes | 259 | 262 |
| SA2 | Fornecedores | 241 | 244 |
| SB1 | Produtos | 290 | 293 |
| SG1 | Estruturas de produtos | 26 | 29 |
| **Total** | | **830** | **845** |

O [contrato em Python](src/dictionary_ddl.py) preserva a posição e mapeia C, D e M para STRING, L para BOOLEAN e N para DECIMAL(tam, dec). Datas serão tratadas na Silver. O simulador acrescenta `D_E_L_E_T_` STRING, `R_E_C_N_O_` BIGINT e `R_E_C_D_E_L_` BIGINT. Esses tipos técnicos são escolhas do laboratório.

## Como avaliar o trabalho

- O [notebook de desenvolvimento](notebooks/00_setup_ambiente.ipynb) registra o trabalho realizado até o mapeamento inicial dos tipos.
- O [exemplo integrado de referência](referencias/00_exemplo_ddl.ipynb) mostra o fluxo completo proposto. A validação em Spark e Delta continua pendente.
- O [registro de validação](docs/VALIDACAO.md) contém os comandos de teste, os critérios de aceite e as limitações.
- O [plano de integração](docs/INTEGRACAO.md) explica a seleção dos cadastros e das regras financeiras.

## Método e fontes

Dennis desenvolve manualmente no Databricks com apoio de IA para tutoria, revisão e exemplos de referência. O processamento é determinístico. A empresa é fictícia e os dados operacionais serão sintéticos. O projeto é um simulador educacional independente, sem vínculo oficial com a TOTVS ou garantia de compatibilidade com uma versão do ERP.

O [manifesto](knowledge/sources.json) fixa a [fonte externa](https://github.com/Johnnni/protheus-dicionario/tree/bdefa039ced1ff5ca68cf72b0be77e980ec62f42) e os identificadores Git dos arquivos. A licença da fonte não foi confirmada. O dicionário bruto fica fora do repositório. A licença do monorepo não se estende automaticamente a dados de terceiros.
