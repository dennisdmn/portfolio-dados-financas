# Plano de contas CT1 — dados (cadastro fictício da cervejaria)
# Formato: código | descrição | natureza (1 devedora, 2 credora) | perfil (só analíticas)

CONTAS = """
1|ATIVO|1
11|ATIVO CIRCULANTE|1
1101|CAIXA E EQUIVALENTES DE CAIXA|1
110101|CAIXA|1
110101001|Caixa geral|1|CAIXA
110102|BANCOS CONTA MOVIMENTO|1
110102001|Banco conta movimento - Matriz|1|CAIXA
110102002|Banco conta movimento - Filial|1|CAIXA
110102003|Banco conta movimento - Subsidiária comercial|1|CAIXA
110103|APLICAÇÕES DE LIQUIDEZ IMEDIATA|1
110103001|CDB com liquidez diária|1|CAIXA
1102|CONTAS A RECEBER|1
110201|CLIENTES|1
110201001|Clientes - mercado interno|1|AR
110201002|Clientes - exportação|1|AR
110201003|Cartões a receber (adquirentes)|1|AR_CARTAO
110202|PERDAS ESTIMADAS EM CRÉDITOS (PECLD)|2
110202001|(-) PECLD|2|AR_RED
110203|PARTES RELACIONADAS|1
110203001|Contas a receber intercompany|1|AR_IC
1103|ESTOQUES|1
110301|MATÉRIAS-PRIMAS (MP)|1
110301001|Malte|1|EST
110301002|Lúpulo|1|EST
110301003|Levedura|1|EST
110301004|Embalagens (garrafas, rótulos, tampas, caixas)|1|EST
110301005|Fretes sobre compras FOB (CT-e rateado no custo das MP)|1|EST_FRETE
110301006|Água, adjuntos e aditivos|1|EST
110302|PRODUTOS EM ELABORAÇÃO (MI)|1
110302001|Mosto e chope a granel|1|EST
110303|PRODUTOS ACABADOS (PA)|1
110303001|Cervejas e chope (produtos acabados)|1|EST
110303002|Mercadorias para revenda (subsidiária comercial, compradas da Matriz e da Filial)|1|EST
110304|PERDAS ESTIMADAS EM ESTOQUES|2
110304001|(-) Provisão para perdas em estoques|2|EST_RED
1104|TRIBUTOS A RECUPERAR|1
110401|TRIBUTOS SOBRE CONSUMO A RECUPERAR|1
110401001|ICMS a recuperar|1|TRIB_REC
110401002|IPI a recuperar|1|TRIB_REC
110401003|PIS a recuperar|1|TRIB_REC
110401004|COFINS a recuperar|1|TRIB_REC
110401005|CBS a recuperar|1|TRIB_REC
110401006|IBS a recuperar|1|TRIB_REC
110402|TRIBUTOS SOBRE O LUCRO A RECUPERAR|1
110402001|IRPJ a recuperar e antecipado|1|TRIB_REC
110402002|CSLL a recuperar e antecipada|1|TRIB_REC
1105|OUTROS ATIVOS CIRCULANTES|1
110501|ADIANTAMENTOS E DESPESAS ANTECIPADAS|1
110501001|Adiantamentos a fornecedores|1|OUTROS_AC
110501002|Seguros a apropriar|1|OUTROS_AC
110502|ADIANTAMENTOS A EMPREGADOS|1
110502001|Adiantamento de salários (quinzenal)|1|ADTO_EMP
110502002|Adiantamento de 13º salário (1ª parcela)|1|ADTO_EMP
110502003|Adiantamento de férias|1|ADTO_EMP
12|ATIVO NÃO CIRCULANTE|1
1201|REALIZÁVEL A LONGO PRAZO|1
120101|DEPÓSITOS E CRÉDITOS DE LONGO PRAZO|1
120101001|Depósitos judiciais|1|RLP
120102|TRIBUTOS DIFERIDOS ATIVOS|1
120102001|IRPJ diferido ativo|1|IR_DIF_BP
120102002|CSLL diferida ativa|1|IR_DIF_BP
1202|INVESTIMENTOS|1
120201|PARTICIPAÇÕES EM CONTROLADAS|1
120201001|Investimento na subsidiária comercial (eliminado na consolidação)|1|INVEST
1203|IMOBILIZADO|1
120301|IMOBILIZADO EM OPERAÇÃO|1
120301001|Terrenos|1|IMOB
120301002|Edificações|1|IMOB
120301003|Máquinas e equipamentos de produção|1|IMOB
120301004|Barris e chopeiras em comodato|1|IMOB
120301005|Veículos|1|IMOB
120301006|Móveis e utensílios|1|IMOB
120301007|Equipamentos de informática|1|IMOB
120302|IMOBILIZADO EM ANDAMENTO|1
120302001|Obras e equipamentos em andamento (CAPEX)|1|IMOB
120303|DEPRECIAÇÃO ACUMULADA|2
120303001|(-) Depreciação acumulada - edificações|2|IMOB_RED
120303002|(-) Depreciação acumulada - máquinas e equipamentos|2|IMOB_RED
120303003|(-) Depreciação acumulada - barris e chopeiras|2|IMOB_RED
120303004|(-) Depreciação acumulada - veículos|2|IMOB_RED
120303005|(-) Depreciação acumulada - móveis e utensílios|2|IMOB_RED
120303006|(-) Depreciação acumulada - equipamentos de informática|2|IMOB_RED
1204|DIREITO DE USO (IFRS 16)|1
120401|DIREITO DE USO DE ARRENDAMENTOS|1
120401001|Direito de uso - imóveis|1|DU
120401002|Direito de uso - veículos|1|DU
120402|AMORTIZAÇÃO ACUMULADA DO DIREITO DE USO|2
120402001|(-) Amortização acumulada - direito de uso de imóveis|2|DU_RED
120402002|(-) Amortização acumulada - direito de uso de veículos|2|DU_RED
1205|INTANGÍVEL|1
120501|INTANGÍVEL EM OPERAÇÃO|1
120501001|Softwares e licenças|1|INTANG
120501002|Marcas e registros|1|INTANG
120502|AMORTIZAÇÃO ACUMULADA DO INTANGÍVEL|2
120502001|(-) Amortização acumulada - intangível|2|INTANG_RED
2|PASSIVO E PATRIMÔNIO LÍQUIDO|2
21|PASSIVO CIRCULANTE|2
2101|FORNECEDORES|2
210101|FORNECEDORES|2
210101001|Fornecedores nacionais|2|AP
210101002|Fornecedores estrangeiros|2|AP
210101003|Fornecedores intercompany|2|AP_IC
2102|EMPRÉSTIMOS E FINANCIAMENTOS - CURTO PRAZO|2
210201|EMPRÉSTIMOS E FINANCIAMENTOS|2
210201001|Financiamento CAPEX (SAC, CDI + spread) - parcela CP|2|DIV_CP
210201002|Capital de giro (PRICE, prefixado) - parcela CP|2|DIV_CP
210201003|Juros a pagar sobre empréstimos|2|DIV_CP
210202|DESCONTO DE DUPLICATAS (COM REGRESSO)|2
210202001|Duplicatas descontadas (valor de face)|2|DUP_DESC
210202002|(-) Encargos financeiros a apropriar - duplicatas descontadas|1|DUP_DESC
210203|ADIANTAMENTO DE CONTRATO DE CÂMBIO (ACC)|2
210203001|ACC - principal (USD convertido pela PTAX)|2|ACC
210203002|Juros a pagar - ACC|2|ACC
2103|ARRENDAMENTOS - CURTO PRAZO (IFRS 16)|2
210301|PASSIVO DE ARRENDAMENTO|2
210301001|Arrendamentos a pagar - parcelas CP (valor nominal)|2|ARR_CP
210301002|(-) Encargos financeiros a apropriar - CP|1|ARR_CP
2104|OBRIGAÇÕES TRABALHISTAS|2
210401|SALÁRIOS E ENCARGOS|2
210401001|Salários a pagar|2|TRAB
210401002|Provisão de férias e 1/3 constitucional|2|TRAB_PROV
210401005|Provisão de 13º salário|2|TRAB_PROV
210401006|Encargos sobre provisões de férias e 13º (INSS e FGTS)|2|TRAB_PROV
210401003|INSS a recolher|2|TRAB
210401004|FGTS a recolher|2|TRAB
2105|OBRIGAÇÕES TRIBUTÁRIAS|2
210501|TRIBUTOS SOBRE CONSUMO A RECOLHER|2
210501001|ICMS a recolher|2|TRIB_PAG
210501002|ICMS-ST a recolher|2|TRIB_PAG
210501003|IPI a recolher|2|TRIB_PAG
210501004|PIS a recolher|2|TRIB_PAG
210501005|COFINS a recolher|2|TRIB_PAG
210501006|CBS a recolher|2|TRIB_PAG
210501007|IBS a recolher|2|TRIB_PAG
210501008|Imposto Seletivo (IS) a recolher|2|TRIB_PAG
210502|TRIBUTOS SOBRE O LUCRO A RECOLHER|2
210502001|IRPJ a recolher|2|TRIB_PAG
210502002|CSLL a recolher|2|TRIB_PAG
210503|RETENÇÕES A RECOLHER|2
210503001|IRRF retido a recolher|2|TRIB_PAG
210503002|PIS retido a recolher|2|TRIB_PAG
210503003|COFINS retida a recolher|2|TRIB_PAG
210503004|CSLL retida a recolher|2|TRIB_PAG
210503005|INSS retido a recolher|2|TRIB_PAG
2106|OUTROS PASSIVOS CIRCULANTES|2
210601|OUTRAS OBRIGAÇÕES|2
210601001|Adiantamentos de clientes|2|OUTROS_PC
210601002|Dividendos a pagar|2|DIVID
210601003|Provisões operacionais (bônus, fretes a pagar)|2|OUTROS_PC
210601004|Comissões a pagar|2|COMIS_PAG
22|PASSIVO NÃO CIRCULANTE|2
2201|EMPRÉSTIMOS E FINANCIAMENTOS - LONGO PRAZO|2
220101|EMPRÉSTIMOS E FINANCIAMENTOS|2
220101001|Financiamento CAPEX (SAC, CDI + spread) - parcela LP|2|DIV_LP
220101002|Capital de giro (PRICE, prefixado) - parcela LP|2|DIV_LP
2202|ARRENDAMENTOS - LONGO PRAZO (IFRS 16)|2
220201|PASSIVO DE ARRENDAMENTO|2
220201001|Arrendamentos a pagar - parcelas LP (valor nominal)|2|ARR_LP
220201002|(-) Encargos financeiros a apropriar - LP|1|ARR_LP
2203|PROVISÕES DE LONGO PRAZO|2
220301|PROVISÕES PARA CONTINGÊNCIAS|2
220301001|Provisão para contingências trabalhistas e fiscais|2|PROV_LP
2204|TRIBUTOS DIFERIDOS PASSIVOS|2
220401|TRIBUTOS DIFERIDOS PASSIVOS|2
220401001|IRPJ diferido passivo|2|IR_DIF_BP_P
220401002|CSLL diferida passiva|2|IR_DIF_BP_P
23|PATRIMÔNIO LÍQUIDO|2
2301|CAPITAL SOCIAL|2
230101|CAPITAL SOCIAL|2
230101001|Capital social integralizado|2|CAPITAL
2302|RESERVAS DE LUCROS|2
230201|RESERVAS DE LUCROS|2
230201001|Reserva legal|2|RESERVA
230201002|Reserva de retenção de lucros|2|RESERVA
2303|LUCROS OU PREJUÍZOS ACUMULADOS|2
230301|LUCROS OU PREJUÍZOS ACUMULADOS|2
230301001|Lucros ou prejuízos acumulados|2|LUCROS
3|RECEITAS|2
31|RECEITA BRUTA|2
3101|VENDA DE PRODUTOS|2
310101|VENDA DE PRODUTOS|2
310101001|Venda de cerveja - mercado interno|2|REC
310101002|Venda de cerveja - exportação|2|REC
310101003|Venda de cerveja - intercompany (eliminada na consolidação)|2|REC_IC
32|DEDUÇÕES DA RECEITA BRUTA|1
3201|TRIBUTOS SOBRE VENDAS|1
320101|TRIBUTOS SOBRE VENDAS|1
320101001|ICMS sobre vendas|1|DED
320101002|IPI sobre vendas|1|DED
320101003|PIS sobre vendas|1|DED
320101004|COFINS sobre vendas|1|DED
320101005|CBS sobre vendas|1|DED
320101006|IBS sobre vendas|1|DED
320101007|Imposto Seletivo (IS) sobre vendas|1|DED
3202|DEVOLUÇÕES E ABATIMENTOS|1
320201|DEVOLUÇÕES E ABATIMENTOS|1
320201001|Devoluções de vendas|1|DED
320201002|Descontos comerciais e bonificações|1|DED
4|CUSTOS|1
41|CUSTO DOS PRODUTOS E MERCADORIAS VENDIDOS (CPV E CMV)|1
4101|CPV - MATERIAIS (VARIÁVEL)|1
410101|MATÉRIAS-PRIMAS CONSUMIDAS|1
410101001|Malte consumido|1|CPV_V
410101002|Lúpulo consumido|1|CPV_V
410101003|Levedura consumida|1|CPV_V
410101004|Embalagens consumidas|1|CPV_V
4102|CPV - CUSTOS DE TRANSFORMAÇÃO VARIÁVEIS|1
410201|UTILIDADES E INSUMOS VARIÁVEIS|1
410201001|Energia elétrica - produção|1|CPV_V
410201002|Água e efluentes - produção|1|CPV_V
410201003|CO2 e gases industriais|1|CPV_V
4103|CPV - CUSTOS FIXOS DE PRODUÇÃO (ABSORVIDOS)|1
410301|PESSOAL DE PRODUÇÃO|1
410301001|Salários e encargos - produção|1|CPV_F
410302|MANUTENÇÃO E OCUPAÇÃO DA FÁBRICA|1
410302001|Manutenção de máquinas e equipamentos|1|CPV_F
410302002|Controle de qualidade e laboratório|1|CPV_F
410303|DEPRECIAÇÃO DA FÁBRICA|1
410303001|Depreciação - edificações industriais|1|CPV_DA
410303002|Depreciação - máquinas e equipamentos fabris|1|CPV_DA
4105|CMV - MERCADORIAS PARA REVENDA|1
410501|CUSTO DAS MERCADORIAS VENDIDAS (CMV)|1
410501001|CMV - mercadorias revendidas (compradas da Matriz e da Filial)|1|CPV_IC
4104|CPV - PERDAS E AJUSTES DE ESTOQUE|1
410401|PERDAS E AJUSTES DE ESTOQUE|1
410401001|Perdas de produção e quebras|1|CPV_V
410401002|Ajuste de inventário|1|CPV_F
5|DESPESAS OPERACIONAIS|1
51|DESPESAS COM VENDAS|1
5101|DESPESAS VARIÁVEIS DE VENDA|1
510101|DESPESAS VARIÁVEIS DE VENDA|1
510101001|Fretes sobre vendas CIF (contratados e pagos pela empresa)|1|DV_FRETE
510101002|Comissões sobre vendas|1|DV_COMIS
510101003|Taxas de marketplace e meios de pagamento|1|DV_V
5102|DESPESAS FIXAS COMERCIAIS|1
510201|DESPESAS FIXAS COMERCIAIS|1
510201001|Salários e encargos - comercial|1|DV_F
510201002|Marketing e eventos|1|DV_F
510201003|Operação do taproom|1|DV_F
510202|DEPRECIAÇÃO COMERCIAL|1
510202001|Depreciação - barris e chopeiras em comodato|1|DV_DA
52|DESPESAS ADMINISTRATIVAS|1
5201|DESPESAS ADMINISTRATIVAS|1
520101|PESSOAL ADMINISTRATIVO|1
520101001|Salários e encargos - administrativo|1|DA_F
520102|SERVIÇOS E OCUPAÇÃO|1
520102001|Serviços de terceiros (contabilidade, jurídico, auditoria)|1|DA_F
520102002|Tecnologia da informação|1|DA_F
520102003|Aluguéis de curto prazo e baixo valor (fora do IFRS 16)|1|DA_F
520103|DEPRECIAÇÃO E AMORTIZAÇÃO ADMINISTRATIVAS|1
520103001|Depreciação - veículos|1|DA_DA
520103002|Depreciação - móveis e utensílios|1|DA_DA
520103003|Depreciação - equipamentos de informática|1|DA_DA
520103004|Amortização - intangível|1|DA_DA
520103005|Amortização - direito de uso de imóveis (IFRS 16)|1|DA_DU
520103006|Amortização - direito de uso de veículos (IFRS 16)|1|DA_DU
53|OUTRAS RECEITAS E DESPESAS OPERACIONAIS|1
5301|OUTRAS RECEITAS E DESPESAS OPERACIONAIS|1
530101|OUTRAS RECEITAS E DESPESAS OPERACIONAIS|1
530101001|Perdas estimadas em créditos (PECLD)|1|OUTR_OP
530101002|Resultado na venda de imobilizado|2|OUTR_NR
530101003|Provisão para contingências|1|OUTR_NR
530101004|Resultado de equivalência patrimonial (eliminado na consolidação)|2|EQUIV
6|RESULTADO FINANCEIRO E TRIBUTOS SOBRE O LUCRO|1
61|RECEITAS FINANCEIRAS|2
6101|RECEITAS FINANCEIRAS|2
610101|RECEITAS FINANCEIRAS|2
610101001|Rendimento de aplicações financeiras|2|REC_FIN
610101002|Variação cambial ativa|2|REC_FIN
62|DESPESAS FINANCEIRAS|1
6201|DESPESAS FINANCEIRAS|1
620101|JUROS E ENCARGOS DE DÍVIDA|1
620101001|Juros - financiamento CAPEX (SAC)|1|DESP_FIN
620101002|Juros - capital de giro (PRICE)|1|DESP_FIN
620101004|Juros e encargos - desconto de duplicatas|1|DESP_FIN
620101005|Juros - ACC (deságio cambial)|1|DESP_FIN
620101003|Juros sobre passivo de arrendamento (IFRS 16)|1|DESP_FIN_DU
620102|OUTRAS DESPESAS FINANCEIRAS|1
620102001|IOF, tarifas bancárias e descontos concedidos|1|DESP_FIN
620102002|Variação cambial passiva|1|DESP_FIN
620102003|Deságio em cessão de recebíveis sem regresso (factoring)|1|DESP_FIN
63|TRIBUTOS SOBRE O LUCRO|1
6301|IRPJ E CSLL|1
630101|IRPJ E CSLL|1
630101001|IRPJ corrente|1|IR_CORR
630101002|CSLL corrente|1|IR_CORR
630101003|IRPJ diferido|1|IR_DIF
630101004|CSLL diferida|1|IR_DIF
"""

# Perfil: ZTIPO, ZGRBP, ZDFC, ZDREG, ZCOMP, ZDRES, ZEBITDA, ZIFRS16, ACCUST, ACITEM_ACCLVL
_B = lambda tipo, bp, dfc, ifrs="N": dict(ZTIPO=tipo, ZGRBP=bp, ZDFC=dfc, ZDREG="", ZCOMP="", ZDRES="",
                                         ZEBITDA="", ZIFRS16=ifrs, ACCUST="2", ACIT="2")
_R = lambda dreg, comp, dres, ebitda, ifrs="N", acit="2": dict(ZTIPO="Resultado", ZGRBP="", ZDFC="Resultado do período",
                                         ZDREG=dreg, ZCOMP=comp, ZDRES=dres, ZEBITDA=ebitda, ZIFRS16=ifrs,
                                         ACCUST="1", ACIT=acit)
OPGIRO = "Operacional - capital de giro"
NAOCX = "Operacional - ajuste não caixa"
PERFIS = {
    "CAIXA": _B("Ativo", "Caixa e equivalentes", "Caixa"),
    "AR": _B("Ativo", "Contas a receber", OPGIRO),
    "AR_CARTAO": _B("Ativo", "Contas a receber", OPGIRO),
    "AR_RED": _B("Ativo", "Contas a receber", NAOCX),
    "AR_IC": _B("Ativo", "Contas a receber", OPGIRO),
    "EST": _B("Ativo", "Estoques", OPGIRO),
    "EST_FRETE": _B("Ativo", "Estoques", OPGIRO),
    "EST_RED": _B("Ativo", "Estoques", NAOCX),
    "ADTO_EMP": _B("Ativo", "Outros ativos circulantes", OPGIRO),
    "TRIB_REC": _B("Ativo", "Tributos a recuperar", OPGIRO),
    "OUTROS_AC": _B("Ativo", "Outros ativos circulantes", OPGIRO),
    "RLP": _B("Ativo", "Realizável a longo prazo", OPGIRO),
    "INVEST": _B("Ativo", "Investimentos", "Investimento"),
    "IMOB": _B("Ativo", "Imobilizado", "Investimento"),
    "IMOB_RED": _B("Ativo", "Imobilizado", NAOCX),
    "DU": _B("Ativo", "Direito de uso", "Não caixa - IFRS 16", "S"),
    "DU_RED": _B("Ativo", "Direito de uso", NAOCX, "S"),
    "INTANG": _B("Ativo", "Intangível", "Investimento"),
    "INTANG_RED": _B("Ativo", "Intangível", NAOCX),
    "AP": _B("Passivo", "Fornecedores", OPGIRO),
    "AP_IC": _B("Passivo", "Fornecedores", OPGIRO),
    "DIV_CP": _B("Passivo", "Empréstimos e financiamentos CP", "Financiamento"),
    "DUP_DESC": _B("Passivo", "Empréstimos e financiamentos CP", "Financiamento"),
    "ACC": _B("Passivo", "Empréstimos e financiamentos CP", "Financiamento"),
    "IR_DIF_BP": _B("Ativo", "Tributos diferidos ativos", "Operacional - ajuste não caixa"),
    "IR_DIF_BP_P": _B("Passivo", "Tributos diferidos passivos", "Operacional - ajuste não caixa"),
    "DIV_LP": _B("Passivo", "Empréstimos e financiamentos LP", "Financiamento"),
    "ARR_CP": _B("Passivo", "Arrendamentos CP", "Financiamento", "S"),
    "ARR_LP": _B("Passivo", "Arrendamentos LP", "Financiamento", "S"),
    "TRAB": _B("Passivo", "Obrigações trabalhistas", OPGIRO),
    "TRAB_PROV": _B("Passivo", "Obrigações trabalhistas", OPGIRO),
    "TRIB_PAG": _B("Passivo", "Obrigações tributárias", OPGIRO),
    "OUTROS_PC": _B("Passivo", "Outros passivos circulantes", OPGIRO),
    "COMIS_PAG": _B("Passivo", "Outros passivos circulantes", OPGIRO),
    "DIVID": _B("Passivo", "Outros passivos circulantes", "Financiamento"),
    "PROV_LP": _B("Passivo", "Provisões de longo prazo", NAOCX),
    "CAPITAL": _B("PL", "Capital social", "Financiamento"),
    "RESERVA": _B("PL", "Reservas de lucros", "Resultado do período"),
    "LUCROS": _B("PL", "Lucros acumulados", "Resultado do período"),
    "REC": _R("01 Receita bruta", "Variável", "Receita líquida", "Operacional", acit="1"),
    "DED": _R("02 Deduções da receita", "Variável", "Receita líquida", "Operacional", acit="1"),
    "CPV_V": _R("03 Custo variável dos produtos", "Variável", "Custo dos produtos vendidos", "Operacional", acit="1"),
    "CPV_F": _R("05 Custos fixos de produção", "Fixo", "Custo dos produtos vendidos", "Operacional", acit="1"),
    "CPV_DA": _R("09 Depreciação e amortização", "Fixo", "Custo dos produtos vendidos", "D&A", acit="1"),
    "DV_V": _R("04 Despesas variáveis de venda", "Variável", "Despesas com vendas", "Operacional", acit="1"),
    "DV_FRETE": _R("04 Despesas variáveis de venda", "Variável", "Despesas com vendas", "Operacional", acit="1"),
    "DV_COMIS": _R("04 Despesas variáveis de venda", "Variável", "Despesas com vendas", "Operacional", acit="1"),
    "DV_F": _R("06 Despesas fixas comerciais", "Fixo", "Despesas com vendas", "Operacional"),
    "DV_DA": _R("09 Depreciação e amortização", "Fixo", "Despesas com vendas", "D&A"),
    "DA_F": _R("07 Despesas administrativas", "Fixo", "Despesas gerais e administrativas", "Operacional"),
    "DA_DA": _R("09 Depreciação e amortização", "Fixo", "Despesas gerais e administrativas", "D&A"),
    "DA_DU": _R("09 Depreciação e amortização", "Fixo", "Despesas gerais e administrativas", "D&A", ifrs="S"),
    "REC_IC": _R("01 Receita bruta", "Variável", "Receita líquida", "Operacional", acit="1"),
    "CPV_IC": _R("03 Custo variável dos produtos", "Variável", "Custo das mercadorias vendidas", "Operacional", acit="1"),
    "EQUIV": _R("08 Outras receitas e despesas operacionais", "Não se aplica", "Resultado de equivalência patrimonial", "Equivalência patrimonial"),
    "OUTR_OP": _R("08 Outras receitas e despesas operacionais", "Fixo", "Outras receitas (despesas) operacionais", "Operacional"),
    "OUTR_NR": _R("08 Outras receitas e despesas operacionais", "Fixo", "Outras receitas (despesas) operacionais", "Ajuste não recorrente"),
    "REC_FIN": _R("10 Resultado financeiro", "Não se aplica", "Receitas financeiras", "Financeiro"),
    "DESP_FIN": _R("10 Resultado financeiro", "Não se aplica", "Despesas financeiras", "Financeiro"),
    "DESP_FIN_DU": _R("10 Resultado financeiro", "Não se aplica", "Despesas financeiras", "Financeiro", ifrs="S"),
    "IR_CORR": _R("11 IR e CSLL", "Não se aplica", "IR e CSLL correntes", "IR e CSLL"),
    "IR_DIF": _R("11 IR e CSLL", "Não se aplica", "IR e CSLL diferidos", "IR e CSLL"),
}

LOGICA = {
    "CAIXA": "Saldo de caixa e bancos; movimentado pela SE5 (baixas de SE1/SE2).",
    "AR": "Débito na emissão da NF de saída (SF2/SE1); crédito na baixa (SE5).",
    "AR_CARTAO": "Venda à vista no cartão (taproom e e-commerce): título contra a adquirente, crédito em D+30; taxa em 510101003.",
    "AR_RED": "Redutora; constituída pela política de PECLD sobre o aging da SE1.",
    "AR_IC": "Vendas da Matriz/Filial para a subsidiária; eliminada na consolidação (ZIC).",
    "EST": "Entradas por SD1/SD3, saídas ao custo médio (Kardex); saldo mensal na SB9.",
    "EST_FRETE": "Compra FOB: frete pago pela empresa (CT-e vinculado à NF de entrada) e rateado no custo das MP. Compra CIF: frete embutido no preço do fornecedor, sem conta própria.",
    "EST_RED": "Redutora; perdas estimadas por validade e obsolescência.",
    "ADTO_EMP": "Débito no pagamento antecipado ao empregado; compensado (crédito) no fechamento da folha, das férias ou da 2ª parcela do 13º.",
    "TRIB_REC": "Créditos tributários das entradas (SD1/SFT) e antecipações.",
    "OUTROS_AC": "Adiantamentos e despesas pagas antes da competência.",
    "RLP": "Valores com realização acima de 12 meses.",
    "INVEST": "Equivalência patrimonial na controladora; eliminada na consolidação (ZIC).",
    "IMOB": "Custo de aquisição dos bens (SN1/SN3); adições via CAPEX (ZCX).",
    "IMOB_RED": "Redutora; depreciação mensal calculada na SN4.",
    "DU": "Reconhecimento inicial do arrendamento (ZAR), valor presente das parcelas.",
    "DU_RED": "Redutora; amortização linear pelo prazo do contrato (ZAC).",
    "INTANG": "Softwares e marcas adquiridos.",
    "INTANG_RED": "Redutora; amortização linear pela vida útil.",
    "AP": "Crédito na NF de entrada (SF1/SE2); débito no pagamento (SE5).",
    "AP_IC": "Compras da subsidiária junto à Matriz; eliminada na consolidação (ZIC).",
    "DIV_CP": "Parcelas com vencimento em até 12 meses (ZDP); juros por competência.",
    "DUP_DESC": "Desconto com regresso (CPC 48): o título continua em Clientes e o banco vira credor; baixa quando o cliente paga o banco; encargos apropriados por competência em 620101004.",
    "ACC": "Antecipação de câmbio de exportação: principal em USD (variação cambial em 620102002/610101002); liquidado com a entrega das divisas do embarque; juros em 620101005.",
    "IR_DIF_BP_P": "Diferenças temporárias tributáveis (ex.: depreciação fiscal acelerada) x alíquota; contrapartida em IRPJ e CSLL diferidos (63).",
    "IR_DIF_BP": "Diferenças temporárias (provisões, PECLD, IFRS 16) x alíquota; contrapartida em IRPJ e CSLL diferidos no resultado (63).",
    "DIV_LP": "Parcelas acima de 12 meses (ZDP); transferência mensal para o CP.",
    "ARR_CP": "Parcelas do arrendamento em até 12 meses (ZAC).",
    "ARR_LP": "Parcelas do arrendamento acima de 12 meses (ZAC).",
    "TRAB": "Folha e encargos por competência; baixa no pagamento.",
    "TRAB_PROV": "Provisão mensal por competência (1/12 por mês); baixada no pagamento das férias ou do 13º, compensando os adiantamentos.",
    "TRIB_PAG": "Apuração mensal (ZAP/SFT); baixa no recolhimento.",
    "OUTROS_PC": "Obrigações operacionais diversas.",
    "COMIS_PAG": "Crédito no faturamento (competência, SE3); débito no pagamento ao vendedor após o recebimento do cliente (A3_ALBAIXA = 100%).",
    "DIVID": "Dividendos declarados e não pagos; saída de caixa em financiamento.",
    "PROV_LP": "Provisões com saída provável acima de 12 meses.",
    "CAPITAL": "Capital subscrito e integralizado pelos sócios.",
    "RESERVA": "Destinação do lucro (reserva legal de 5% e retenção).",
    "LUCROS": "Recebe o resultado do exercício no encerramento.",
    "REC": "Receita bruta da NF de saída (SD2); item = produto (CTD), classe = canal (CTH).",
    "DED": "Tributos e devoluções sobre a receita (SD2/SFT); mesmo item e classe da venda.",
    "CPV_V": "Consumo ao custo médio, variável com o volume; item = produto, classe = canal.",
    "CPV_F": "Custo fixo da fábrica: absorvido no CPV societário; despesa do período no gerencial.",
    "CPV_DA": "Depreciação da fábrica: no CPV societário; na linha de D&A no gerencial.",
    "DV_V": "Varia com o volume vendido; leva item (produto) e classe (canal) — D31.",
    "DV_FRETE": "Venda CIF (F2_TPFRETE = C): empresa paga o frete, despesa variável. Venda FOB (F2_TPFRETE = F): cliente retira ou paga, sem lançamento nesta conta.",
    "DV_COMIS": "Reconhecida no faturamento, junto com a receita; paga após o recebimento (Lei 4.886/65, art. 32). Sem comissão no e-commerce.",
    "DV_F": "Estrutura comercial fixa.",
    "DV_DA": "Depreciação dos ativos em comodato com clientes.",
    "DA_F": "Estrutura administrativa fixa.",
    "DA_DA": "Depreciação e amortização dos ativos administrativos.",
    "DA_DU": "Amortização do direito de uso; fora do EBITDA (IFRS 16).",
    "REC_IC": "Venda da Matriz/Filial para a subsidiária comercial; eliminada com o CMV da subsidiária na consolidação (ZIC).",
    "CPV_IC": "CMV da subsidiária (comercial, não fabrica): custo da cerveja comprada da Matriz e da Filial e revendida. Na consolidação, eliminado contra a venda intercompany e o lucro não realizado no estoque (ZIC); fica só o CPV de produção.",
    "EQUIV": "Resultado da subsidiária na controladora (CPC 18); eliminado na consolidação; fora do EBITDA.",
    "OUTR_OP": "Perdas com clientes; recorrente, fica no EBITDA.",
    "OUTR_NR": "Não recorrente; excluída do EBITDA ajustado.",
    "REC_FIN": "Rendimentos e variação cambial ativa.",
    "DESP_FIN": "Juros (SAC e PRICE), encargos e variação cambial passiva.",
    "DESP_FIN_DU": "Juros do passivo de arrendamento (IFRS 16).",
    "IR_CORR": "IRPJ e CSLL do período (lucro real).",
    "IR_DIF": "Efeito de diferenças temporárias; contrapartida nas contas de tributos diferidos do BP (120102 e 220401).",
}


for _k, _p in PERFIS.items():
    _p["ZBPGER"] = _p["ZGRBP"]
PERFIS["DUP_DESC"]["ZBPGER"] = "Contas a receber (líquido de duplicatas descontadas)"
for _k in ("AR", "AR_RED", "AR_IC", "AR_CARTAO"):
    PERFIS[_k]["ZBPGER"] = "Contas a receber (líquido de duplicatas descontadas)"


def carregar():
    linhas = []
    for l in CONTAS.strip().splitlines():
        p = l.split("|")
        linhas.append(dict(conta=p[0], desc=p[1], normal=p[2], perfil=p[3] if len(p) > 3 else ""))
    return linhas
