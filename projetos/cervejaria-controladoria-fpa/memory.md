# Memória do projeto — decisões estáveis

| ID | Tema | Decisão | Alternativa descartada |
|---|---|---|---|
| D01 | Cenário | Cervejaria artesanal fictícia | Café, chocolate |
| D02 | Estrutura | Matriz + Filial + subsidiária comercial 100% (eliminações de consolidação) | Só Matriz + Filial |
| D03 | Canais | Distribuidores, bares/restaurantes, taproom/e-commerce, exportação | Canal único |
| D04 | Produtos | MP, MI e PA com estrutura (BOM) | — |
| D05 | Período | Histórico 2024–2026; orçamento 2027–2029 | — |
| D06 | Forecast | 2027, jan–mar fictícios como realizado (3+9) | 1 mês de realizado |
| D07 | Fórmulas | Excel 365: PROCX e SOMASES | SOMARPRODUTO, ÍNDICE/CORRESP |
| D08 | Checagens | Só no Excel | Replicar no Databricks e no Power BI |
| D09 | DRE | Gerencial (custeio variável) e Societária (custo médio, CPC 51) + ponte | Só uma DRE |
| D10 | DFC | Direto e indireto, juros em financiamento, caixa mínimo que aciona captação | Caixa mínimo só monitorado |
| D11 | Dívida | SAC (CAPEX, CDI + spread) e PRICE (giro, prefixado, acionado pelo caixa mínimo) | Contrato único |
| D12 | Plano de contas | Multifuncional, sem plano referencial do SPED | Com referencial |
| D13 | Plataforma | Excel → Python → Databricks → Power BI; sem SQLite | SQLite |
| D14 | Idioma | README em português, sem versão bilíngue | Bilíngue |
| D15 | Granularidade | Excel agregado + amostra de documentos; grão completo no Databricks | Tudo no Excel |
| D16 | Power BI | Import com detalhe completo e drill-through; público; RLS em versão não pública | DirectQuery puro |
| D17 | GitHub | Monorepo público `portfolio-dados-financas`; projeto em `projetos/cervejaria-controladoria-fpa/` | Repositório separado |
| D18 | Versionamento | Commits por etapa; binários em Releases | Binários no histórico |
| D19 | Pastas | Pasta de trabalho no Drive; clone Git fora do Drive | Clone dentro do Drive |
| D20 | Modo de trabalho | Claude constrói, Dennis revisa; esquema das tabelas aprovado antes de materializar | — |
| D21 | Justificativas de desvios | Tabela fato ZJD no grão conta × centro de custo × mês × efeito; canal e produto só em receita e CPV | Texto livre fora do modelo |
| D22 | Materialidade | Limites (% e R$) por grupo de contas em Premissas (ZPR) | Sem limite |
| D23 | Segmento e região | ZSG (8 segmentos sob o canal), ZRG (6 regiões), CC2 (municípios); ZDR no grão segmento × região × produto; fora do razão contábil | Só canal |
| D24 | Segmento e região nas fatos | Fatos levam só a chave do cliente; segmento e região vêm da ZHC (histórico com vigência) pela data da NF | Gravar na NF; join com cadastro atual (distorce histórico) | REVISADA pela D142: ZHC extinta; fatos usam segmento e região atuais da SA1 e da CC2 |
| D25 | Proxy de produto e canal na contabilidade | Item contábil (CTD) = produto + COMUM; classe de valor (CTH) = canal; em CT2, CTI, ZOR (receita e CPV) e ZJD | Conta por produto |
| D26 | Qualidade da justificativa | ZJD_QUALIDADE (Boa, Vaga, Sem evidência) por 3 critérios, fórmula + ajuste manual | Só status |
| D27 | Nomes de campos | Nomes do Protheus no bronze; nomes amigáveis no Power BI; chaves SK na silver | Nomes amigáveis em toda a cadeia |
| D28 | Frete CIF e FOB | Venda CIF = despesa variável (510101001); venda FOB = sem lançamento; compra FOB = frete rateado no custo das MP (110301005); compra CIF = embutido no preço; tipo em F2_TPFRETE/F1_TPFRETE | Conta única de frete |
| D29 | Prazo de venda | À vista e a prazo pela condição de pagamento (SE4, em A1_COND e F2_COND): taproom/e-commerce à vista (PIX ou cartão D+30, recebível da adquirente 110201003); bares 14–28 dias; distribuidores 28/42/56; exportação 60 dias ou antecipado | Só a prazo |
| D30 | Comissão | Despesa no faturamento (competência); pagamento no recebimento (A3_ALBAIXA = 100%, Lei 4.886/65 art. 32); passivo 210601004; e-commerce sem comissão; vendedores em SA3, comissões em SE3 | Pagar no faturamento |
| D31 | Item e classe nas despesas variáveis de venda | Amplia D25 e D21: frete CIF, comissão e taxas (5101) também levam item (produto) e classe (canal), em CT2, CTI, ZOR e ZJD | Ratear despesas variáveis por produto e canal |
| D32 | Cut-off | Não aplicar cut-off: sem tabela ZCO nem ajustes de corte; receita e custo reconhecidos na data da NF | Ajustes de cut-off (ZCO) |
| D33 | Grupos do plano de contas | 1 Ativo, 2 Passivo e PL, 3 Receitas, 4 Custos (CPV), 5 Despesas operacionais, 6 Resultado financeiro e IR; máscara MV_MASCARA = 11223 (1-2-4-6-9, analíticas com 9 dígitos; padrão de fábrica 11123 descartado) | 4 Custos e despesas juntos |
| D34 | Contas adicionais de dívida e tributos | ACC (210203, juros em 620101005) como 3ª linha de dívida, além de SAC e PRICE (D11), e desconto de duplicatas (210202); IRPJ/CSLL diferidos no BP (120102 ativo, 220401 passivo) | Só SAC e PRICE; IR diferido só no resultado |
| D35 | Empresas e filiais (SM0) | Duas empresas no Protheus: 01 Cervejaria (01-01 Matriz Campinas/SP, administrativo + produção; 01-02 Filial Ribeirão Preto/SP, produção) e 02 Subsidiária comercial (02-01 São Paulo/SP); todas em SP | Subsidiária como filial 03 da empresa 01; filial em MG |
| D36 | Chave do estabelecimento | EMPFIL = M0_CODIGO + M0_CODFIL (0101, 0102, 0201): no bronze a carga acrescenta a empresa (sufixo da tabela) a *_FILIAL; silver e Power BI usam EMPFIL nas FKs para SM0 | Usar só *_FILIAL (01 existe nas duas empresas) |
| D37 | Regime tributário | Empresa 01 no Lucro Real; subsidiária 02 no Lucro Presumido (PIS/COFINS cumulativo até 2026, sem crédito na compra intercompany, sem IR diferido); limite de receita do Presumido testado quando houver faturamento | Lucro Real nas duas |
| D38 | Consolidação | Subsidiária 100% consolidada integralmente; investimento por equivalência na controladora (CPC 18), eliminado na ZIC | Não consolidar; participação < 100% |
| D39 | Dados cadastrais da SM0 | Nome fictício "Lupulária"; CNPJ e IE fictícios com DV válido (raízes geradas com semente 42); região sai do município (CC2 → ZRG); capacidade e custos fixos por fábrica em ZPR/CTT, não na SM0 | Números sem DV; região e capacidade na SM0 |
| D40 | CMV na subsidiária (CT1 v1.1) | A subsidiária 0201 é comercial (não fabrica): o custo da revenda é CMV, não CPV. Grupo 41 = "Custo dos produtos e mercadorias vendidos (CPV e CMV)"; 4105 = "CMV - mercadorias para revenda"; CT1_ZDRES ganha a linha "Custo das mercadorias vendidas". CPV só em 0101 e 0102; o CMV intercompany é eliminado na consolidação (ZIC) | Manter "CPV de revenda" | Aprovada (Dennis, 2026-12-07) |
| D41 | Estrutura da CTT | Máscara 1-2-3 (6 dígitos): área › departamento › estabelecimento + sequência; 4º dígito 1 = 0101, 2 = 0102, 3 = 0201; código único no grupo. Áreas: 1 Produção, 2 Apoio à produção, 3 Comercial, 4 Administrativo. 48 centros (28 analíticos) | Código sem significado; máscara longa | Aprovada (Dennis, 2026-12-07) |
| D42 | Lotação do centro | CTT compartilhada (CTT_FILIAL vazio), lotação em CTT_ZEMPFI (EMPFIL, D36); produção e apoio só em 0101 e 0102; na empresa 02 os sintéticos são replicados na CTT020 | CTT exclusiva por filial | Aprovada (Dennis, 2026-12-07) |
| D43 | Centros de lucro e contas aceitas | Centros de lucro = unidades de venda 301101, 301201, 301301 (CTT_ZTPCR); prefixos do CT1 aceitos em CTT_ZGRCTA (301301: 3;4105;51, sem CPV de produção); grupo 6 só em 402101 (empresa 01) e 402301 (empresa 02) | Centro de lucro por canal ou produto (já em CTH/CTD) | Aprovada (Dennis, 2026-12-07) |
| D44 | Rateio e gestores na CTT | Rateio documentado no cadastro (CTT_ZRATEI e CTT_ZBASRT): apoio → produtivos; produtivos → produtos; comercial e administrativo → centros de lucro só no gerencial. CTT_RESP com códigos G001–G017 reservados para a ZGE | Rateio só no orçamento; gestor em texto livre | Aprovada (Dennis, 2026-12-07) |
| D45 | Abas de referência no Excel | Abas que copiam chaves de outra dimensão (CTT_ref na ZGE; SM0 em Premissas da CTT) ficam só para checagem de FK. A relação oficial é modelada na silver e no Power BI (modelo_dados, seção 7) | Vínculo entre pastas de trabalho; remover a aba | Aprovada (Dennis, 2026-12-07) |
| D46 | Gestores da ZGE | 18 gestores: G001–G017 reservados na CTT v1 + G018 (coordenadora de FP&A), revisora das justificativas (ZJD_REVISOR) | Revisor fora da ZGE | Aprovada (Dennis, 2026-12-07) |
| D47 | Vínculos ZGE × CTT | ZGE_CUSTO = centro de lotação do gestor (custo de pessoal); CTT_RESP = centros sob gestão | Um só campo para lotação e responsabilidade | Aprovada (Dennis, 2026-12-07) |
| D48 | Lotação dos diretores | Centros já existentes: industrial 205101 (vai ao CPV pelo rateio), comercial 302101, adm-fin 402101, geral 401101 | Criar centros de diretoria (reabre a CTT v1) | Aprovada (Dennis, 2026-12-07) |
| D49 | Hierarquia e alçada | 4 níveis (Diretoria geral, Diretoria, Gerência, Coordenação) com ZGE_SUPER; alçada por nível em Premissas (5 mi, 1 mi, 200 mil, 50 mil por ajuste). Fluxo como no Protheus: 1º aprovador = CTT_RESP do centro; acima da alçada sobe pelo ZGE_SUPER (organograma) | Hierarquia pela árvore de centros; alçada individual | Substituída pela D125 (2026-12-10) |
| D50 | G008 | Coordenador de PCP (Campinas) e suprimentos (405101) reporta ao diretor industrial, embora 405101 esteja na área 4 | Reportar ao diretor adm-fin | Aprovada (Dennis, 2026-12-07); a v2 da ZGE (D125) tirou a hierarquia, e a mistura de áreas (203101 e 405101) continua |
| D51 | Histórico da ZGE | Sem vigência na v1: gestores no cargo antes de 01/2024 e ativos (ZGE_DTFIM vazio); troca de gestor pode entrar como evento de cenário | Simular troca em 2024–2026 (exigiria vigência na CTT_RESP) | Aprovada (Dennis, 2026-12-07) |
| D52 | Dados pessoais fictícios | E-mails no domínio reservado lupularia.example (RFC 2606) e usuários Protheus 000101–000118 | Domínio .com.br | Aprovada (Dennis, 2026-12-07) |
| D125 | ZGE v2: cadastro mínimo | Alçada de aprovação fora do escopo. A ZGE perde ZGE_NIVEL, ZGE_SUPER, ZGE_ALCADA, a aba de limites (5 mi / 1 mi / 200 mil / 50 mil) e o organograma; ficam código, nome, cargo, lotação (ZGE_CUSTO), e-mail, usuário, datas, bloqueio e revisor. Os 18 gestores continuam. Orçado × realizado precisa de responsável por centro, não de fluxo de aprovação. A release etapa-2-zge-v1 permanece como histórico (mudança de rumo, não apagamento); v2 sem release ainda | Extinguir a ZGE (quebra SA3 A3_ZGESTOR, ZJD, ZPA, ZSV e perde nome e e-mail); manter alçada e hierarquia | Aprovada (Dennis, 2026-12-10) |
| D126 | CTT_RESP e orçamento nativo | CTT_RESP é campo customizado, sem equivalente nativo confirmado no TDN (nenhum campo de responsável na CTT; OHE é do SIGAPFS). Orçado × realizado usa AK5/AK6, AK1/AK2/AK3 e AKD (SIGAPCO, TDN pageId 271667086) com CTT e CT1, ligando ao responsável pela CTT. Alçada nativa: Compras = SAL/SAK/SCR (MATA114/MATA096); Orçamento = ALK/ALL/ALM (fora do escopo). Campos dessas tabelas NÃO CONFIRMADOS (só os nomes foram lidos) | AKX/AKG (acesso por usuário, sem nome nem lotação); SAK/SAL | Aprovada (Dennis, 2026-12-10) |
| D127 | CTH compartilhada | CTH_FILIAL vazio (canal é visão do grupo). Modo compartilhado/exclusivo é configuração da SX2; NÃO CONFIRMADO para a CTH. Verificar em ambiente real | CTH exclusiva por filial | Aprovada (Dennis, 2026-12-10) |
| D128 | CTH enxuta | 4 classes analíticas planas (1–4); campos CTH_FILIAL, CTH_CLVL (9 posições, TDN), CTH_DESC01, CTH_CLASSE, CTH_BLOQ (1 bloqueada, 2 ativa); sem CTH_NORMAL, hierarquia ou máscara (máscara NÃO CONFIRMADA); valores de CTH_CLASSE NÃO CONFIRMADOS | Hierarquia; máscara | Aprovada (Dennis, 2026-12-10) |
| D129 | Campo do lançamento | O lançamento liga à CTH por CT2_CLVLDB e CT2_CLVLCR (9 posições), confirmado na TDN (CTBA102). CT2_CLVL não existe: corrige premissa anterior | CT2_CLVL | Aprovada (Dennis, 2026-12-10) |
| D130 | Segmentos da SX5 | 8 segmentos já usados na SA1 v1.1 (101, 102, 203, 204, 205, 306, 307, 408); chave 1ª posição = canal, 2ª–3ª = sequência geral; nenhum segmento sem cliente; canal derivado na silver (LEFT(X5_CHAVE,1)) | Segmentos novos | Aprovada (Dennis, 2026-12-10) |
| D131 | Código da tabela SX5 | "SG" mantido provisório. NÃO CONFIRMADO se já é tabela padrão TOTVS; conferir na SX5 do ambiente real. Constante única na aba Checagens da SX5 | Trocar já | Aprovada (Dennis, 2026-12-10) |
| D132 | Condições de compra na SE4 | 013 à vista (PIX), 014 15 dias, 016 30 dias, 017 30/60 dias (2x), 018 60 dias (boleto): só as que a SA2 usa (013: 2 fornecedores, 014: 2, 016: 32, 017: 1, 018: 3). SE4 é única para compras e vendas (TDN FAT0089); 019–099 reservados | Tabela própria de compras; prazos sem fornecedor | Aprovada (Dennis, 2026-12-10) |
| D133 | E4_ZCANAL nas compras | Vazio: canal é FK para a CTH e um código "0" ou "N/A" quebraria a FK. Prazo máximo de compra (60 dias) em Premissas da SE4 | Valor "0" ou "N/A" | Aprovada (Dennis, 2026-12-10) |
| D134 | Venda × compra na SE4 | Finalidade derivada do canal (vazio = compra), coluna calculada, sem campo novo. Convenção frágil: na silver (Etapa 5), derivar a finalidade do uso real (A1_COND = venda, A2_COND = compra). Campo nativo de finalidade NÃO CONFIRMADO | Campo E4_ZUSO; faixa de código | Aprovada (Dennis, 2026-12-10) |
| D135 | Meio e prazo das compras | 013 PIX / dinheiro; 014–018 boleto; dias corridos, tipo 1, como na venda | Novos meios (TED, cartão corporativo) | Aprovada (Dennis, 2026-12-10) |
| D136 | Sem amarração SE4 × SED | A natureza fica em A2_NATUREZ (SA2) e no título; não depende do prazo | E4_ZNATUR | Aprovada (Dennis, 2026-12-10) |
| D137 | Sem condição de 28 dias | Código 015 descartado, sem renumerar 016–018 (código estável; 015 não será reutilizado). Os 5 fornecedores da SA2 que usavam 015 (000011, 000012, 000018, 000031, 000032) e a condição padrão da categoria EMB passam para 016: SA2 v1.1 | Renumerar 016–018 | Aprovada (Dennis, 2026-12-10) |
| D138 | ZRG extinta | A região comercial (1–6) fica como domínio de CC2_ZREGIAO (aba Premissas da CC2 v1.1); A1_ZREG segue derivada do município; dimensão de região derivada na silver. Substitui o "ZRG a construir" das D23, D85, D111. SM0 v1 ainda cita ZRG em decisão histórica (corrigir na próxima revisão) | Tabela ZRG de 6 linhas | Aprovada (Dennis, 2026-12-10) |
| D139 | ZAJ e ZSV extintas | Ajuste de gestor = diferença entre versões do ZOR/ZVR; motivo e tipo (saving, imprevisto, remanejamento) em ZJD_EFEITO e ZJD_TEXTO. Pedido de verba nativo = contingência PCO (ALI/ALJ, workflow MV_PCOWFC, TDN 423943977), não usada por depender de alçada (D125). Pipeline de savings sem nativa: vira efeito "saving" na ZJD | Ajustes e pipeline como tabelas | Aprovada (Dennis, 2026-12-10) |
| D140 | ZPA extinta | Metas = o próprio ZOR; plano de ação = texto em ZJD_PLANOACAO. TDN: "Plano de Ação" (SGAA090) é do SIGAMDT (segurança do trabalho), não serve; nativa de FP&A NÃO ENCONTRADA | Tabela de metas e planos | Aprovada (Dennis, 2026-12-10) |
| D141 | ZJD mantida, enxuta (fato da Etapa 3, não construída na Etapa 2) | Sai ZJD_AJUSTE (FK da ZAJ) e a FK de ZJD_PLANOACAO para ZPA (vira texto). Ficam grão, valores, efeito, natureza, status, qualidade (D26), gestor e revisor (FK ZGE v2). TDN tem tela "Justificativa Orçamentária" (pageId 270085893) com orçado × realizado por centro de custo ou conta; produto e tabela de gravação NÃO CONFIRMADOS como Protheus | ZJD completa; nativa | Aprovada (Dennis, 2026-12-10) |
| D142 | ZHC extinta; SF4 passa para a Etapa 3 | ZHC (customizada) seria cópia da SA1, que não tem troca de segmento na v1: fatos levam só a chave do cliente e usam segmento, município e região atuais (SA1 e CC2). SF4 (TES, nativa) sai da Etapa 2 e entra na Etapa 3 junto com a SD2; escopo previsto: venda, devolução de venda, bonificação, compra de MP e embalagem, devolução de compra e transferência entre filiais. Campos da SF4 (inclusive CBS/IBS/IS) a CONFIRMAR no TDN antes de construir. SA1 e demais planilhas ainda citam ZHC em texto histórico (corrigir na próxima revisão de cada uma) | Manter a ZHC; SF4 na Etapa 2 | Aprovada (Dennis, 2026-12-10) |
| D53 | CT1 v1.2 (estoques × SB1) | Nova analítica 110301006 "Água, adjuntos e aditivos" (reduzido 00168, no fim da sequência, sem renumerar as demais) e 110303001 renomeada para "Cervejas e chope (produtos acabados)" | Lançar água, gritz e aditivos em "Malte"; manter "Cerveja em garrafa 600 ml" | Aprovada (Dennis, 2026-12-07) |
| D54 | Tipos de produto (SB1) | Tipos padrão do Protheus: PA, PI (granel; o "MI" da D04), MP, EM e ME (mercadoria para revenda). MC = material de consumo, no domínio sem itens | MC para revenda; MI para granel | Aprovada (Dennis, 2026-12-07) |
| D55 | SB1 compartilhada | Um cadastro (B1_FILIAL vazio) com B1_ZEMPFI: produção só em 0101/0102, revenda (ME) só em 0201. A silver separa por EMPFIL se precisar reproduzir SB1010/SB1020 | Uma SB1 por empresa | Aprovada (Dennis, 2026-12-07) |
| D56 | Revenda × SKU-mãe | ME com código próprio (ME + número do PA) e B1_ZSKUMA → PA; herda UM, conversão, NCM, CEST, validade, estilo e formato. Separa CPV (fábricas) de CMV (0201, D40) e permite eliminar o intercompany | Revender com o código do PA | Aprovada (Dennis, 2026-12-07) |
| D57 | Unidades | PA e ME em caixa (lata, long neck) ou unidade (barril); 2ª UM em litros (B1_SEGUM = L, B1_CONV) para KPIs em hectolitro | Cadastro em litros ou hectolitros | Aprovada (Dennis, 2026-12-07) |
| D58 | Portfólio | 4 estilos (Pilsen, Puro Malte, IPA, Weiss), 14 SKUs de PA, 4 PI, 15 MP, 16 EM, 13 ME (sem barril 50 L). IPA lata 473 ml lançada em 03/2025 (B1_ZDTLAN) | Todos os estilos em todos os formatos | Aprovada (Dennis, 2026-12-07) |
| D59 | Produção por fábrica | Ribeirão Preto (0102) só Pilsen e Puro Malte em lata; long neck, chope e estilos especiais só em Campinas (embarrilamento só em 103101) | Mesmo portfólio nas duas fábricas | Aprovada (Dennis, 2026-12-07) |
| D60 | Embalagens | Lata impressa por SKU e rótulo por estilo no long neck. Barril é vasilhame retornável (imobilizado), fora da SB1 | Lata lisa com rótulo; barril como EM | Aprovada (Dennis, 2026-12-07) |
| D61 | Reforma tributária na SB1 | Linha do Protheus: SB1 guarda NCM saneada, CEST, origem, grupo tributário (ICMS/IPI atuais) e perfil de produto B1_ZPERF (P001–P004), que liga o item ao Configurador de Tributos. cClassTrib e alíquotas de IBS/CBS no Configurador; Imposto Seletivo como tributo próprio (2027). Cronograma LC 214/2025 2026–2033 em Premissas; alíquotas sem fonte ficam vazias | Campos de cClassTrib, IS e teor alcoólico no cadastro | Aprovada (Dennis, 2026-12-07) |
| D62 | Lote e validade | B1_RASTRO = L em PA, PI, ME e insumos perecíveis; validade em dias (lata/long neck 120–180, chope 30, granel 30). Embalagens e água sem lote | Lote em tudo ou em nada | Aprovada (Dennis, 2026-12-07) |
| D63 | Armazéns | Armazém padrão por tipo: 01 MP, 02 EM, 03 PI, 04 PA, 05 ME. Cadastro NNR fica para depois | Armazém único | Aprovada (Dennis, 2026-12-07) |
| D64 | Condições de pagamento (SE4) | 12 condições 001–012 (4 canais da D03 e prazos da D29); 013–099 reservados | Uma condição por cliente | Aprovada (Dennis, 2026-12-09) |
| D65 | SE4 tipo 1 | Só tipo 1 do Protheus: prazos em dias corridos em E4_COND, até 3 parcelas iguais; tipos 2–9 não verificados | Tipos 2–9 | Aprovada (Dennis, 2026-12-09) |
| D66 | SE4 compartilhada | E4_FILIAL vazio (mesmo critério de CT1, CTT e ZGE) | SE4 por filial | Aprovada (Dennis, 2026-12-09) |
| D67 | Canal na SE4 | Campo customizado E4_ZCANAL (FK CTH desde D93) com prazo máximo por canal em Premissas | Sem canal na SE4 | Aprovada (Dennis, 2026-12-09) |
| D68 | Cartão de crédito | 30 dias, recebível da adquirente (110201003); taxa da adquirente é despesa variável (D31), fora da SE4 | Taxa em E4_ACRSFIN | Aprovada (Dennis, 2026-12-09) |
| D69 | Acréscimo financeiro | E4_ACRSFIN = 0; juro embutido no preço de lista | Juro de 1% a.m. | Aprovada (Dennis, 2026-12-09) |
| D70 | Exportação na SE4 | 60 dias (câmbio a prazo) ou antecipada; moeda e câmbio na SE1/SM2 (Etapa 3) | Moeda na SE4 | Aprovada (Dennis, 2026-12-09) |
| D71 | Prazo médio contratado | Média simples das parcelas; base de comparação com o PMR real (SE1/SE5) | Ponderar por valor | Aprovada (Dennis, 2026-12-09) |
| D72 | Códigos de canal | 1 Distribuidores, 2 Bares e restaurantes, 3 Taproom e e-commerce, 4 Exportação (propostos; agora são CTH_CLVL, D93) | Siglas alfabéticas | Aprovada (Dennis, 2026-12-09) |
| D73 | Elenco da SA3 | 11 vendedores: taproom e e-commerce (pontos de venda direta), 2 key accounts de distribuidores, 6 de bares (3 externos, 3 internos) e 1 agente de exportação | Um vendedor por cliente | Aprovada (Dennis, 2026-12-09) |
| D74 | SA3 compartilhada | A3_FILIAL vazio, com A3_ZEMPFI (empresa de lotação) | SA3 por filial | Aprovada (Dennis, 2026-12-09) |
| D75 | Comissão na baixa | A3_ALEMISS = 0 e A3_ALBAIXA = 100 (D30), soma verificada por checagem | Comissão na emissão | Aprovada (Dennis, 2026-12-09) |
| D76 | Teto de comissão por canal | Premissas: distribuidores 2%, bares 5%, exportação 3%, taproom e e-commerce 0% (taproom 0% é proposta; D30 só cita o e-commerce) | Comissão única | Aprovada (Dennis, 2026-12-09) |
| D77 | Interno × externo | Interno recebe pela folha (3%); externo é representante autônomo pago por título na SE2 (A3_FORNECE/A3_LOJA; fornecedores 000001–000004 reservados para a SA2) | Todos como fornecedor | Aprovada (Dennis, 2026-12-09) |
| D78 | Gestor na SA3 | A3_ZGESTOR (FK ZGE) restrito a G002 e subordinados diretos (G009, G010, G011); não usa A3_GEREN | Sem gestor no vendedor | Aprovada (Dennis, 2026-12-09) |
| D79 | Canal do vendedor | Um canal por vendedor (A3_ZCANAL) | Vendedor em vários canais | Aprovada (Dennis, 2026-12-09) |
| D80 | Dados da SA3 | CPF fictício com dígito válido; e-mail lupularia.example; sem troca de vendedor em 2024–2026 | Histórico de carteira | Aprovada (Dennis, 2026-12-09) |
| D81 | ZGE_ref na SA3 | Cópia da ZGE v1 só para checagem de FK; relação oficial na silver e no Power BI (D45) | FK só no Python | Aprovada (Dennis, 2026-12-09) |
| D82 | SA1 compartilhada | A1_FILIAL vazio, compartilhada entre empresas e filiais (padrão do Protheus); quem fatura vem da nota (F2_FILIAL) | SA1 separada por empresa | Aprovada (Dennis, 2026-12-09) |
| D83 | Chave da SA1 | A1_COD + A1_LOJA; faixas de código por canal; loja 02 = filial do mesmo grupo (3 distribuidores, mesma raiz de CNPJ) | Código sequencial único | Aprovada (Dennis, 2026-12-09) |
| D84 | Elenco da SA1 | 93 linhas (90 clientes): 2 consumidores finais padrão (taproom e e-commerce, sem CPF), 12 distribuidores (+3 lojas), 70 entre bares, restaurantes e eventos, 6 importadores | Um cliente por consumidor do e-commerce | Aprovada (Dennis, 2026-12-09) |
| D85 | Segmento e região na SA1 | ZSG (8) e ZRG (6) como no modelo 5.1, códigos propostos 01–08 e 1–6; A1_ZREG derivada do município (CC2) | Região digitada no cliente | Aprovada (Dennis, 2026-12-09) |
| D86 | Municípios e países | 38 municípios + exterior (CC2_ref parcial); códigos IBGE (7 dígitos) e Bacen NÃO conferidos contra as tabelas oficiais (IBGE inacessível no ambiente) | Tabela completa de municípios | Aprovada (Dennis, 2026-12-09) |
| D87 | Regras de A1_COND e A1_VEND | Condição e vendedor do mesmo canal do cliente; risco E só à vista; limite de crédito obrigatório a prazo nos canais 1, 2 e 4 | Condição livre | Aprovada (Dennis, 2026-12-09) |
| D88 | Dados fictícios da SA1 | CNPJ/CPF e IE de SP com dígito válido (testado em rotina independente), ISENTO fora de SP, e-mail @cliente.example, endereço e CEP inventados | CNPJ sem dígito válido | Aprovada (Dennis, 2026-12-09) |
| D89 | Histórico do cliente | SA1 guarda só o estado atual de segmento, município e canal; sem histórico: ZHC extinta pela D142 (o texto original previa a ZHC, uma linha por cliente em A1_DTCAD) | Histórico na SA1 | Aprovada (Dennis, 2026-12-09) |
| D90 | Exportação na SA1 | A1_EST = EX, A1_COD_MUN = 99999, A1_PAIS pelo código Bacen, sem CGC; região 6 (Exterior) | Município fictício no exterior | Aprovada (Dennis, 2026-12-09) |
| D91 | Intercompany fora da SA1 | Empresas do grupo (Matriz → subsidiária) não são clientes da SA1 na v1; ficam na ZIC. Se a NF intercompany entrar na SF2, a SA1 ganha uma linha para a 0201 | Cadastrar a 0201 como cliente da 0101 | Aprovada (Dennis, 2026-12-09) |
| D92 | A1_NATUREZ | Fora da v1; entra com a SED | Natureza fixa digitada | Aprovada (Dennis, 2026-12-09) |
| D93 | Canal na classe de valor | Canal = CTH_CLVL (códigos 1–4); ZCN extinta. Limite a prazo, prazo máximo e teto de comissão ficam em Premissas | Manter ZCN | Aprovada (Dennis, 2026-12-10) |
| D94 | Segmento na SX5 | Segmentos em tabela genérica SX5 (código SG provisório), chave de 3 posições = canal + segmento (ex.: 306); ZSG extinta | Manter ZSG | Aprovada (Dennis, 2026-12-10) |
| D95 | Campos de canal e segmento | A1_ZSEG e ZDR_SEGMENTO (ZHC_SEGMENTO saiu com a ZHC, D142) passam de 2 para 3 posições; A1_ZCANAL, E4_ZCANAL e A3_ZCANAL mantêm o nome e apontam para a CTH | Renomear todos os campos | Aprovada (Dennis, 2026-12-10) |
| D96 | Hierarquia canal → segmento | Mantida pela 1ª posição da chave; checagem A1_ZCANAL = 1ª posição de A1_ZSEG | Segmento também na CTH via Cl. Superior | Aprovada (Dennis, 2026-12-10) |
| D97 | Revisões das dimensões | v1 preservadas; SA1, SE4 e SA3 ganham v1.1 (Drive e project-files) | Alterar as v1 | Aprovada (Dennis, 2026-12-10) |
| D98 | SA2 compartilhada | A2_FILIAL vazio, como SA1 (D82): um fornecedor atende as 3 empresas; compartilhamento NÃO CONFIRMADO na TOTVS | SA2 por empresa | Aprovada (Dennis, 2026-12-10) |
| D99 | Chave da SA2 | A2_COD + A2_LOJA; loja 01 em todos os 40 fornecedores da v1 | Lojas extras | Aprovada (Dennis, 2026-12-10) |
| D100 | Representantes na SA2 | Fornecedores 000001–000004 = os 4 vendedores externos da SA3 v1.1 (mesmo nome e CPF); comissão paga por título a pagar (D30) | Criar representantes novos | Aprovada (Dennis, 2026-12-10) |
| D101 | A2_ZCATEG (customizado) | Categoria de compra: MP, EMB, UTIL, SERV, IND, REP (40 fornecedores: 4 REP + 8 MP + 9 EMB + 4 UTIL + 9 SERV + 6 IND, incluindo 2 do exterior) | Sem categoria | Aprovada (Dennis, 2026-12-10) |
| D102 | A2_CONTA | 210101001 fornecedores nacionais; 210101002 estrangeiros (CT1 v1.2); 210101003 intercompany sem fornecedor na v1 | Conta única | Aprovada (Dennis, 2026-12-10) |
| D103 | Condições de compra | SE4 recebe 013 à vista, 014 15d, 015 28d, 016 30d, 017 30/60d, 018 60d; a SA2 usa cópia em SE4_ref. Pendente: SE4 v1.2 com essas condições | Tabela própria de compras | Aprovada (Dennis, 2026-12-10) |
| D104 | A2_NATUREZ | Por categoria, de 2.01.01 a 2.05.01, FK para a SED v1 (D116–D124); a SED confirmou que nenhum código da SA2 muda (D124). Sem retenções nem detalhe fiscal na SA2 (D122). A2_NATUREZ NÃO CONFIRMADO na TOTVS além do título do artigo | Modelar a SED dentro da SA2; campos fiscais | Aprovada (Dennis, 2026-12-10) |
| D105 | Fonte TOTVS da SA2 | Central de Atendimento TOTVS confirmou 10 campos: A2_COD, A2_LOJA, A2_NOME, A2_NREDUZ, A2_END, A2_BAIRRO, A2_EST, A2_MUN, A2_TIPO, A2_CGC. Demais NÃO CONFIRMADOS (TDN indisponível na consulta); conferir A2_COND, A2_CONTA, A2_BANCO | Propor sem conferir | Aprovada (Dennis, 2026-12-10) |
| D106 | Dados fictícios da SA2 | CNPJ/CPF e IE de SP com dígito válido, e-mail @fornecedor.example; exterior sem documento nem banco; A2_COD_MUN com 7 dígitos (D108) | CNPJ sem dígito | Aprovada (Dennis, 2026-12-10) |
| D107 | CC2 compartilhada | CC2_FILIAL vazio, como SA1/SA2; compartilhamento NÃO CONFIRMADO na TOTVS | CC2 por empresa | Aprovada (Dennis, 2026-12-10) |
| D108 | Código do município | CC2_CODMUN com 5 dígitos (IBGE sem a UF), chave CC2_EST + CC2_CODMUN (TDN boletim 118756: A1/A2_COD_MUN tam. 05, ExistCpo na CC2; boletim é da localização Colômbia). Resolvida: IBGE de 7 dígitos é enriquecimento da silver, SA1 v1.1 e SA2 mantêm 7 dígitos e a silver padroniza | SA1 v1.2 / SA2 r2 por causa do IBGE | Aprovada (Dennis, 2026-12-10) |
| D109 | IBGE de 7 dígitos | Gerado na silver (Databricks, Etapa 5): código IBGE da UF + CC2_CODMUN. Sem CC2_ZIBGE na CC2 | Campo customizado CC2_ZIBGE | Aprovada (Dennis, 2026-12-10) |
| D110 | Escopo da CC2 | 42 municípios usados em SA1/SA2/SM0 + Exterior (43 linhas); códigos IBGE não conferidos online, dígito verificador validado por fórmula | Carga completa de 5.570 municípios | Aprovada (Dennis, 2026-12-10) |
| D111 | Região no município | CC2_ZREGIAO (1–6) como FK da ZRG, ainda a construir | Região só na SA1 | Aprovada (Dennis, 2026-12-10) |
| D112 | Exterior | CC2_EST = EX, CC2_CODMUN = 99999; países na SYA. NÃO CONFIRMADO na TOTVS | Países na CC2 | Aprovada (Dennis, 2026-12-10) |
| D113 | SYA compartilhada | YA_FILIAL vazio, como SA1/SA2/CC2; compartilhamento NÃO CONFIRMADO na TOTVS | SYA por empresa | Aprovada (Dennis, 2026-12-10) |
| D114 | Escopo e campos da SYA | Só os 7 países de SA1/SA2 (BR, US, PT, AR, UY, PY, DE) e campos nativos YA_FILIAL, YA_CODGI, YA_SIGLA, YA_DESCR (TDN TSS0076 e buscas); exportação entra quando houver cliente de fato; flags e regiões na silver | 21 países com exportação especulativa; campos Z | Aprovada (Dennis, 2026-12-10) |
| D115 | Código do país | Bacen de 3 dígitos (105 Brasil), já usado em A1_PAIS/A2_PAIS; YA_SISEXP não preenchido. Códigos Bacen e siglas ISO NÃO VERIFICADOS online | Código ISO numérico | Aprovada (Dennis, 2026-12-10) |
| D116 | SED compartilhada | ED_FILIAL vazio, como SA1/SA2/CC2; compartilhamento NÃO CONFIRMADO na TOTVS | SED por empresa | Aprovada (Dennis, 2026-12-10) |
| D117 | Máscara e grupos | MV_MASCNAT=122 (9.99.99): 1 Receitas, 2 Pagamentos operacionais, 3 Financiamento, 4 Investimentos, 5 Transferências; preserva os códigos 2.01.01–2.05.01 da SA2 (TDN FINA010) | Máscara plana ou 4 níveis | Aprovada (Dennis, 2026-12-10) |
| D118 | Sintéticas e analíticas | ED_TIPO + ED_PAI com MV_NATSINT=1: 38 naturezas, 21 analíticas. Nomes ED_* além de ED_CODIGO, ED_DEBITO e ED_CREDIT NÃO CONFIRMADOS | Só analíticas | Aprovada (Dennis, 2026-12-10) |
| D119 | Receitas por canal | 1.01.01–1.01.04 = canais 1–4 da CTH; ligação na silver | Campo de canal na SED | Aprovada (Dennis, 2026-12-10) |
| D120 | ED_CONTA | Só em 7 naturezas com conta única na CT1 v1.2; as demais definidas na silver | Mapear toda natureza | Aprovada (Dennis, 2026-12-10) |
| D121 | ED_ZDFC (customizado) | O/I/F/T/E. Juros pagos = F; rendimento de aplicação que não é equivalente de caixa = I; CDB com liquidez diária = E (sem linha própria na DFC). CPC 03 (R2) itens 31–33 | DFC só pela conta | Aprovada (Dennis, 2026-12-10) |
| D122 | Retenções | Sem naturezas de IRF, ISS e INSS (MV_IRF, MV_ISS, MV_INSS) nem detalhe fiscal; entram se contas a pagar pedir | Modelar retenções | Aprovada (Dennis, 2026-12-10) |
| D123 | Fonte TOTVS da SED | TDN "Naturezas - FINA010 - Financeiro - P12" lido no navegador do Dennis; domínios 0–3 de uso e 1/2 de tipo NÃO CONFIRMADOS (conferir na SX3) | Propor sem conferir | Aprovada (Dennis, 2026-12-10) |
| D124 | Impacto na SA2 | Nenhum A2_NATUREZ muda; só o texto da D104 da SA2 passa a dizer que a SED está definida (ajuste na revisão da SA2) | Trocar os códigos da SA2 | Aprovada (Dennis, 2026-12-10) |

## Premissas fixas (Pxx)
Status: "proposta" = sugerida pelo Claude, aguarda confirmação do Dennis.

| ID | Tema | Valor | Status |
|---|---|---|---|
| P01 | Semente aleatória | 42 (gerador Python e amostras do Excel) | Confirmada (2026-12-06) |
| P02 | Séries macro reais | BCB/SGS: IPCA (433), IGP-M (189), SELIC meta (432), PTAX venda (1); data de corte registrada na aba Premissas | Confirmada (2026-12-06) |
| P03 | Macro 2027–2029 | Mediana do Boletim Focus na data de corte; sem Focus para a série, premissa própria justificada na aba Decisoes | Confirmada (2026-12-06) |
| P04 | Clone Git local | `C:\dev\portfolio-dados-financas` (fora do Google Drive); commits e push só a partir daqui | Confirmada (2026-12-06) |
| P05 | Janela temporal | 36 meses de histórico real (2024–2026), orçamento 2027, forecast 2028–2029; jan–mar 2027 como realizado fictício (3+9) | Confirmada (2026-12-09) |
| P06 | CBS | 10,5% (proposta do relator, reduzida de 11,3%); ainda não definitiva | Confirmada como premissa-base (2026-12-09) |
| P07 | IBS | 18,7% (alíquota de referência do CG-IBS para 2027) | Confirmada como premissa-base (2026-12-09) |
| P08 | Imposto Seletivo (cerveja) | 4,2% (MP de nov/2026, a converter em lei). Carga sobre cerveja em 2027 ≈ 33,4% (CBS + IBS + IS, com IPI zerado) | Confirmada como premissa-base (2026-12-09) |
| P09 | IPI em 2027 | Alíquota zero para cerveja e insumos; TIPI continua válida para o histórico 2024–2026 | Confirmada (2026-12-09) |

## Glossário
MC = margem de contribuição · CoefVar = coeficiente de variação · PVM = preço/volume/mix ·
MP = matéria-prima · MI = material intermediário (no Protheus, tipo PI = produto intermediário/granel, D54) · PA = produto acabado ·
EM = embalagem · ME = mercadoria para revenda · MC = material de consumo · EMPFIL = empresa + filial (0101, 0102, 0201; D36) ·
CPV = custo dos produtos vendidos (fábricas) · CMV = custo das mercadorias vendidas (revenda na 0201; D40) ·
B1_ZPERF = perfil tributário do produto (P001–P004), ligado ao Configurador de Tributos (D61) · alçada = limite de aprovação por nível (D49; fora do escopo desde a D125).

Próximo ID livre: D143 (D98–D106 são da SA2; D132–D137 da SE4 v1.2; D138–D141 cortes ZRG/ZAJ/ZSV/ZPA e ZJD). Estado atual e pendências: `HANDOFF.md` e `progress.md`.

**Pendências de verificação em ambiente real (CTH e SX5):** (1) se a CTH é compartilhada ou exclusiva (D127); (2) se o código "SG" já é tabela padrão da TOTVS (D131). Também NÃO CONFIRMADOS: máscara da CTH e valores de CTH_CLASSE (D128).
