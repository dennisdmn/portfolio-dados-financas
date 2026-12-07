# Gerador da SB1 (produtos) — Etapa 2, padrão do gera_zge.py
# uso: python3 gera_sb1.py CT1_plano_contas_v1.2.xlsx saida.xlsx revisao
import sys, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

CT1_IN, OUT, REV = sys.argv[1], sys.argv[2], sys.argv[3]
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10, color="000000")
VERDE = Font(name=F, size=10, color="008000"); NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC")
FINA = PatternFill("solid", fgColor="F2F2F2"); FSIN = PatternFill("solid", fgColor="DDEBF7")
BORDA = Border(bottom=Side(style="thin", color="BFBFBF"))
WR = Alignment(wrap_text=True, vertical="top")
wb = Workbook(); wb.calculation.fullCalcOnLoad = True

def cab(ws, row, nomes, larg=None, notas=None):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if larg: ws.column_dimensions[L(i)].width = larg[i - 1]
        txt = (notas or {}).get(n); assert txt, (ws.title, n)
        cm = Comment(txt, "Modelo"); cm.width, cm.height = 320, 120; c.comment = cm

def put(ws, r, c, v, font=PRETO, fmt=None, fill=None):
    x = ws.cell(row=r, column=c, value=v); x.font = font
    if fmt: x.number_format = fmt
    if fill: x.fill = fill
    return x

D = datetime.date
AMB, CPS, ESP = "0101;0102", "0101", "0201"
# ---------------- dados (entrada) ----------------
# PA: código, descrição, grupo, UM, conv (L por UM), estilo, formato, estab., validade (dias), lançamento
PA = [
 ("PA0001", "CERVEJA LUPULARIA PILSEN LATA 350ML CX 12", "PA01", "CX", 4.2, "Pilsen", "Lata 350 ml", AMB, 180, D(2018, 3, 1)),
 ("PA0002", "CERVEJA LUPULARIA PILSEN LATA 473ML CX 12", "PA01", "CX", 5.676, "Pilsen", "Lata 473 ml", AMB, 180, D(2018, 3, 1)),
 ("PA0003", "CERVEJA LUPULARIA PILSEN LONG NECK 355ML CX 24", "PA02", "CX", 8.52, "Pilsen", "Long neck 355 ml", CPS, 180, D(2018, 3, 1)),
 ("PA0004", "CHOPE LUPULARIA PILSEN BARRIL 30L", "PA03", "UN", 30, "Pilsen", "Barril 30 L", CPS, 30, D(2018, 3, 1)),
 ("PA0005", "CHOPE LUPULARIA PILSEN BARRIL 50L", "PA03", "UN", 50, "Pilsen", "Barril 50 L", CPS, 30, D(2018, 3, 1)),
 ("PA0006", "CERVEJA LUPULARIA PURO MALTE LATA 350ML CX 12", "PA01", "CX", 4.2, "Puro Malte", "Lata 350 ml", AMB, 180, D(2018, 3, 1)),
 ("PA0007", "CERVEJA LUPULARIA PURO MALTE LATA 473ML CX 12", "PA01", "CX", 5.676, "Puro Malte", "Lata 473 ml", AMB, 180, D(2018, 3, 1)),
 ("PA0008", "CERVEJA LUPULARIA PURO MALTE LONG NECK 355ML CX 24", "PA02", "CX", 8.52, "Puro Malte", "Long neck 355 ml", CPS, 180, D(2018, 3, 1)),
 ("PA0009", "CHOPE LUPULARIA PURO MALTE BARRIL 30L", "PA03", "UN", 30, "Puro Malte", "Barril 30 L", CPS, 30, D(2018, 3, 1)),
 ("PA0010", "CERVEJA LUPULARIA IPA LATA 473ML CX 12", "PA01", "CX", 5.676, "IPA", "Lata 473 ml", CPS, 120, D(2025, 3, 3)),
 ("PA0011", "CERVEJA LUPULARIA IPA LONG NECK 355ML CX 24", "PA02", "CX", 8.52, "IPA", "Long neck 355 ml", CPS, 120, D(2019, 6, 3)),
 ("PA0012", "CHOPE LUPULARIA IPA BARRIL 30L", "PA03", "UN", 30, "IPA", "Barril 30 L", CPS, 30, D(2019, 6, 3)),
 ("PA0013", "CERVEJA LUPULARIA WEISS LONG NECK 355ML CX 24", "PA02", "CX", 8.52, "Weiss", "Long neck 355 ml", CPS, 120, D(2020, 9, 1)),
 ("PA0014", "CHOPE LUPULARIA WEISS BARRIL 30L", "PA03", "UN", 30, "Weiss", "Barril 30 L", CPS, 30, D(2020, 9, 1)),
]
CEST = {"Lata 350 ml": "0302103", "Lata 473 ml": "0302103", "Long neck 355 ml": "0302101", "Barril 30 L": "0302300", "Barril 50 L": "0302300"}
PI_ = [("PI0001", "CERVEJA PILSEN MATURADA A GRANEL", "Pilsen", AMB, D(2018, 3, 1)),
       ("PI0002", "CERVEJA PURO MALTE MATURADA A GRANEL", "Puro Malte", AMB, D(2018, 3, 1)),
       ("PI0003", "CERVEJA IPA MATURADA A GRANEL", "IPA", CPS, D(2019, 6, 3)),
       ("PI0004", "CERVEJA WEISS MATURADA A GRANEL", "Weiss", CPS, D(2020, 9, 1))]
# MP: código, descrição, grupo, UM, NCM, origem, estab., rastro, validade
MP = [
 ("MP0001", "MALTE PILSEN", "MP01", "KG", "11071010", "0", AMB, "L", 365),
 ("MP0002", "MALTE MUNIQUE", "MP01", "KG", "11071010", "2", AMB, "L", 365),
 ("MP0003", "MALTE DE TRIGO", "MP01", "KG", "11071010", "2", CPS, "L", 365),
 ("MP0004", "MALTE CARAMELO", "MP01", "KG", "11072020", "2", CPS, "L", 365),
 ("MP0005", "LUPULO SAAZ PELLET", "MP02", "KG", "12102010", "2", AMB, "L", 730),
 ("MP0006", "LUPULO CASCADE PELLET", "MP02", "KG", "12102010", "2", CPS, "L", 730),
 ("MP0007", "LUPULO MAGNUM PELLET (AMARGOR)", "MP02", "KG", "12102010", "2", AMB, "L", 730),
 ("MP0008", "LEVEDURA LAGER SECA", "MP03", "KG", "21021000", "2", AMB, "L", 730),
 ("MP0009", "LEVEDURA ALE SECA", "MP03", "KG", "21021000", "2", CPS, "L", 730),
 ("MP0010", "LEVEDURA WEISS SECA", "MP03", "KG", "21021000", "2", CPS, "L", 730),
 ("MP0011", "AGUA CERVEJEIRA TRATADA (ETA PROPRIA)", "MP04", "L", "22019000", "0", AMB, "N", 0),
 ("MP0012", "GRITZ DE MILHO (ADJUNTO)", "MP04", "KG", "11031300", "0", AMB, "L", 180),
 ("MP0013", "CLARIFICANTE DE MOSTO (CARRAGENA)", "MP04", "KG", "13023919", "2", AMB, "L", 730),
 ("MP0014", "SILICA GEL ESTABILIZANTE", "MP04", "KG", "28112210", "2", AMB, "L", 730),
 ("MP0015", "CLORETO DE CALCIO (AJUSTE DA AGUA)", "MP04", "KG", "28272010", "0", AMB, "L", 730),
]
# EM: código, descrição, grupo, UM, NCM, estab., lançamento
EM = [
 ("EM0001", "LATA ALUMINIO 350ML IMPRESSA PILSEN", "EM01", "UN", "76129012", AMB, D(2018, 3, 1)),
 ("EM0002", "LATA ALUMINIO 350ML IMPRESSA PURO MALTE", "EM01", "UN", "76129012", AMB, D(2018, 3, 1)),
 ("EM0003", "LATA ALUMINIO 473ML IMPRESSA PILSEN", "EM01", "UN", "76129012", AMB, D(2018, 3, 1)),
 ("EM0004", "LATA ALUMINIO 473ML IMPRESSA PURO MALTE", "EM01", "UN", "76129012", AMB, D(2018, 3, 1)),
 ("EM0005", "LATA ALUMINIO 473ML IMPRESSA IPA", "EM01", "UN", "76129012", CPS, D(2025, 3, 3)),
 ("EM0006", "TAMPA DE LATA ALUMINIO 202", "EM01", "UN", "83099000", AMB, D(2018, 3, 1)),
 ("EM0007", "GARRAFA LONG NECK 355ML AMBAR", "EM02", "UN", "70109021", CPS, D(2018, 3, 1)),
 ("EM0008", "TAMPA METALICA COROA 26MM", "EM02", "UN", "83091000", CPS, D(2018, 3, 1)),
 ("EM0009", "ROTULO LONG NECK PILSEN", "EM03", "UN", "48211000", CPS, D(2018, 3, 1)),
 ("EM0010", "ROTULO LONG NECK PURO MALTE", "EM03", "UN", "48211000", CPS, D(2018, 3, 1)),
 ("EM0011", "ROTULO LONG NECK IPA", "EM03", "UN", "48211000", CPS, D(2019, 6, 3)),
 ("EM0012", "ROTULO LONG NECK WEISS", "EM03", "UN", "48211000", CPS, D(2020, 9, 1)),
 ("EM0013", "CAIXA PAPELAO 12 LATAS 350ML", "EM04", "UN", "48191000", AMB, D(2018, 3, 1)),
 ("EM0014", "CAIXA PAPELAO 12 LATAS 473ML", "EM04", "UN", "48191000", AMB, D(2018, 3, 1)),
 ("EM0015", "CAIXA PAPELAO 24 LONG NECK", "EM04", "UN", "48191000", CPS, D(2018, 3, 1)),
 ("EM0016", "FILME STRETCH PARA PALETIZACAO", "EM04", "KG", "39201099", AMB, D(2018, 3, 1)),
]
ME_FORA = {"PA0005"}  # barril 50 L não vai para a revenda
INI_SUB = D(2022, 4, 1)

ESTILOS = ["Pilsen", "Puro Malte", "IPA", "Weiss", "Não se aplica"]
FORMAS = ["Lata 350 ml", "Lata 473 ml", "Long neck 355 ml", "Barril 30 L", "Barril 50 L", "Granel", "Não se aplica"]
GRUPOS = [  # grupo, descrição, tipo, conta padrão
 ("PA01", "Cerveja em lata", "PA", "110303001"), ("PA02", "Cerveja long neck", "PA", "110303001"),
 ("PA03", "Chope em barril", "PA", "110303001"), ("PI01", "Cerveja maturada a granel", "PI", "110302001"),
 ("MP01", "Maltes", "MP", "110301001"), ("MP02", "Lúpulos", "MP", "110301002"), ("MP03", "Leveduras", "MP", "110301003"),
 ("MP04", "Água, adjuntos e aditivos", "MP", "110301006"),
 ("EM01", "Latas e tampas", "EM", "110301004"), ("EM02", "Garrafas e tampas", "EM", "110301004"),
 ("EM03", "Rótulos", "EM", "110301004"), ("EM04", "Caixas e filmes", "EM", "110301004"),
 ("ME01", "Cerveja em lata - revenda", "ME", "110303002"), ("ME02", "Cerveja long neck - revenda", "ME", "110303002"),
 ("ME03", "Chope em barril - revenda", "ME", "110303002")]
ARMZ = [("01", "Matérias-primas e insumos", "MP"), ("02", "Embalagens", "EM"), ("03", "Produção em processo (granel)", "PI"),
        ("04", "Produto acabado (fábricas)", "PA"), ("05", "Mercadoria para revenda (CD da subsidiária)", "ME")]
TIPO_ARM = {"MP": "01", "EM": "02", "PI": "03", "PA": "04", "ME": "05"}
GRTRIB = [("BEB", "Cerveja e chope de fabricação própria (PA e PI)", "Empresa 01, Lucro Real. IPI pela TIPI do NCM; ICMS-ST em SP com a fábrica como substituta; PIS/COFINS não cumulativo (regime de bebidas frias da Lei 13.097/2015, a verificar). IBS e CBS pelo perfil B1_ZPERF no Configurador de Tributos; Imposto Seletivo a partir de 2027."),
          ("INS", "Insumo de produção (MP)", "Crédito de ICMS, IPI, PIS e COFINS na entrada (Lucro Real, não cumulativo). Lúpulo, levedura e parte dos maltes importados via mercado interno (origem 2)."),
          ("EMB", "Embalagem (EM)", "Crédito como insumo, igual ao grupo INS. Lata e caixa entram no custo do PA pela estrutura (SG1)."),
          ("REV", "Mercadoria para revenda (ME, empresa 02)", "Empresa 02, Lucro Presumido: PIS/COFINS cumulativo; ICMS-ST retido na compra da Matriz/Filial (sem débito na revenda). Equiparação a industrial para IPI do atacadista interdependente: a verificar.")]
NCMS = [  # NCM, descrição, IPI %, CEST exigido, status
 ("22030000", "Cervejas de malte (inclui chope)", 0.039, "S", "Fonte secundária (tabelasfiscais.com.br, TIPI vigente desde 01/08/2022). Conferir na TIPI."),
 ("11071010", "Malte não torrado, inteiro", None, "N", "Não verificado"),
 ("11072020", "Malte torrado, inteiro", None, "N", "Não verificado"),
 ("12102010", "Lúpulo triturado, moído ou em pellets", None, "N", "Não verificado"),
 ("21021000", "Leveduras vivas", None, "N", "Não verificado"),
 ("22019000", "Outras águas", None, "N", "Não verificado"),
 ("11031300", "Grumos e sêmolas de milho", None, "N", "Não verificado"),
 ("13023919", "Mucilagens e espessantes (carragena)", None, "N", "Não verificado"),
 ("28112210", "Dióxido de silício (sílica gel)", None, "N", "Não verificado"),
 ("28272010", "Cloreto de cálcio", None, "N", "Não verificado"),
 ("76129012", "Recipientes de alumínio para bebidas (latas)", None, "N", "Não verificado"),
 ("83099000", "Tampas e acessórios metálicos para embalagem (tampa de lata)", None, "N", "Não verificado"),
 ("70109021", "Garrafas de vidro", None, "N", "Não verificado"),
 ("83091000", "Cápsulas de coroa", None, "N", "Não verificado"),
 ("48211000", "Etiquetas de papel impressas (rótulos)", None, "N", "Não verificado"),
 ("48191000", "Caixas de papelão ondulado", None, "N", "Não verificado"),
 ("39201099", "Filmes de polietileno", None, "N", "Não verificado")]
PERFIS = [("P001", "Cerveja e chope de fabricação própria (PA e PI)", "PA;PI", "Tributação integral de IBS e CBS (cClassTrib a definir no Configurador, a verificar). Sujeito ao Imposto Seletivo a partir de 2027 (tributo próprio)."),
          ("P002", "Insumos de produção (MP)", "MP", "Tributação integral com crédito amplo de IBS e CBS na aquisição (não cumulatividade plena)."),
          ("P003", "Embalagens (EM)", "EM", "Tributação integral com crédito amplo de IBS e CBS na aquisição."),
          ("P004", "Cerveja para revenda na subsidiária (ME)", "ME", "Tributação integral de IBS e CBS na revenda, com crédito da compra intercompany. IS incide uma vez, na saída do fabricante (a verificar).")]
PERF_TIPO = {"PA": "P001", "PI": "P001", "MP": "P002", "EM": "P003", "ME": "P004"}
TRANSICAO = [  # ano, CBS, IBS, ICMS, PIS/COFINS, IPI, IS, status
 (2026, 0.009, 0.001, "100%", "Vigentes", "Vigente", "Não incide", "LC 214/2025: ano de teste (0,9% CBS + 0,1% IBS, compensáveis). Conferir."),
 (2027, None, 0.001, "100%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025: CBS cheia; IBS de teste. Alíquota de referência da CBS não fixada."),
 (2028, None, 0.001, "100%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025. Conferir."),
 (2029, None, "10% da referência", "90%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025. Conferir."),
 (2030, None, "20% da referência", "80%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025. Conferir."),
 (2031, None, "30% da referência", "70%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025. Conferir."),
 (2032, None, "40% da referência", "60%", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025. Conferir."),
 (2033, None, "100% da referência", "Extinto", "Extintos", "Zero (exceto ZFM)", "Incide (alíquota a definir)", "LC 214/2025: regime único. Conferir.")]
CONTA_PROP = []  # 110301006 entrou na CT1 v1.2 (D53)

# linhas da SB1: dict por coluna
ROWS = []
def add(**k): ROWS.append(k)
for (c, d, g, um, conv, est, fo, emp, val, lan) in PA:
    add(B=c, C=d, D="PA", E=g, F=um, G="L", H=conv, I="M", J="04", K="22030000", L=CEST[fo], M="0", N="BEB",
        P="L", Q=val, R="110303001", S="2", T=emp, U=None, V=est, W=fo, X=lan,
        Y="Venda pela Matriz (0101) ou Filial (0102); vira ME na subsidiária." if c not in ME_FORA else "Barril 50 L: só venda direta das fábricas (eventos); fora da revenda.")
for (c, d, est, emp, lan) in PI_:
    add(B=c, C=d, D="PI", E="PI01", F="L", G=None, H=None, I=None, J="03", K="22030000", L=None, M="0", N="BEB",
        P="L", Q=30, R="110302001", S="2", T=emp, U=None, V=est, W="Granel", X=lan,
        Y="Saída da maturação e entrada do envase/embarrilamento. Estrutura (SG1) e ordens de produção (SC2) apontam aqui.")
for (c, d, g, um, ncm, ori, emp, ras, val) in MP:
    add(B=c, C=d, D="MP", E=g, F=um, G=None, H=None, I=None, J="01", K=ncm, L=None, M=ori, N="INS",
        P=ras, Q=val, R=dict((x[0], x[3]) for x in GRUPOS)[g], S="2", T=emp, U=None, V="Não se aplica", W="Não se aplica",
        X=D(2018, 3, 1), Y="Consumida na brassagem (SD3) pela estrutura (SG1)." if c != "MP0011" else "Produzida na ETA própria; custo de captação e tratamento na conta 410201002. Sem lote.")
for (c, d, g, um, ncm, emp, lan) in EM:
    add(B=c, C=d, D="EM", E=g, F=um, G=None, H=None, I=None, J="02", K=ncm, L=None, M="0", N="EMB",
        P="N", Q=0, R="110301004", S="2", T=emp, U=None, V="Não se aplica", W="Não se aplica", X=lan,
        Y="Consumida no envase pela estrutura (SG1).")
GN = {"PA01": "ME01", "PA02": "ME02", "PA03": "ME03"}
for (c, d, g, um, conv, est, fo, emp, val, lan) in PA:
    if c in ME_FORA: continue
    add(B="ME" + c[2:], C=d + " REV", D="ME", E=GN[g], F=um, G="L", H=conv, I="M", J="05", K="22030000", L=CEST[fo], M="0",
        N="REV", P="L", Q=val, R="110303002", S="2", T=ESP, U=c, V=est, W=fo, X=max(lan, INI_SUB),
        Y="Comprada da Matriz ou da Filial (intercompany, eliminada na consolidação) e revendida na Grande São Paulo.")

# ---------------- CT1 de referência ----------------
src = load_workbook(CT1_IN)["CT1"]
CTR = []
for row in src.iter_rows(min_row=2, values_only=True):
    c = str(row[1] or "")
    if c.startswith("1103"): CTR.append((c, row[2], "2" if len(c) == 9 else "1"))

# ---------------- LEIAME ----------------
ws = wb.active; ws.title = "LEIAME"
txt = [(f"SB1 — Produtos | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV} (aprovada pelo Dennis em 07/12/2026)", TIT),
 ("Reforma tributária na linha do Protheus: perfil de produto B1_ZPERF (liga ao Configurador de Tributos) e cronograma 2026–2033 em Premissas. Conta 110301006 e 110303001 renomeada vêm da CT1 v1.2.", NEG),
 ("Dados 100% fictícios (marca, rótulos e receitas inventados). Nomes de campos do Protheus; campos B1_Z* são customizados do modelo.", PRETO),
 ("", PRETO), ("Abas", NEG),
 ("SB1 — cadastro: uma linha por produto (PA, PI, MP, EM, ME). Colunas de controle à direita alimentam a aba Checagens.", PRETO),
 ("Premissas — grupos (SBM), armazéns, NCM, grupos tributários, perfis de produto (IBS/CBS), transição da reforma 2026–2033 (com status de verificação), conta proposta para a CT1 v1.2 e estabelecimentos (cópia da SM0 v1).", PRETO),
 ("CT1_ref — cópia das contas de estoque (1103) da CT1 v1.2 só para checagem de FK. Relação oficial SB1 × CT1 na silver (Etapa 5) e no Power BI (Etapa 6), conforme D45.", PRETO),
 ("Dicionario — campos, tipo, origem e uso.", PRETO), ("Dominios — valores permitidos (listas de validação).", PRETO),
 ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO), ("Decisoes — decisões propostas (coluna F para o seu comentário).", PRETO),
 ("", PRETO), ("Legenda de cores", NEG),
 ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
 ("Fonte preta = fórmula | linhas com fundo azul-claro = mercadoria para revenda (ME, empresa 02)", PRETO), ("Fonte verde = vínculo com outra aba", VERDE), ("", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Catálogo: 4 estilos (Pilsen, Puro Malte, IPA, Weiss) em 14 SKUs de produto acabado; 4 cervejas a granel (PI); 15 matérias-primas; 16 embalagens; 13 SKUs de revenda na subsidiária, cada um ligado ao SKU-mãe (B1_ZSKUMA).", PRETO),
 ("Produção só em 0101 e 0102 (Ribeirão Preto: Pilsen e Puro Malte em lata); revenda (ME) só em 0201. Barril é vasilhame retornável (ativo), não produto.", PRETO),
 ("Testado x premissa: só a NCM e o IPI da cerveja têm fonte (secundária). Demais NCM e alíquotas estão marcadas 'Não verificado' em Premissas.", PRETO),
 ("Uso a jusante: SG1 (estrutura), SC2/SD3 (produção), SD1/SD2 (notas), SB2/SB9 (estoque), ZCU (custo), CTD (item contábil = produto, D25), ZDR (drivers).", PRETO),
 ("Fórmulas em INDEX/CORRESP (sem PROCX): calculam no Excel 365 e em versões anteriores.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=15, column=1).fill = FAMA; ws.column_dimensions["A"].width = 150

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas da SB1"; wp["A1"].font = TIT
# Grupos (linhas 3..)
wp["A2"] = "Grupos de produto (SBM)"; wp["A2"].font = NEG
cab(wp, 3, ["BM_GRUPO", "BM_DESC", "Tipo (B1_TIPO)", "Conta de estoque padrão"], [12, 44, 14, 22], {
 "BM_GRUPO": "Código do grupo (tabela SBM do Protheus). As 2 primeiras letras repetem o tipo do produto.",
 "BM_DESC": "Descrição do grupo.",
 "Tipo (B1_TIPO)": "Único tipo de produto aceito no grupo. Checagem 4.",
 "Conta de estoque padrão": "Conta analítica da CT1 que recebe o estoque do grupo (B1_CONTA). Editável. Checagem 5."})
g0 = 4
for r, (a, b, c, d) in enumerate(GRUPOS, g0):
    put(wp, r, 1, a, AZUL, "@"); put(wp, r, 2, b, AZUL); put(wp, r, 3, c, AZUL, "@"); put(wp, r, 4, d, AZUL, "@", FAMA)
g1 = g0 + len(GRUPOS) - 1
GR = lambda c: f"Premissas!${c}${g0}:${c}${g1}"
# Armazéns
a0h = g1 + 2; wp.cell(row=a0h, column=1, value="Armazéns (B1_LOCPAD; cadastro NNR fica para depois)").font = NEG
cab(wp, a0h + 1, ["Armazém", "Descrição", "Tipo aceito"], None, {
 "Armazém": "Código do armazém (NNR_CODIGO, 2 dígitos).", "Descrição": "Uso do armazém.",
 "Tipo aceito": "Tipo de produto que pode ter este armazém como padrão. Checagem 6."})
a0 = a0h + 2
for r, (a, b, c) in enumerate(ARMZ, a0):
    put(wp, r, 1, a, AZUL, "@"); put(wp, r, 2, b, AZUL); put(wp, r, 3, c, AZUL, "@")
a1 = a0 + len(ARMZ) - 1
AR = lambda c: f"Premissas!${c}${a0}:${c}${a1}"
# NCM
n0h = a1 + 2; wp.cell(row=n0h, column=1, value="NCM e IPI (B1_POSIPI → B1_IPI)").font = NEG
cab(wp, n0h + 1, ["NCM", "Descrição", "IPI (%)", "CEST exigido", "Status da verificação"], None, {
 "NCM": "Código NCM de 8 dígitos (B1_POSIPI).", "Descrição": "Descrição resumida da posição.",
 "IPI (%)": "Alíquota de IPI da TIPI. Vazio = não verificada (a fórmula B1_IPI fica vazia e a Checagem 15 dá ALERTA). Editável.",
 "CEST exigido": "S = produto vendido sob ICMS-ST exige CEST (B1_CEST) quando é PA ou ME. Checagem 11.",
 "Status da verificação": "Fonte do dado. 'Não verificado' = premissa do modelo, conferir na TIPI antes de usar em dado real."})
n0 = n0h + 2
for r, (a, b, c, d, e) in enumerate(NCMS, n0):
    put(wp, r, 1, a, AZUL, "@"); put(wp, r, 2, b, AZUL); put(wp, r, 3, c, AZUL, "0.0%", FAMA)
    put(wp, r, 4, d, AZUL, "@"); put(wp, r, 5, e, AZUL)
n1 = n0 + len(NCMS) - 1
NC = lambda c: f"Premissas!${c}${n0}:${c}${n1}"
# Grupos tributários
t0h = n1 + 2; wp.cell(row=t0h, column=1, value="Grupos tributários (B1_GRTRIB)").font = NEG
cab(wp, t0h + 1, ["Grupo", "Descrição", "Tratamento"], None, {
 "Grupo": "Código do grupo tributário (B1_GRTRIB). As regras de cálculo ficam nas exceções fiscais (SF7) e TES (SF4), fora desta etapa.",
 "Descrição": "A que produtos se aplica.", "Tratamento": "Resumo do tratamento tributário (premissa; itens 'a verificar' não foram conferidos na legislação)."})
t0 = t0h + 2
for r, (a, b, c) in enumerate(GRTRIB, t0):
    put(wp, r, 1, a, AZUL, "@"); put(wp, r, 2, b, AZUL); put(wp, r, 3, c, AZUL).alignment = WR
t1 = t0 + len(GRTRIB) - 1
# Perfis de produto (Configurador de Tributos)
f0h = t1 + 2; wp.cell(row=f0h, column=1, value="Perfis de produto (B1_ZPERF → Configurador de Tributos: IBS e CBS)").font = NEG
cab(wp, f0h + 1, ["Perfil", "Descrição", "Tipos aceitos", "Regra no Configurador (fora da SB1)"], None, {
 "Perfil": "Código do perfil de produto (B1_ZPERF). No Protheus, o Configurador de Tributos agrupa os produtos em perfis e liga cada perfil às regras de IBS/CBS e ao cClassTrib.",
 "Descrição": "Que produtos o perfil reúne.",
 "Tipos aceitos": "Tipos de produto (B1_TIPO) que podem usar o perfil. Checagem 19.",
 "Regra no Configurador (fora da SB1)": "O que o Configurador aplica ao perfil. cClassTrib e alíquotas não ficam no cadastro do produto. Itens 'a verificar' não foram conferidos na documentação TOTVS."})
pf0 = f0h + 2
for r, (a, b, c, d) in enumerate(PERFIS, pf0):
    put(wp, r, 1, a, AZUL, "@"); put(wp, r, 2, b, AZUL); put(wp, r, 3, c, AZUL, "@"); put(wp, r, 4, d, AZUL).alignment = WR
pf1 = pf0 + len(PERFIS) - 1
PF = lambda c: f"Premissas!${c}${pf0}:${c}${pf1}"
# Transição da reforma
x0h = pf1 + 2; wp.cell(row=x0h, column=1, value="Transição da reforma tributária do consumo (LC 214/2025) — premissa para cenários, fora da SB1").font = NEG
cab(wp, x0h + 1, ["Ano", "CBS", "IBS", "ICMS (fração da alíquota atual)", "PIS/COFINS", "IPI", "Imposto Seletivo (cerveja)", "Status da verificação"], None, {
 "Ano": "Ano-calendário.",
 "CBS": "Alíquota da CBS (federal). Em 2026 é alíquota de teste. De 2027 em diante a alíquota de referência ainda será fixada pelo Senado: célula vazia até lá.",
 "IBS": "Alíquota do IBS (estadual + municipal). De 2029 a 2032 cresce em frações da alíquota de referência (não fixada: célula de texto).",
 "ICMS (fração da alíquota atual)": "Parte do ICMS que ainda vigora: 100% até 2028, 90% em 2029, 80% em 2030, 70% em 2031, 60% em 2032, extinto em 2033.",
 "PIS/COFINS": "Vigente até 2026; extintos a partir de 2027 (substituídos pela CBS).",
 "IPI": "Vigente até 2026; alíquota zero a partir de 2027, exceto produtos com industrialização na Zona Franca de Manaus.",
 "Imposto Seletivo (cerveja)": "Imposto Seletivo sobre bebidas alcoólicas, a partir de 2027. Alíquotas dependem de lei ordinária: não verificadas. No Protheus é tributo próprio, fora do Configurador de IBS/CBS.",
 "Status da verificação": "Fonte do dado. Cronograma pela LC 214/2025; alíquotas sem fonte ficam vazias."})
x0 = x0h + 2
for r, row in enumerate(TRANSICAO, x0):
    for c, v in enumerate(row, 1):
        x = put(wp, r, c, v, AZUL, "0.0%" if isinstance(v, float) else None, FAMA if c in (2, 3, 7) else None)
x1 = x0 + len(TRANSICAO) - 1
put(wp, x1 + 1, 1, "Obrigatoriedade no Protheus: grupo de IBS/CBS na NF-e e NFC-e do regime regular a partir de 03/08/2026 (TOTVS Central de Atendimento e ERPWorks; fonte secundária, conferir na nota técnica vigente).", PRETO)
# Conta proposta
c0h = x1 + 3; wp.cell(row=c0h, column=1, value="Contas propostas para a próxima versão da CT1 (vazio na v1: a 110301006 entrou na CT1 v1.2)").font = NEG
cab(wp, c0h + 1, ["Conta", "Descrição", "Superior", "Motivo"], None, {
 "Conta": "Código proposto (máscara 11223). Enquanto não entrar na CT1, os itens que usam a conta aparecem na Checagem 16 (ALERTA), não como ERRO.",
 "Descrição": "Descrição proposta.", "Superior": "Conta sintética superior na CT1 v1.2.", "Motivo": "Por que a conta é necessária."})
p0 = c0h + 2
for r, row in enumerate(CONTA_PROP, p0):
    for c, v in enumerate(row, 1): put(wp, r, c, v, AZUL, "@" if c < 4 else None)
PC = f"Premissas!$A${p0}:$A${p0 + 4}"
# Estabelecimentos
e0h = p0 + 6; wp.cell(row=e0h, column=1, value="Estabelecimentos (referência: SM0 v1, aprovada em 07/12/2026)").font = NEG
cab(wp, e0h + 1, ["EMPFIL", "Estabelecimento", "Início da operação", "Função"], None, {
 "EMPFIL": "Chave do estabelecimento (M0_CODIGO + M0_CODFIL), cópia da SM0 v1 (D36).",
 "Estabelecimento": "Nome curto (M0_FILIAL), cópia da SM0 v1.",
 "Início da operação": "M0_ZINIOPE da SM0. B1_ZDTLAN não pode ser anterior à operação do primeiro estabelecimento do produto. Checagem 13.",
 "Função": "Produção (fábrica) ou comercial. Define que tipos o estabelecimento aceita. Checagem 9."})
e0 = e0h + 2
ref = [("0101", "Matriz Campinas", D(2018, 3, 1), "Administração e produção"), ("0102", "Filial Ribeirão Preto", D(2021, 8, 1), "Produção"),
       ("0201", "Subsidiária São Paulo", D(2022, 4, 1), "Comercial")]
for r, row in enumerate(ref, e0):
    for c, v in enumerate(row, 1): put(wp, r, c, v, VERDE, "dd/mm/yyyy" if isinstance(v, datetime.date) else "@")
REF = lambda c: f"Premissas!${c}${e0}:${c}${e0 + 2}"
for col, w in zip("ABCDE", [14, 46, 20, 24, 90]): wp.column_dimensions[col].width = w

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
doms = {"B1_TIPO": ["PA", "PI", "MP", "EM", "ME", "MC"], "B1_UM": ["CX", "UN", "KG", "L"], "B1_TIPCONV": ["M", "D"],
        "B1_ORIGEM": ["0", "1", "2"], "B1_RASTRO": ["L", "S", "N"], "B1_MSBLQL": ["1", "2"],
        "B1_ZEMPFI": ["0101", "0102", "0101;0102", "0201"], "B1_ZESTIL": ESTILOS, "B1_ZFORMA": FORMAS}
dnote = {"B1_TIPO": "PA = produto acabado; PI = produto intermediário (granel); MP = matéria-prima; EM = embalagem; ME = mercadoria para revenda; MC = material de consumo (padrão Protheus, sem itens na v1).",
         "B1_UM": "Unidades (tabela SAH): CX = caixa; UN = unidade (barril, lata vazia, rótulo); KG; L = litro. Vale também para B1_SEGUM.",
         "B1_TIPCONV": "M = multiplica (1 UM = B1_CONV × 2ª UM); D = divide.",
         "B1_ORIGEM": "Origem da mercadoria (tabela A do CST): 0 = nacional; 1 = estrangeira, importação direta; 2 = estrangeira, adquirida no mercado interno.",
         "B1_RASTRO": "L = controla lote; S = lote e sublote; N = não controla.",
         "B1_MSBLQL": "1 = bloqueado; 2 = liberado.",
         "B1_ZEMPFI": "Estabelecimentos (EMPFIL) que usam o produto. Combinações aceitas.",
         "B1_ZESTIL": "Estilo de cerveja (para PA, PI e ME); 'Não se aplica' nos insumos.",
         "B1_ZFORMA": "Formato de venda (PA e ME); 'Granel' no PI; 'Não se aplica' nos insumos."}
cab(wd, 1, list(doms), [10, 8, 12, 12, 12, 12, 13, 14, 18], dnote)
DR = {}
for j, (k, vals) in enumerate(doms.items(), 1):
    for i, v in enumerate(vals, 2): put(wd, i, j, v, AZUL, "@")
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(vals) + 1}"

# ---------------- CT1_ref ----------------
wr = wb.create_sheet("CT1_ref")
lr = len(CTR) + 1
RR = lambda c: f"CT1_ref!${c}$2:${c}${lr}"
cab(wr, 1, ["CT1_CONTA", "CT1_DESC01", "CT1_CLASSE", "Ctrl: itens na conta"], [12, 70, 10, 12], {
 "CT1_CONTA": "Conta de estoque (grupo 1103), cópia da CT1 v1.2 (aprovada em 07/12/2026). Aba só para checagem de FK: a relação oficial SB1 × CT1 fica na silver e no Power BI (D45).",
 "CT1_DESC01": "Descrição da conta, cópia da CT1 v1.2.",
 "CT1_CLASSE": "1 = sintética; 2 = analítica (recebe lançamento). Cópia da CT1 v1.2.",
 "Ctrl: itens na conta": "Fórmula. Quantos produtos da SB1 usam a conta em B1_CONTA. Informativo."})
for i, (c, d, cl) in enumerate(CTR, 2):
    for j, v in enumerate((c, d, cl), 1): put(wr, i, j, v, VERDE, "@", FSIN if cl == "1" else None)
    put(wr, i, 4, f"=COUNTIFS(SB1!$R$2:$R$200,A{i})", PRETO, None, FINA)
wr.freeze_panes = "B2"

# ---------------- SB1 ----------------
wz = wb.create_sheet("SB1")
cols = ["B1_FILIAL", "B1_COD", "B1_DESC", "B1_TIPO", "B1_GRUPO", "B1_UM", "B1_SEGUM", "B1_CONV", "B1_TIPCONV", "B1_LOCPAD",
        "B1_POSIPI", "B1_CEST", "B1_ORIGEM", "B1_GRTRIB", "B1_IPI", "B1_RASTRO", "B1_PRVALID", "B1_CONTA", "B1_MSBLQL",
        "B1_ZEMPFI", "B1_ZSKUMA", "B1_ZESTIL", "B1_ZFORMA", "B1_ZDTLAN", "B1_ZPERF",
        "Grupo (descrição)", "Conta (descrição)", "Armazém (descrição)", "SKU-mãe (descrição)", "Litros por UM", "Uso",
        "Ctrl: qtd código", "Ctrl: descrição", "Ctrl: fora do domínio", "Ctrl: grupo × tipo", "Ctrl: conta × grupo",
        "Ctrl: armazém × tipo", "Ctrl: conta na CT1", "Ctrl: NCM", "Ctrl: estab. × tipo", "Ctrl: SKU-mãe", "Ctrl: herança da mãe",
        "Ctrl: CEST", "Ctrl: conversão", "Ctrl: lote e validade", "Ctrl: lançamento", "Ctrl: atributos vazios", "Ctrl: perfil"]
larg = [8, 9, 50, 7, 8, 6, 7, 8, 7, 7, 10, 9, 7, 7, 7, 7, 8, 11, 7, 11, 9, 12, 16, 11, 9, 28, 40, 30, 46, 9, 70] + [11] * 17
dic = [
 ("B1_FILIAL", "C", 2, "Padrão", "Filial dona do registro. Vazio = SB1 compartilhada (mesmo critério de CT1, CTT e ZGE).", "Vazio"),
 ("B1_COD", "C", 15, "Padrão", "Código do produto (chave primária). Tipo + 4 dígitos. ME repete o número do PA-mãe (ME0001 ↔ PA0001).", "Único"),
 ("B1_DESC", "C", 60, "Padrão", "Descrição do produto. Sem acento, em maiúsculas, como sai na nota fiscal.", "Única"),
 ("B1_TIPO", "C", 2, "Padrão", "Tipo do produto: PA, PI, MP, EM, ME (MC no domínio, sem itens).", "Dominios"),
 ("B1_GRUPO", "C", 4, "Padrão", "Grupo de produto (FK para SBM, em Premissas). Define a conta de estoque padrão.", "FK → SBM"),
 ("B1_UM", "C", 2, "Padrão", "1ª unidade de medida (estoque e venda). PA e ME em caixa ou barril (UN).", "Dominios"),
 ("B1_SEGUM", "C", 2, "Padrão", "2ª unidade de medida. L (litros) em PA e ME, para volume em hectolitros nos KPIs.", "Dominios ou vazio"),
 ("B1_CONV", "N", 9, "Padrão", "Fator de conversão entre 1ª e 2ª UM (litros por caixa ou barril).", "> 0 se há 2ª UM"),
 ("B1_TIPCONV", "C", 1, "Padrão", "Tipo de conversão: M = multiplica; D = divide.", "Dominios ou vazio"),
 ("B1_LOCPAD", "C", 2, "Padrão", "Armazém padrão (NNR). Um armazém por tipo, lista em Premissas.", "FK → NNR"),
 ("B1_POSIPI", "C", 10, "Padrão", "NCM (8 dígitos). Tabela de NCM e IPI em Premissas, com status de verificação.", "FK → Premissas"),
 ("B1_CEST", "C", 9, "Padrão", "Código CEST (ICMS-ST). Obrigatório em PA e ME de cerveja: lata 03.021.03, long neck 03.021.01, chope 03.023.00 (fonte secundária).", "7 dígitos ou vazio"),
 ("B1_ORIGEM", "C", 1, "Padrão", "Origem da mercadoria (1º dígito do CST de ICMS).", "Dominios"),
 ("B1_GRTRIB", "C", 3, "Padrão", "Grupo tributário: BEB, INS, EMB, REV (Premissas).", "FK → Premissas"),
 ("B1_IPI", "N", 5, "Padrão", "Fórmula. Alíquota de IPI pelo NCM (Premissas). Vazio = não verificada.", "%"),
 ("B1_RASTRO", "C", 1, "Padrão", "Controle de lote: L = lote; N = não controla. PA, PI e ME sempre com lote.", "Dominios"),
 ("B1_PRVALID", "N", 5, "Padrão", "Prazo de validade em dias (data de validade do lote = fabricação + prazo). 0 sem lote.", "Dias"),
 ("B1_CONTA", "C", 20, "Padrão", "Conta contábil de estoque (FK para CT1, analítica). Igual à conta padrão do grupo.", "FK → CT1"),
 ("B1_MSBLQL", "C", 1, "Padrão", "Bloqueio de uso: 1 = bloqueado; 2 = liberado.", "Dominios"),
 ("B1_ZEMPFI", "C", 14, "Modelo (Z)", "Estabelecimentos (EMPFIL) que produzem, compram ou vendem o produto. Produção só em 0101 e 0102; revenda (ME) só em 0201. No Protheus real faria o papel de SBZ (indicadores por filial).", "Dominios"),
 ("B1_ZSKUMA", "C", 15, "Modelo (Z)", "SKU-mãe: em ME, código do PA fabricado pela Matriz/Filial que a subsidiária revende. Vazio nos demais tipos. Liga o CMV da 0201 ao custo de fábrica e permite eliminar o intercompany.", "FK → SB1 (PA)"),
 ("B1_ZESTIL", "C", 15, "Modelo (Z)", "Estilo da cerveja (Pilsen, Puro Malte, IPA, Weiss). Agrupador de rentabilidade.", "Dominios"),
 ("B1_ZFORMA", "C", 20, "Modelo (Z)", "Formato de venda (lata, long neck, barril, granel). Agrupador de rentabilidade e de mix.", "Dominios"),
 ("B1_ZPERF", "C", 6, "Modelo (Z)", "Perfil de produto para o Configurador de Tributos (IBS e CBS). Liga o item às regras e ao cClassTrib definidos no Configurador; o cadastro não guarda alíquota. Lista em Premissas.", "FK → Premissas"),
 ("B1_ZDTLAN", "D", 8, "Modelo (Z)", "Data de lançamento do produto. Antes dela não pode haver movimento. IPA em lata 473 ml lançada em 03/2025 (evento para forecast).", "Data"),
]
DD = {d[0]: d[4] for d in dic}
EXTRA = {
 "Grupo (descrição)": "Fórmula (INDEX/CORRESP). Descrição do grupo (Premissas).",
 "Conta (descrição)": "Fórmula (INDEX/CORRESP). Descrição da conta na CT1_ref; se a conta está proposta para a CT1 v1.2, mostra 'PROPOSTA CT1'.",
 "Armazém (descrição)": "Fórmula (INDEX/CORRESP). Descrição do armazém padrão (Premissas).",
 "SKU-mãe (descrição)": "Fórmula (INDEX/CORRESP). Descrição do PA-mãe, só em ME.",
 "Litros por UM": "Fórmula. Litros em 1 unidade da 1ª UM (pela conversão). Base para hectolitros vendidos e produzidos.",
 "Uso": "Como o produto entra no modelo (texto).",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: descrição": "Controle. 1 se a descrição se repete. Checagem 2.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios ou de Premissas (tipo, UM, 2ª UM, conversão, armazém, origem, grupo tributário, lote, bloqueio, estabelecimentos, estilo, formato). Checagem 3.",
 "Ctrl: grupo × tipo": "Controle. 1 se o grupo não existe ou é de outro tipo. Checagem 4.",
 "Ctrl: conta × grupo": "Controle. 1 se B1_CONTA difere da conta padrão do grupo. Checagem 5.",
 "Ctrl: armazém × tipo": "Controle. 1 se o armazém padrão não aceita o tipo. Checagem 6.",
 "Ctrl: conta na CT1": "Controle. 0 = conta analítica existe na CT1 v1.2; 2 = conta proposta para a CT1 v1.2 (Checagem 16, ALERTA); 1 = não existe (Checagem 7, ERRO).",
 "Ctrl: NCM": "Controle. 1 se o NCM não está na tabela de Premissas ou não tem 8 dígitos. Checagem 8.",
 "Ctrl: estab. × tipo": "Controle. 1 se ME não é só da 0201, ou se PA, PI, MP ou EM aparece na 0201. Checagem 9.",
 "Ctrl: SKU-mãe": "Controle. 1 se ME sem SKU-mãe, mãe inexistente ou que não é PA, ou se outro tipo tem SKU-mãe. Checagem 10.",
 "Ctrl: herança da mãe": "Controle. Em ME, quantos atributos diferem do PA-mãe (UM, 2ª UM, conversão, NCM, CEST, validade, estilo, formato). Esperado: 0. Checagem 12.",
 "Ctrl: CEST": "Controle. 1 se PA ou ME com NCM que exige CEST está sem CEST de 7 dígitos, ou se outro tipo tem CEST. Checagem 11.",
 "Ctrl: conversão": "Controle. 1 se há 2ª UM sem fator ou tipo de conversão (ou o contrário); PA e ME precisam de litros. Checagem 14.",
 "Ctrl: lote e validade": "Controle. 1 se PA, PI ou ME sem lote, se tem lote sem validade, ou sem lote com validade. Checagem 17.",
 "Ctrl: lançamento": "Controle. 1 se B1_ZDTLAN vazia, anterior à operação do 1º estabelecimento do produto, ou (em ME) anterior ao lançamento da mãe. Checagem 13.",
 "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios (código, descrição, tipo, grupo, UM, armazém, NCM, origem, grupo tributário, lote, conta, bloqueio, estabelecimentos, estilo, formato, lançamento, perfil). Checagem 18.",
 "Ctrl: perfil": "Controle. 1 se o perfil de produto (B1_ZPERF) não existe em Premissas ou não aceita o tipo do produto. Checagem 19.",
}
cab(wz, 1, cols, larg, {**DD, **EXTRA})
wz.freeze_panes = "D2"
n = len(ROWS); last = n + 1
R = lambda c: f"${c}$2:${c}${last}"
for i, row in enumerate(ROWS, 2):
    row["Z"] = PERF_TIPO[row["D"]]
    for col in "ABCDEFGHIJKLMNPQRSTUVWX" + "Z":
        v = row.get(col); c = wz[f"{'Y' if col == 'Z' else col}{i}"]; c.value = v; c.font = AZUL
        c.number_format = "dd/mm/yyyy" if col == "X" else ("0.000" if col == "H" else ("0" if col == "Q" else "@"))
    wz[f"O{i}"] = f'=IFERROR(IF(INDEX({NC("C")},MATCH(K{i},{NC("A")},0))="","",INDEX({NC("C")},MATCH(K{i},{NC("A")},0))),"")'
    wz[f"O{i}"].number_format = "0.0%"
    wz[f"Z{i}"] = f'=IFERROR(INDEX({GR("B")},MATCH(E{i},{GR("A")},0)),"NÃO ENCONTRADO")'
    wz[f"AA{i}"] = f'=IFERROR(INDEX({RR("B")},MATCH(R{i},{RR("A")},0)),IF(COUNTIFS({PC},R{i})>0,"PROPOSTA CT1","NÃO ENCONTRADO"))'
    wz[f"AB{i}"] = f'=IFERROR(INDEX({AR("B")},MATCH(J{i},{AR("A")},0)),"NÃO ENCONTRADO")'
    wz[f"AC{i}"] = f'=IF(U{i}="","",IFERROR(INDEX({R("C")},MATCH(U{i},{R("B")},0)),"NÃO ENCONTRADO"))'
    wz[f"AD{i}"] = f'=IF(G{i}="L",IF(I{i}="M",H{i},IF(H{i}>0,1/H{i},0)),IF(F{i}="L",1,""))'
    wz[f"AD{i}"].number_format = "0.000"
    wz[f"AE{i}"] = row["Y"]
    wz[f"AF{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wz[f"AG{i}"] = f'=IF(COUNTIFS({R("C")},C{i})>1,1,0)'
    dchk = [("B1_TIPO", "D"), ("B1_UM", "F"), ("B1_ORIGEM", "M"), ("B1_RASTRO", "P"), ("B1_MSBLQL", "S"),
            ("B1_ZEMPFI", "T"), ("B1_ZESTIL", "V"), ("B1_ZFORMA", "W")]
    parts = [f'IF(COUNTIFS({DR[k]},{c}{i})=0,1,0)' for k, c in dchk]
    parts += [f'IF(G{i}="",0,IF(COUNTIFS({DR["B1_UM"]},G{i})=0,1,0))', f'IF(I{i}="",0,IF(COUNTIFS({DR["B1_TIPCONV"]},I{i})=0,1,0))',
              f'IF(COUNTIFS({AR("A")},J{i})=0,1,0)', f'IF(COUNTIFS(Premissas!$A${t0}:$A${t1},N{i})=0,1,0)']
    wz[f"AH{i}"] = "=" + "+".join(parts)
    wz[f"AI{i}"] = f'=IFERROR(IF(INDEX({GR("C")},MATCH(E{i},{GR("A")},0))=D{i},0,1),1)'
    wz[f"AJ{i}"] = f'=IFERROR(IF(INDEX({GR("D")},MATCH(E{i},{GR("A")},0))=R{i},0,1),1)'
    wz[f"AK{i}"] = f'=IFERROR(IF(INDEX({AR("C")},MATCH(J{i},{AR("A")},0))=D{i},0,1),1)'
    wz[f"AL{i}"] = f'=IF(COUNTIFS({RR("A")},R{i},{RR("C")},"2")=1,0,IF(COUNTIFS({PC},R{i})>0,2,1))'
    wz[f"AM{i}"] = f'=IF(AND(LEN(K{i})=8,COUNTIFS({NC("A")},K{i})=1),0,1)'
    wz[f"AN{i}"] = f'=IF(D{i}="ME",IF(T{i}="0201",0,1),IF(ISNUMBER(SEARCH("0201",T{i})),1,0))'
    wz[f"AO{i}"] = (f'=IF(D{i}="ME",IF(U{i}="",1,IFERROR(IF(INDEX({R("D")},MATCH(U{i},{R("B")},0))="PA",0,1),1)),'
                    f'IF(U{i}="",0,1))')
    her = "+".join(f'IF(INDEX({R(c)},MATCH(U{i},{R("B")},0))&""={c}{i}&"",0,1)' for c in "FGHKLQVW")
    wz[f"AP{i}"] = f'=IF(D{i}<>"ME",0,IFERROR({her},8))'
    wz[f"AQ{i}"] = (f'=IF(OR(D{i}="PA",D{i}="ME"),IF(IFERROR(INDEX({NC("D")},MATCH(K{i},{NC("A")},0)),"N")="S",'
                    f'IF(LEN(L{i})=7,0,1),IF(L{i}="",0,1)),IF(L{i}="",0,1))')
    wz[f"AR{i}"] = (f'=IF(OR(D{i}="PA",D{i}="ME"),IF(AND(G{i}="L",H{i}>0,I{i}<>""),0,1),'
                    f'IF(G{i}="",IF(AND(H{i}="",I{i}=""),0,1),IF(AND(H{i}>0,I{i}<>""),0,1)))')
    wz[f"AS{i}"] = (f'=IF(AND(OR(D{i}="PA",D{i}="PI",D{i}="ME"),P{i}<>"L"),1,'
                    f'IF(OR(P{i}="L",P{i}="S"),IF(N(Q{i})>0,0,1),IF(N(Q{i})=0,0,1)))')
    wz[f"AT{i}"] = (f'=IF(X{i}="",1,IF(X{i}<IFERROR(INDEX({REF("C")},MATCH(LEFT(T{i},4),{REF("A")},0)),X{i}+1),1,'
                    f'IF(D{i}="ME",IFERROR(IF(X{i}<INDEX({R("X")},MATCH(U{i},{R("B")},0)),1,0),1),0)))')
    wz[f"AU{i}"] = "=" + "+".join(f'({c}{i}="")' for c in "BCDEFJKMNPRSTVWXY")
    wz[f"AV{i}"] = f'=IFERROR(IF(ISNUMBER(SEARCH(D{i},INDEX({PF("C")},MATCH(Y{i},{PF("A")},0)))),0,1),1)'
    for c in range(1, len(cols) + 1):
        cell = wz.cell(row=i, column=c)
        if c == 15 or 26 <= c <= 31: cell.font = PRETO
        if c >= 32: cell.font = PRETO; cell.fill = FINA
        if c <= 31:
            cell.border = BORDA
            if row["D"] == "ME": cell.fill = FSIN
    wz[f"AE{i}"].alignment = Alignment(wrap_text=False, vertical="top")
for k2, col in [("B1_TIPO", "D"), ("B1_UM", "F"), ("B1_UM", "G"), ("B1_TIPCONV", "I"), ("B1_ORIGEM", "M"), ("B1_RASTRO", "P"),
                ("B1_MSBLQL", "S"), ("B1_ZEMPFI", "T"), ("B1_ZESTIL", "V"), ("B1_ZFORMA", "W")]:
    dv = DataValidation(type="list", formula1="=" + DR[k2], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
for frm, col in [(GR("A"), "E"), (AR("A"), "J"), (NC("A"), "K"), (f"Premissas!$A${t0}:$A${t1}", "N"), (PF("A"), "Y")]:
    dv = DataValidation(type="list", formula1="=" + frm, allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---------------- Dicionario ----------------
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Origem", "Descrição", "Valores / regra"], [12, 6, 6, 11, 110, 20], {
 "Campo": "Nome técnico do campo na SB1.", "Tipo": "C = caractere; N = numérico; D = data.", "Tam.": "Tamanho no dicionário (SX3); nos Z*, proposto.",
 "Origem": "Padrão do Protheus ou customizado do modelo (B1_Z*).",
 "Descrição": "Significado do campo.", "Valores / regra": "Valores permitidos ou regra de preenchimento."})
for r, row in enumerate(dic, 2):
    for c, val in enumerate(row, 1): x = wdi.cell(row=r, column=c, value=val); x.font = PRETO; x.alignment = WR

# ---------------- Checagens ----------------
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 66, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com as abas SB1, Premissas e CT1_ref: quantidade de casos que falham.",
 "Esperado": "Valor esperado do resultado (entrada).",
 "Status": "OK = resultado igual ao esperado; ERRO = diferente; ALERTA = pendência conhecida ou teste ainda não aplicável.",
 "Como ler": "Interpretação do resultado e o que corrigir."})
Z = lambda c: f"SB1!{R(c)}"
chk = [("Código do produto único (PK)", f'=COUNTIFS({Z("AF")},">1")', "Produtos com código repetido."),
 ("Descrição única", f'=SUM({Z("AG")})', "Duas linhas com a mesma descrição confundem a nota e o BI."),
 ("Valores dentro dos domínios e de Premissas", f'=SUM({Z("AH")})', "Valor fora das listas (Dominios, armazéns, grupos tributários)."),
 ("Grupo existe e é do mesmo tipo do produto", f'=SUM({Z("AI")})', "Ex.: lata (EM) no grupo de maltes."),
 ("Conta de estoque = conta padrão do grupo", f'=SUM({Z("AJ")})', "B1_CONTA divergente do grupo em Premissas."),
 ("Armazém padrão aceita o tipo", f'=SUM({Z("AK")})', "Ex.: mercadoria de revenda no armazém de matéria-prima."),
 ("Conta de estoque existe e é analítica na CT1 v1.2 (ou está proposta)", f'=COUNTIFS({Z("AL")},1)', "Conta inexistente que também não está na lista de propostas."),
 ("NCM com 8 dígitos e cadastrado em Premissas", f'=SUM({Z("AM")})', "NCM fora da tabela de Premissas."),
 ("Produção só em 0101/0102 e revenda (ME) só em 0201", f'=SUM({Z("AN")})', "Produto de fábrica na subsidiária ou ME fora da 0201."),
 ("ME aponta para um PA existente (SKU-mãe); outros tipos sem SKU-mãe", f'=SUM({Z("AO")})', "Revenda sem vínculo com a fábrica."),
 ("CEST preenchido em PA e ME de cerveja; vazio nos demais", f'=SUM({Z("AQ")})', "Falta de CEST impede a ST na nota."),
 ("ME herda UM, conversão, NCM, CEST, validade, estilo e formato do PA-mãe", f'=SUM({Z("AP")})', "Atributo de revenda divergente da fábrica."),
 ("Lançamento depois da operação do estabelecimento (e da mãe, em ME)", f'=SUM({Z("AT")})', "Produto com movimento antes de existir."),
 ("Conversão para litros em PA e ME; coerência 2ª UM × fator", f'=SUM({Z("AR")})', "Sem litros não há hectolitros nos KPIs."),
]
for r, (t, f, como) in enumerate(chk, 2):
    put(wk, r, 1, r - 1); put(wk, r, 2, t); put(wk, r, 3, f, VERDE); put(wk, r, 4, 0, AZUL)
    put(wk, r, 5, f'=IF(C{r}=D{r},"OK","ERRO")'); put(wk, r, 6, como)
r = len(chk) + 2
alr = [("Itens com NCM sem IPI verificado (premissa)", f'=COUNTIFS({Z("O")},"")', "Conferir NCM e IPI na TIPI e preencher Premissas. Não impede o uso no modelo fictício."),
       ("Itens com conta proposta para a próxima versão da CT1", f'=COUNTIFS({Z("AL")},2)', "Zero na v1: a 110301006 entrou na CT1 v1.2 (D53).")]
for k, (t, f, como) in enumerate(alr):
    put(wk, r, 1, r - 1); put(wk, r, 2, t); put(wk, r, 3, f, VERDE); put(wk, r, 4, 0, AZUL)
    put(wk, r, 5, f'=IF(C{r}=D{r},"OK","ALERTA")'); put(wk, r, 6, como); r += 1
chk2 = [("Lote obrigatório em PA, PI e ME; validade só com lote", f'=SUM({Z("AS")})', "Sem lote não há rastreio de validade nem FEFO."),
        ("Atributos obrigatórios preenchidos", f'=SUM({Z("AU")})', "Campos obrigatórios vazios."),
        ("Perfil de produto (Configurador de Tributos) existe e aceita o tipo", f'=SUM({Z("AV")})', "Item sem perfil não recebe regra de IBS/CBS na nota a partir de 03/08/2026.")]
for t, f, como in chk2:
    put(wk, r, 1, r - 1); put(wk, r, 2, t); put(wk, r, 3, f, VERDE); put(wk, r, 4, 0, AZUL)
    put(wk, r, 5, f'=IF(C{r}=D{r},"OK","ERRO")'); put(wk, r, 6, como); r += 1
extra = [("Estrutura (SG1) cobre todo PA e PI com MP e EM do mesmo estabelecimento", "ALERTA", "Entra com a SG1."),
         ("Produtos usados em SD1, SD2, SD3, SB9 existem, estão liberados e respeitam B1_ZDTLAN e B1_ZEMPFI", "ALERTA", "Entra com os fatos (Etapa 3).")]
for t, s, como in extra:
    put(wk, r, 1, r - 1); put(wk, r, 2, t); put(wk, r, 5, s); put(wk, r, 6, como); r += 1
r += 1
put(wk, r, 2, "Resumo", NEG); put(wk, r, 3, f'=COUNTIFS(E2:E{r - 2},"ERRO")'); put(wk, r, 4, "erros")
put(wk, r + 1, 3, f'=COUNTIFS(E2:E{r - 2},"ALERTA")'); put(wk, r + 1, 4, "alertas")
lin = [("Produtos (total)", f'=COUNTA({Z("B")})')] + [(f"Tipo {t}", f'=COUNTIFS({Z("D")},"{t}")') for t in ("PA", "PI", "MP", "EM", "ME")] + \
      [("Produtos usados em 0102 (Ribeirão Preto)", f'=COUNTIFS({Z("T")},"*0102*")'),
       ("Estilos de cerveja", '=4'), ("SKUs de PA com revenda (ME)", f'=COUNTIFS({Z("U")},"PA*")')]
for k, (t, f) in enumerate(lin, 2):
    put(wk, r + k, 2, t); put(wk, r + k, 3, f, VERDE)

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 56, 40, 72, 14, 46], {
 "#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."})
dec = [
 ("Tipos padrão do Protheus: PA, PI (granel), MP, EM e ME (mercadoria para revenda). MC fica no domínio sem itens", "Usar MC para a revenda; usar 'MI' para o granel", "No Protheus, MC é material de consumo e ME é mercadoria para revenda. O 'MI' da D04 corresponde ao PI do Protheus. Corrige o rótulo sem mudar o escopo.", "Aprovada (Dennis), D54"),
 ("Um cadastro (B1_FILIAL vazio) com B1_ZEMPFI dizendo onde o produto é usado: fábricas 0101/0102, revenda 0201", "Uma SB1 por empresa (SB1010 e SB1020), como no Protheus real", "Mantém um arquivo e uma chave para o BI. A silver separa por EMPFIL se precisar reproduzir as duas tabelas físicas.", "Aprovada (Dennis), D55"),
 ("Revenda com código próprio (ME + mesmo número do PA) e B1_ZSKUMA apontando para o PA-mãe; ME herda UM, conversão, NCM, CEST, validade, estilo e formato", "Revender com o mesmo código do PA", "Separa custo de fábrica (CPV, 0101/0102) de CMV (0201, D40), mantém o vínculo para eliminar intercompany e analisar rentabilidade ponta a ponta. A Checagem 12 garante a herança.", "Aprovada (Dennis), D56"),
 ("PA e ME em caixa (lata e long neck) ou unidade (barril), com 2ª UM em litros (B1_SEGUM = L, B1_CONV)", "Cadastrar em litros ou hectolitros", "Vende-se por caixa e barril; o volume em litros sai da conversão para KPIs em hectolitro.", "Aprovada (Dennis), D57"),
 ("Portfólio: 4 estilos e 14 SKUs de PA; 13 ME (sem o barril 50 L); IPA lata 473 ml lançada em 03/2025", "Mais SKUs ou todos os estilos em todos os formatos", "Mix realista e enxuto. O lançamento de 2025 dá um evento para forecast e para a análise de canibalização.", "Aprovada (Dennis), D58"),
 ("Ribeirão Preto produz só Pilsen e Puro Malte em lata; long neck, chope e estilos especiais só em Campinas", "Duas fábricas com o mesmo portfólio", "Coerente com a CTT v1: embarrilamento só em Campinas (103101); Ribeirão tem brassagem e envase.", "Aprovada (Dennis), D59"),
 ("Lata impressa por SKU (EM por estilo e tamanho) e rótulo por estilo no long neck. Barril é vasilhame retornável (imobilizado), fora da SB1", "Lata lisa com rótulo; barril como embalagem EM", "Latas de cerveja chegam impressas do fornecedor. O barril volta do cliente e é depreciado, não consumido.", "Aprovada (Dennis), D60"),
 ("Conta de estoque por grupo. CT1 v1.2: criada 110301006 'Água, adjuntos e aditivos' e renomeada a 110303001 'Cerveja em garrafa 600 ml' para 'Cervejas e chope (produtos acabados)'", "Lançar água e aditivos em 'Malte' e manter o nome da 110303001", "A CT1 v1.2 não tem conta para esses insumos e o nome da 110303001 não bate com o portfólio (não há garrafa 600 ml). Feito na CT1 v1.2 (reduzido 00168, sem renumerar as demais).", "Aprovada (Dennis), D53"),
 ("Reforma tributária na linha do Protheus: a SB1 guarda NCM saneada, CEST, origem, grupo tributário (regras atuais de ICMS/IPI) e o perfil de produto B1_ZPERF, que liga o item ao Configurador de Tributos. cClassTrib e alíquotas de IBS/CBS ficam no Configurador; o Imposto Seletivo é tributo próprio (2027). Cronograma 2026–2033 em Premissas para os cenários", "Campos de cClassTrib, marcador de IS e teor alcoólico no cadastro (proposta da r1)", "É como a TOTVS implementa IBS/CBS para a obrigatoriedade de 03/08/2026: regra fora do produto, ligada por perfil. Cerveja 2203.00.00 com IPI de 3,9% tem fonte secundária; demais NCM 'Não verificado' (Checagem 15).", "Aprovada (Dennis), D61"),
 ("Lote obrigatório em PA, PI e ME e nos insumos biológicos; validade em dias (lata e long neck 120–180, chope 30, granel 30). Embalagens e água sem lote", "Lote em tudo ou em nada", "Rastreio e validade (FEFO, perdas por vencimento) importam na cerveja e nos insumos perecíveis, não em lata e caixa.", "Aprovada (Dennis), D62"),
 ("Armazéns padrão por tipo: 01 MP, 02 EM, 03 PI, 04 PA, 05 ME. Cadastro NNR fica para depois", "Um armazém único", "Separa os saldos que o Kardex e o capital de giro precisam abrir.", "Aprovada (Dennis), D63"),
 ("Aba CT1_ref = cópia das contas de estoque da CT1 v1.2 só para checagem de FK; relação oficial na silver e no Power BI", "Sem checagem da conta no Excel", "Padrão D45.", "Aprovada (Dennis), D45"),
]
for r, row in enumerate(dec, 2):
    put(wdc, r, 1, r - 1)
    for c, val in enumerate(row, 2): put(wdc, r, c, val).alignment = WR
    wdc.cell(row=r, column=6).font = AZUL

for w in wb.worksheets: w.sheet_view.showGridLines = False
wb._sheets.insert(1, wb._sheets.pop(wb.sheetnames.index("SB1")))
wb.save(OUT); print("ok", n, "produtos;", len(CTR), "contas na CT1_ref; abas:", wb.sheetnames)
