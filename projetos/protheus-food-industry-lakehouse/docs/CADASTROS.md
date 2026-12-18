# Cadastros sintéticos da Alimenta Brasil (camada Bronze)

Este documento registra o desenho das cinco tabelas de cadastro já carregadas na Bronze: chave, compartilhamento, quantidade de linhas e regras. Ele atende ao critério da etapa 4 do [roteiro](ROADMAP.md): chaves e compartilhamento documentados.

## Origem e método

- **Estrutura** (colunas, ordem, tipos): vem do dicionário público de terceiros `Johnnni/protheus-dicionario`, fixado no commit `bdefa03` e conferido por hash. O repositório contém só metadados. Não é fonte oficial da TOTVS, a versão do Protheus não está identificada e a licença não aparece na página do repositório.
- **Dados** (linhas): sintéticos, definidos por listas fixas nos notebooks. Não há aleatoriedade: a mesma execução gera o mesmo resultado. Nomes, CNPJs e produtos são fictícios.
- **Notebooks:** [00_setup_ambiente](../notebooks/00_setup_ambiente.ipynb) cria o dicionário e as tabelas Bronze (vazias). [01_bronze_cadastros](../notebooks/01_bronze_cadastros.ipynb) monta, valida e grava as linhas.
- **Gravação:** `overwrite` em cada tabela, então repetir a execução não duplica linhas.

## Resumo

| Tabela | Conteúdo | Compartilhamento (`modo`) | Chave | Linhas | Colunas |
|---|---|---|---|---|---|
| `bronze.nnr` | Locais de estoque | exclusiva por filial (E) | `NNR_FILIAL + NNR_CODIGO` | 7 | 17 |
| `bronze.sb1` | Produtos e insumos | compartilhada (C) | `B1_COD` | 20 | 293 |
| `bronze.sa1` | Clientes | compartilhada (C) | `A1_COD + A1_LOJA` | 12 (10 clientes) | 262 |
| `bronze.sa2` | Fornecedores | compartilhada (C) | `A2_COD + A2_LOJA` | 10 | 244 |
| `bronze.sg1` | Estrutura de produtos (BOM) | exclusiva por filial (E) | `G1_FILIAL + G1_COD + G1_COMP` | 30 | 29 |

As colunas incluem as três de sistema do Protheus: `D_E_L_E_T_`, `R_E_C_N_O_` e `R_E_C_D_E_L_`. Em tabela compartilhada, a filial fica em branco.

## Regras gerais de preenchimento

- Campo de texto sem valor: vazio. Numérico sem valor: 0. Lógico: `false`. `D_E_L_E_T_` vazio (registro ativo). `R_E_C_N_O_` sequencial a partir de 1. `R_E_C_D_E_L_` igual a 0.
- Texto não excede o tamanho do dicionário (`tam`); a célula de validação confere isso antes de gravar.
- Datas ficam como texto `AAAAMMDD` na Bronze. A conversão para `DATE` ocorre na Silver.
- Só os campos necessários ao projeto recebem valor. Campos de tributo, custo, endereço, banco e contabilidade ficam vazios nesta fase.

## NNR — locais de estoque

- Duas filiais: `01` (matriz, fábrica) e `02` (filial, distribuição).
- Filial `01`: locais `01` matéria-prima, `02` embalagens, `03` produto em processo, `04` produto acabado, `05` quarentena. Filial `02`: locais `04` e `05`.
- O código do local tem o mesmo significado nas duas filiais. A descrição (`NNR_DESCRI`) tem no máximo 20 caracteres.
- `NNR_TIPO` e `NNR_MRP` ficam vazios.

## SB1 — produtos e insumos

- Linha de produtos: massas e biscoitos. 20 itens: 8 MP (`MP0001` a `MP0008`), 4 EM (`EM0001` a `EM0004`), 3 PI (`PI0001` a `PI0003`) e 5 PA (`PA0001` a `PA0005`).
- `B1_UM`: `KG` para MP e PI; `UN` para EM e PA. `B1_LOCPAD`: `01` MP, `02` EM, `03` PI, `04` PA, coerente com o NNR. `B1_GRUPO`: tipo + `01`.
- `B1_PESO` e `B1_PRV1` só nos PA. `B1_CUSTD` e `B1_UPRC` ficam vazios ou zero: o custo entra no método médio ponderado móvel, sem custo padrão digitado. Desde 18/12/2026 os 12 insumos (8 MP e 4 EM) têm campos fiscais: `B1_POSIPI` (NCM de 8 dígitos), `B1_ORIGEM` 0, `B1_TE` (TES de entrada padrão de fornecedor em SP: 102 para farinha e açúcar, 101 para os demais), `B1_PICM` 18, `B1_IPI` e `B1_PPIS`/`B1_PCOFINS`. PI e PA ficam sem campos fiscais por enquanto (o tributo das vendas entra no Configurador de Tributos).

## SA1 — clientes

- 10 clientes e 12 linhas (`C00001` e `C00004` têm loja `02`). Todos pessoa jurídica (`A1_PESSOA` = `J`), `A1_TIPO` = `R`, país `105` BRASIL.
- UFs: SP, RJ, MG, PR, RS, BA e GO, pois o destino pesa em ICMS e, depois, em IBS/CBS.
- CNPJ fictício com dígitos verificadores válidos, base `99`. A1_COD_MUN tem 5 dígitos (os últimos do código IBGE de 7).

## SA2 — fornecedores

- 10 fornecedores (`F00001` a `F00010`), todos com loja `01`, pessoa jurídica (`A2_TIPO` = `J`), nas mesmas cidades do SA1.
- CNPJ fictício com dígitos verificadores válidos, base `98`, distinto dos clientes.
- Desenho para uso futuro em compras (não gravado): F00001 → MP0001; F00002 → MP0002; F00003 → MP0003; F00004 → MP0004; F00005 → MP0005; F00006 → MP0006; F00007 → MP0008; F00008 → MP0007; F00009 → EM0001 e EM0002; F00010 → EM0003 e EM0004.
- Condição de pagamento, banco, endereço e limite de crédito ficam vazios.

## SG1 — estrutura de produtos

- Filial `01` (onde há fábrica). 30 linhas e 8 pais: 5 PA e 3 PI, em 3 níveis (PA → PI → MP/EM). `PA0003` usa também `MP0008` direto.
- `G1_QUANT` é a quantidade por 1 unidade do pai. `G1_PERDA` = 2,00 (%) nas linhas MP → PI e 0 nas demais. `G1_LOCCONS` é o armazém do componente.
- Vigência `G1_INI` = `20240101` e `G1_FIM` = `20491231` para todas as linhas. `G1_FIXVAR` = `V`.
- A água não é item cadastrado, então cada PI soma menos de 1 kg de MP por kg.

## Validações aplicadas antes de gravar

| Tabela | O que a célula `MONTAR ... - VALIDAR` confere |
|---|---|
| NNR | Número de linhas, chave única, `R_E_C_N_O_` único, tamanho de texto |
| SB1 | Linhas por tipo, `B1_COD` único, tipos válidos, `B1_LOCPAD` existente no `bronze.nnr`, peso e preço só nos PA |
| SA1 | Chave `A1_COD + A1_LOJA`, 10 clientes, CNPJ único e com dígitos válidos, `A1_COD_MUN` com 5 dígitos |
| SA2 | Chave, CNPJ único, válido e diferente dos clientes, `A2_COD_MUN` com 5 dígitos |
| SG1 | Pai e componente existem na SB1, sem ciclos, todo MP/EM usado, balanço de massa dos PA (soma em KG igual a `B1_PESO`), soma das MP por kg de PI de no máximo 1 |

Cada gravação é seguida de leitura da tabela com conferência de contagem, chave e schema.

## O que não foi verificado

- **Códigos IBGE:** São Paulo, Campinas e Porto Alegre foram conferidos no site do IBGE. Rio de Janeiro, Belo Horizonte, Curitiba, Salvador e Goiânia vêm de conhecimento próprio e não foram conferidos.
- **Valores do Protheus** usados de memória, sem checagem no dicionário: `A1_TIPO` = `R`, `A2_TIPO` = `J`, `B1_TIPO` (`MP`, `EM`, `PI`, `PA`), `G1_FIXVAR` = `V`, `20491231` como "sem data final" e `D_E_L_E_T_` vazio para registro ativo. O dicionário traz `combo` e `indices`, que ainda não usamos para conferir isso.
- **Cobertura da etapa 5:** a vigência (`G1_INI` menor ou igual a `G1_FIM`) e a compatibilidade de unidades além dos KG dos PA ainda não têm teste próprio.
