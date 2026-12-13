# Alimenta Brasil S.A. | Lakehouse industrial

**Quanto custa produzir e vender um lote de alimentos?** Este laboratório usa dados sintéticos para estudar como compras, estoque, produção e vendas afetam o custo e a margem. A meta é fechar um mês e reconciliar os movimentos com a DRE gerencial.

Simulador educacional inspirado no TOTVS Protheus, sem vínculo oficial ou garantia de compatibilidade com uma release. A empresa é fictícia.

**Estágio atual** — Etapa 3. O código gera DDL para cinco tabelas Delta. Os testes locais passaram. A execução da nova versão no Databricks ainda precisa ser confirmada. Consulte o [estado do projeto](PROJECT_STATE.md) e o [roteiro de entregas](docs/ROADMAP.md).

## Arquitetura e escopo

```mermaid
flowchart TD
    A["Dicionário fixado"] --> B["Metadata · campos e versões"]
    B --> C["DDL Bronze · 5 tabelas"]
    D["Cadastros e movimentos sintéticos"] -.-> C
    C -.-> E["Silver · regras e integração"]
    E -.-> F["Estoque, produção e custos"]
    E -.-> G["Financeiro e contabilidade"]
    F -.-> H["Gold · fechamento e margens"]
    G -.-> H
    H -.-> I["Power BI · DRE e rentabilidade"]
```

As setas tracejadas indicam trabalho futuro. O código atual cria estruturas vazias. Ainda não há movimentos industriais ou resultados financeiros publicados.

| Estrutura | Conteúdo | Campos de origem | Colunas Bronze |
|---|---|---:|---:|
| NNR | Locais de estoque | 14 | 17 |
| SA1 | Clientes | 259 | 262 |
| SA2 | Fornecedores | 241 | 244 |
| SB1 | Produtos | 290 | 293 |
| SG1 | Estruturas de produtos | 26 | 29 |
| **Total** | | **830** | **845** |

O [contrato em Python](src/dictionary_ddl.py) preserva a posição e mapeia C, D e M para STRING, L para BOOLEAN e N para DECIMAL(tam, dec). Datas serão tratadas na Silver. O simulador acrescenta `D_E_L_E_T_` STRING, `R_E_C_N_O_` BIGINT e `R_E_C_D_E_L_` BIGINT. Esses tipos técnicos são escolhas do laboratório.

## Como acompanhar o aprendizado

Dennis cria e executa manualmente cada célula no Databricks, com orientação do Claude do começo ao fim. O [notebook 00](notebooks/00_setup_ambiente.ipynb) registra o progresso anterior. A primeira ação é abrir esse notebook e identificar a última saída confirmada. Consulte o [guia de aprendizagem](docs/APRENDIZADO.md) e o [acordo de tutoria](CLAUDE.md).

O [exemplo integrado](referencias/00_exemplo_ddl.ipynb) e os módulos auxiliares são referências para o tutor. As implementações de referência e o progresso do aluno são acompanhados separadamente. Não é preciso importar o exemplo nem clonar o repositório para seguir as aulas.

O ambiente previsto é Databricks com Unity Catalog, acesso a raw.githubusercontent.com e permissão para usar schemas e volumes. A referência usa protheus_lab. Com um catálogo existente, há a opção CRIAR_CATALOGO = False. A prévia prepara o ambiente e grava os arquivos em pasta exclusiva. A publicação das tabelas ocorre somente com APLICAR = True. Veja a [lista de verificações](docs/VALIDACAO.md).

## Testes e fontes

Na pasta do projeto, use Python 3.10 ou superior, sem bibliotecas externas.

```bash
python -m unittest discover -s tests -v
```

Para incluir a integração, defina `DICT_DIR` com a pasta que contém os cinco JSONs originais, lado a lado. Veja [resultados, comandos e limites](docs/VALIDACAO.md).

O [manifesto](knowledge/sources.json) fixa a [fonte externa](https://github.com/Johnnni/protheus-dicionario/tree/bdefa039ced1ff5ca68cf72b0be77e980ec62f42) e os identificadores Git dos arquivos. A licença da fonte não foi confirmada. O dicionário bruto fica fora do repositório. A licença do monorepo não se estende automaticamente a dados de terceiros.
