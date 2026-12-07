# Gerador da SM0 (empresas e filiais) — Etapa 2, padrão do gera_ct1.py
import sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sm0_docs import cnpj_dv, ie_sp

OUT = sys.argv[1]
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10, color="000000")
VERDE = Font(name=F, size=10, color="008000"); NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC")
FINA = PatternFill("solid", fgColor="F2F2F2")
BORDA = Border(bottom=Side(style="thin", color="BFBFBF"))
wb = Workbook(); wb.calculation.fullCalcOnLoad = True
NOTAS = {}
def cab(ws, row, nomes, larg=None, notas=None):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if larg: ws.column_dimensions[L(i)].width = larg[i - 1]
        txt = (notas or {}).get(n); assert txt, (ws.title, n)
        cm = Comment(txt, "Modelo"); cm.width, cm.height = 320, 110; c.comment = cm

# ---------------- dados (entrada) ----------------
R1, R2 = "95822412", "24942603"   # raízes fictícias (semente 42, P01)
EST = [
  dict(emp="01", fil="01", filial="Matriz Campinas", nome="LUPULARIA", razao="Cervejaria Lupulária Ltda",
       cnpj=cnpj_dv(R1 + "0001"), ie=ie_sp("24481730", "01"), im="1048213", end="Rua do Malte Fictícia, 1200",
       bairro="Distrito Industrial", cid="CAMPINAS", uf="SP", cep="13069000", mun="3509502", cnae="1113502",
       nat="2062", tipo="Matriz", func="Administrativo e produção", reg="Lucro Real", contr="", part=None,
       cons="Controladora", ini=datetime.date(2018, 3, 1),
       log="Sede legal e administrativa; fábrica principal. Dona do investimento na subsidiária (equivalência, CPC 18). Centraliza compras, tesouraria e controladoria."),
  dict(emp="01", fil="02", filial="Filial Ribeirão Preto", nome="LUPULARIA", razao="Cervejaria Lupulária Ltda",
       cnpj=cnpj_dv(R1 + "0002"), ie=ie_sp("58230417", "09"), im="2203517", end="Avenida do Lúpulo Fictícia, 450",
       bairro="Parque Industrial", cid="RIBEIRAO PRETO", uf="SP", cep="14075000", mun="3543402", cnae="1113502",
       nat="2062", tipo="Filial", func="Produção", reg="Lucro Real", contr="", part=None,
       cons="Controladora", ini=datetime.date(2021, 8, 1),
       log="Segunda fábrica, mesma pessoa jurídica da Matriz (mesma raiz de CNPJ). Transfere produto à Matriz e vende direto a clientes do interior."),
  dict(emp="02", fil="01", filial="Subsidiária São Paulo", nome="LUPULARIA DISTRIB", razao="Lupulária Distribuidora de Bebidas Ltda",
       cnpj=cnpj_dv(R2 + "0001"), ie=ie_sp("71904365", "11"), im="5521904", end="Rua da Levedura Fictícia, 88",
       bairro="Vila Leopoldina", cid="SAO PAULO", uf="SP", cep="05305000", mun="3550308", cnae="4635402",
       nat="2062", tipo="Subsidiária", func="Comercial", reg="Lucro Presumido", contr="01", part=100,
       cons="Integral", ini=datetime.date(2022, 4, 1),
       log="Subsidiária comercial 100% da empresa 01. Compra cerveja da Matriz e da Filial (intercompany) e revende a bares, restaurantes e varejo da Grande SP. Consolidada integralmente; vendas, estoque e investimento intercompany eliminados (ZIC)."),
]

# ---------------- LEIAME ----------------
ws = wb.active; ws.title = "LEIAME"
txt = [("SM0 — Empresas e filiais | Cervejaria fictícia | Etapa 2 — versão v1 (aprovada pelo Dennis em 07/12/2026)", TIT),
 ("Dados 100% fictícios (nomes, CNPJ, IE, endereços). Campos no padrão TOTVS Protheus (SIGAMAT); campos M0_Z* são customizados.", PRETO),
 ("", PRETO), ("Abas", NEG),
 ("Premissas — tamanhos de código, estabelecimento da sede, pesos do dígito verificador do CNPJ e datas.", PRETO),
 ("SM0 — cadastro: uma linha por estabelecimento (empresa + filial). Colunas de controle à direita alimentam a aba Checagens.", PRETO),
 ("Dicionario — campos, tipo, origem (padrão ou customizado) e uso.", PRETO),
 ("Dominios — valores permitidos (listas de validação) e tabela UF × código IBGE.", PRETO),
 ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO),
 ("Decisoes — decisão, alternativa descartada e justificativa (coluna F para o seu comentário).", PRETO),
 ("", PRETO), ("Legenda de cores", NEG),
 ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
 ("Fonte preta = fórmula", PRETO), ("Fonte verde = vínculo com outra aba", VERDE), ("", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Chave nas tabelas fato: no Protheus cada empresa tem tabelas próprias (SF2010, SF2020) e o campo *_FILIAL guarda só M0_CODFIL. Na silver usamos EMPFIL = M0_CODIGO + M0_CODFIL (ex.: 0101).", PRETO),
 ("Os dígitos verificadores do CNPJ são testados por fórmula matricial (Checagem 6); a IE de SP foi testada no Python.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=13, column=1).fill = FAMA; ws.column_dimensions["A"].width = 140

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas da SM0"; wp["A1"].font = TIT
cab(wp, 3, ["Premissa", "Valor", "Uso"], [52, 16, 70], {
    "Premissa": "Nome do parâmetro.", "Valor": "Valor editável (fonte azul). Usado nas fórmulas das abas SM0 e Checagens.",
    "Uso": "Onde e como o parâmetro é usado."})
prem = [("Tamanho de M0_CODIGO (empresa)", 2, "Checagem de tamanho do código da empresa."),
        ("Tamanho de M0_CODFIL (filial)", 2, "Checagem de tamanho do código da filial."),
        ("Estabelecimento da sede no CNPJ (posições 9 a 12)", "0001", "Matriz e subsidiária usam 0001; filiais usam 0002 em diante."),
        ("Tamanho do CNPJ", 14, "Só dígitos, sem máscara."),
        ("Tamanho da raiz do CNPJ", 8, "Raiz = pessoa jurídica. Igual em todos os estabelecimentos da mesma empresa."),
        ("Módulo do dígito verificador do CNPJ", 11, "Regra da Receita Federal (módulo 11)."),
        ("Resto abaixo do qual o DV é zero", 2, "Resto 0 ou 1 → DV = 0; senão DV = 11 − resto."),
        ("Participação máxima da controladora (%)", 100, "Limite da Checagem 8."),
        ("Início dos dados do modelo", datetime.date(2024, 1, 1), "Todo estabelecimento deve operar antes desta data (histórico 2024–2026, D05)."),
        ("Tipo que não é sede", "Filial", "Único tipo com estabelecimento diferente de 0001."),
        ("Tipo que exige controladora", "Subsidiária", "Subsidiária precisa de M0_ZCONTR e M0_ZPART.")]
for r, (a, b, c) in enumerate(prem, 4):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    if isinstance(b, datetime.date): x.number_format = "dd/mm/yyyy"
    if isinstance(b, str): x.number_format = "@"
    wp.cell(row=r, column=3, value=c).font = PRETO
P = {k: f"Premissas!$B${r}" for k, r in zip(["TEMP", "TFIL", "SEDE", "TCNPJ", "TRAIZ", "MOD", "RMIN", "PMAX", "INI", "FIL", "SUB"], range(4, 15))}
wp["A17"] = "Pesos do dígito verificador do CNPJ (Receita Federal)"; wp["A17"].font = NEG
cab(wp, 18, ["Posição", "Peso DV1", "Peso DV2"], None, {
    "Posição": "Posição do dígito no CNPJ (1 a 13).", "Peso DV1": "Peso do 1º dígito verificador (posições 1 a 12).",
    "Peso DV2": "Peso do 2º dígito verificador (posições 1 a 13; a 13ª é o DV1)."})
w1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]; w2 = [6] + w1
for i in range(13):
    wp.cell(row=19 + i, column=1, value=i + 1).font = AZUL
    if i < 12: wp.cell(row=19 + i, column=2, value=w1[i]).font = AZUL
    wp.cell(row=19 + i, column=3, value=w2[i]).font = AZUL
POS12, W1, W2_12, W2_13 = "Premissas!$A$19:$A$30", "Premissas!$B$19:$B$30", "Premissas!$C$19:$C$30", "Premissas!$C$31"

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
doms = {"M0_ZTIPO": ["Matriz", "Filial", "Subsidiária"],
        "M0_ZFUNC": ["Administrativo e produção", "Produção", "Comercial", "Administrativo"],
        "M0_ZREGTRB": ["Lucro Real", "Lucro Presumido", "Simples Nacional"],
        "M0_ZCONSOL": ["Controladora", "Integral", "Equivalência", "Não consolida"]}
UFS = [("RO", "11"), ("AC", "12"), ("AM", "13"), ("RR", "14"), ("PA", "15"), ("AP", "16"), ("TO", "17"), ("MA", "21"), ("PI", "22"),
       ("CE", "23"), ("RN", "24"), ("PB", "25"), ("PE", "26"), ("AL", "27"), ("SE", "28"), ("BA", "29"), ("MG", "31"), ("ES", "32"),
       ("RJ", "33"), ("SP", "35"), ("PR", "41"), ("SC", "42"), ("RS", "43"), ("MS", "50"), ("MT", "51"), ("GO", "52"), ("DF", "53")]
hdr = list(doms) + ["UF", "Código IBGE da UF"]
cab(wd, 1, hdr, [16, 26, 18, 16, 8, 18], {
    **{k: f"Valores permitidos para {k} (lista de validação na aba SM0)." for k in doms},
    "UF": "Sigla da UF (lista de validação de M0_ESTENT).",
    "Código IBGE da UF": "Dois primeiros dígitos do código IBGE do município (M0_CODMUN). Usado na Checagem 9."})
DR = {}
for j, (k, vals) in enumerate(doms.items(), 1):
    for i, v in enumerate(vals, 2): wd.cell(row=i, column=j, value=v).font = AZUL
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(vals) + 1}"
for i, (u, c) in enumerate(UFS, 2):
    wd.cell(row=i, column=5, value=u).font = AZUL
    x = wd.cell(row=i, column=6, value=c); x.font = AZUL; x.number_format = "@"
DR["UF"] = f"Dominios!$E$2:$E${len(UFS) + 1}"; UFCOD = f"Dominios!$F$2:$F${len(UFS) + 1}"

# ---------------- SM0 ----------------
wc = wb.create_sheet("SM0")
cols = ["M0_CODIGO", "M0_CODFIL", "M0_FILIAL", "M0_NOME", "M0_NOMECOM", "M0_CGC", "M0_TPINSC", "M0_INSC", "M0_INSCM",
        "M0_ENDENT", "M0_BAIRENT", "M0_CIDENT", "M0_ESTENT", "M0_CEPENT", "M0_CODMUN", "M0_CNAE", "M0_NATJUR",
        "M0_ZTIPO", "M0_ZFUNC", "M0_ZREGTRB", "M0_ZCONTR", "M0_ZPART", "M0_ZCONSOL", "M0_ZINIOPE",
        "EMPFIL", "CNPJ formatado", "Raiz do CNPJ", "Estabelecimento", "Controladora (nome)", "Lógica",
        "Ctrl: qtd chave", "Ctrl: qtd CNPJ", "Ctrl: CNPJ 14 dígitos", "Ctrl: raiz coerente", "Ctrl: sede 0001",
        "DV1 calculado", "DV2 calculado", "Ctrl: DV do CNPJ", "Ctrl: controladora", "Ctrl: fora do domínio",
        "Ctrl: município × UF", "Ctrl: uma sede por empresa", "Ctrl: tamanho dos códigos", "Ctrl: início da operação"]
larg = [8, 8, 22, 18, 36, 16, 8, 14, 10, 30, 18, 16, 6, 10, 10, 10, 8, 12, 24, 14, 8, 8, 13, 11, 8, 20, 11, 9, 28, 80] + [11] * 14
dic = [  # campo, tipo, tamanho, origem, descrição (vira comentário), regra
 ("M0_CODIGO", "C", 2, "Padrão", "Código da empresa (grupo de empresas). Parte 1 da PK. Cada empresa tem tabelas próprias no Protheus (sufixo 010, 020).", "01 = Cervejaria; 02 = Subsidiária"),
 ("M0_CODFIL", "C", 2, "Padrão", "Código da filial dentro da empresa. Parte 2 da PK. É o valor gravado em *_FILIAL nas tabelas (F2_FILIAL, CT2_FILIAL...).", "01, 02..."),
 ("M0_FILIAL", "C", 41, "Padrão", "Nome curto do estabelecimento (aparece na tela de login e nos relatórios).", "Texto"),
 ("M0_NOME", "C", 15, "Padrão", "Nome curto da empresa (grupo). Igual para todas as filiais da mesma empresa.", "Texto"),
 ("M0_NOMECOM", "C", 60, "Padrão", "Razão social. Igual para todas as filiais da mesma empresa (mesma pessoa jurídica).", "Texto fictício"),
 ("M0_CGC", "C", 14, "Padrão", "CNPJ do estabelecimento, só dígitos (índice 2). Raiz (8) + estabelecimento (4) + DV (2). Fictício com DV válido.", "Único; raiz igual na mesma empresa"),
 ("M0_TPINSC", "C", 1, "Padrão", "Tipo de inscrição do estabelecimento: 2 = CNPJ (a confirmar no SIGAMAT do ambiente).", "2"),
 ("M0_INSC", "C", 14, "Padrão", "Inscrição estadual (ICMS). Fictícia, com DV válido pela regra de SP (testado no Python).", "12 dígitos em SP"),
 ("M0_INSCM", "C", 14, "Padrão", "Inscrição municipal (ISS). Fictícia.", "Texto"),
 ("M0_ENDENT", "C", 60, "Padrão", "Endereço de entrega/estabelecimento. Fictício.", "Texto"),
 ("M0_BAIRENT", "C", 35, "Padrão", "Bairro do endereço de entrega.", "Texto"),
 ("M0_CIDENT", "C", 60, "Padrão", "Município do endereço de entrega (maiúsculas, sem acento, como no Protheus).", "Texto"),
 ("M0_ESTENT", "C", 2, "Padrão", "UF do estabelecimento. Define ICMS de origem e, na reforma, a UF de origem do IBS.", "Dominios (UF)"),
 ("M0_CEPENT", "C", 8, "Padrão", "CEP do endereço de entrega, só dígitos. Fictício (faixa do município).", "8 dígitos"),
 ("M0_CODMUN", "C", 7, "Padrão", "Código IBGE do município (7 dígitos). FK futura para CC2 (UF + código). Os 2 primeiros dígitos = código da UF.", "Real (IBGE)"),
 ("M0_CNAE", "C", 9, "Padrão", "CNAE principal. 1113-5/02 = fabricação de cervejas e chopes; 4635-4/02 = comércio atacadista de cerveja, chope e refrigerante.", "7 dígitos"),
 ("M0_NATJUR", "C", 4, "Padrão", "Natureza jurídica (tabela da Receita). 2062 = sociedade empresária limitada.", "2062"),
 ("M0_ZTIPO", "C", 12, "Customizado", "Papel do estabelecimento: Matriz, Filial ou Subsidiária. Usado nas checagens de sede e controladora.", "Dominios"),
 ("M0_ZFUNC", "C", 30, "Customizado", "Função: onde há produção, administração ou só comércio. Orienta centros de custo (CTT) e custo de produção.", "Dominios"),
 ("M0_ZREGTRB", "C", 20, "Customizado", "Regime de tributação do lucro (IRPJ/CSLL) da pessoa jurídica (raiz do CNPJ). Entrada na sede (Matriz/Subsidiária); na Filial é fórmula (PROCX) que herda o regime da sede da mesma empresa.", "Dominios"),
 ("M0_ZCONTR", "C", 2, "Customizado", "Empresa controladora (FK → M0_CODIGO). Vazio = empresa do topo do grupo.", "Obrigatório em Subsidiária"),
 ("M0_ZPART", "N", 6, "Customizado", "Participação da controladora no capital (%). Base da equivalência patrimonial (CPC 18) e da consolidação.", "0 a 100"),
 ("M0_ZCONSOL", "C", 15, "Customizado", "Tratamento na consolidação: Controladora, Integral (controlada), Equivalência (coligada) ou Não consolida.", "Dominios"),
 ("M0_ZINIOPE", "D", 8, "Customizado", "Data de início da operação do estabelecimento. Deve ser anterior ao início dos dados (Premissas).", "Data"),
]
D = {d[0]: d[4] for d in dic}
EXTRA = {
 "EMPFIL": "Fórmula. Chave única do estabelecimento na silver e no Power BI (M0_CODIGO & M0_CODFIL). Ex.: 0101.",
 "CNPJ formatado": "Fórmula. CNPJ com máscara 00.000.000/0000-00, para leitura.",
 "Raiz do CNPJ": "Fórmula. 8 primeiros dígitos = pessoa jurídica.",
 "Estabelecimento": "Fórmula. Posições 9 a 12 do CNPJ: 0001 = sede; 0002+ = filiais.",
 "Controladora (nome)": "Fórmula (PROCX). Razão social da controladora indicada em M0_ZCONTR.",
 "Lógica": "Papel do estabelecimento no modelo: o que produz, vende e como entra na consolidação.",
 "Ctrl: qtd chave": "Controle. Quantas vezes a chave empresa + filial aparece. Esperado: 1. Checagem 1.",
 "Ctrl: qtd CNPJ": "Controle. Quantas vezes o CNPJ aparece. Esperado: 1. Checagem 2.",
 "Ctrl: CNPJ 14 dígitos": "Controle. 1 se o CNPJ não tem o tamanho de Premissas ou tem caractere não numérico. Checagem 3.",
 "Ctrl: raiz coerente": "Controle. 1 se a raiz difere de outra filial da mesma empresa ou se repete em outra empresa. Checagem 4.",
 "Ctrl: sede 0001": "Controle. 1 se Matriz/Subsidiária não tem estabelecimento 0001, ou Filial tem. Checagem 5.",
 "DV1 calculado": "Fórmula matricial. 1º dígito verificador calculado (pesos em Premissas, módulo 11).",
 "DV2 calculado": "Fórmula matricial. 2º dígito verificador calculado (inclui o DV1).",
 "Ctrl: DV do CNPJ": "Controle. 1 se os 2 últimos dígitos do CNPJ diferem do DV calculado. Checagem 6.",
 "Ctrl: controladora": "Controle. 1 se Subsidiária não tem controladora existente ou % fora de 0–100, ou se outro tipo tem controladora. Checagem 7.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Checagem 8.",
 "Ctrl: município × UF": "Controle. 1 se os 2 primeiros dígitos de M0_CODMUN não batem com o código IBGE da UF. Checagem 9.",
 "Ctrl: uma sede por empresa": "Controle. Quantos estabelecimentos 0001 a empresa tem. Esperado: 1. Checagem 10.",
 "Ctrl: tamanho dos códigos": "Controle. 1 se M0_CODIGO ou M0_CODFIL fogem do tamanho de Premissas. Checagem 11.",
 "Ctrl: início da operação": "Controle. 1 se M0_ZINIOPE é posterior ao início dos dados. Checagem 12.",
}
cab(wc, 1, cols, larg, {**D, **EXTRA})
wc.freeze_panes = "C2"
n = len(EST); last = n + 1
R = lambda c: f"${c}$2:${c}${last}"
keys = ["emp", "fil", "filial", "nome", "razao", "cnpj", None, "ie", "im", "end", "bairro", "cid", "uf", "cep", "mun", "cnae", "nat",
        "tipo", "func", "reg", "contr", "part", "cons", "ini"]
for i, e in enumerate(EST, 2):
    for j, k in enumerate(keys, 1):
        v = "2" if k is None else e[k]
        c = wc.cell(row=i, column=j, value=v); c.font = AZUL
        if isinstance(v, datetime.date): c.number_format = "dd/mm/yyyy"
        elif k != "part": c.number_format = "@"
    if e["tipo"] == "Filial":
        wc[f"T{i}"] = ArrayFormula(f"T{i}", f'=_xlfn.XLOOKUP(A{i}&{P["SEDE"]},{R("A")}&{R("AB")},{R("T")},"SEM SEDE")')
        wc[f"T{i}"].font = PRETO
    wc[f"Y{i}"] = f"=A{i}&B{i}"
    wc[f"Z{i}"] = f'=MID(F{i},1,2)&"."&MID(F{i},3,3)&"."&MID(F{i},6,3)&"/"&MID(F{i},9,4)&"-"&MID(F{i},13,2)'
    wc[f"AA{i}"] = f"=LEFT(F{i},{P['TRAIZ']})"
    wc[f"AB{i}"] = f"=MID(F{i},{P['TRAIZ']}+1,4)"
    wc[f"AC{i}"] = f'=IF(U{i}="","",_xlfn.XLOOKUP(U{i},{R("A")},{R("E")},"NÃO ENCONTRADA"))'
    wc[f"AD{i}"] = e["log"]; wc[f"AD{i}"].font = PRETO; wc[f"AD{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    wc[f"AE{i}"] = f'=COUNTIFS({R("A")},A{i},{R("B")},B{i})'
    wc[f"AF{i}"] = f'=COUNTIFS({R("F")},F{i})'
    wc[f"AG{i}"] = f'=IF(AND(LEN(F{i})={P["TCNPJ"]},ISNUMBER(--F{i})),0,1)'
    wc[f"AH{i}"] = (f'=IF(AND(COUNTIFS({R("A")},A{i})=COUNTIFS({R("A")},A{i},{R("AA")},AA{i}),'
                    f'COUNTIFS({R("AA")},AA{i})=COUNTIFS({R("AA")},AA{i},{R("A")},A{i})),0,1)')
    wc[f"AI{i}"] = f'=IF((AB{i}={P["SEDE"]})=(R{i}<>{P["FIL"]}),0,1)'
    f1 = f'MOD(SUM(--MID(F{i},{POS12},1)*{W1}),{P["MOD"]})'
    wc[f"AJ{i}"] = ArrayFormula(f"AJ{i}", f'=IF({f1}<{P["RMIN"]},0,{P["MOD"]}-{f1})')
    f2 = f'MOD(SUM(--MID(F{i},{POS12},1)*{W2_12})+AJ{i}*{W2_13},{P["MOD"]})'
    wc[f"AK{i}"] = ArrayFormula(f"AK{i}", f'=IF({f2}<{P["RMIN"]},0,{P["MOD"]}-{f2})')
    wc[f"AL{i}"] = f'=IF(RIGHT(F{i},2)=AJ{i}&AK{i},0,1)'
    wc[f"AM{i}"] = (f'=IF(R{i}={P["SUB"]},IF(OR(U{i}="",COUNTIFS({R("A")},U{i})=0,U{i}=A{i},V{i}<=0,V{i}>{P["PMAX"]}),1,0),'
                    f'IF(AND(U{i}="",V{i}=""),0,1))')
    wc[f"AN{i}"] = "=" + "+".join(f'IF(COUNTIFS({DR[k]},{c}{i})=0,1,0)' for k, c in
                                  [("M0_ZTIPO", "R"), ("M0_ZFUNC", "S"), ("M0_ZREGTRB", "T"), ("M0_ZCONSOL", "W"), ("UF", "M")])
    wc[f"AO{i}"] = f'=IF(LEFT(O{i},2)=_xlfn.XLOOKUP(M{i},{DR["UF"]},{UFCOD},"--"),0,1)'
    wc[f"AP{i}"] = f'=COUNTIFS({R("A")},A{i},{R("AB")},{P["SEDE"]})'
    wc[f"AQ{i}"] = f'=IF(AND(LEN(A{i})={P["TEMP"]},LEN(B{i})={P["TFIL"]}),0,1)'
    wc[f"AR{i}"] = f'=IF(X{i}<{P["INI"]},0,1)'
    for c in range(25, 45):
        cell = wc.cell(row=i, column=c)
        if c != 30: cell.font = PRETO
        if c >= 31: cell.fill = FINA
    for c in range(1, 31): wc.cell(row=i, column=c).border = BORDA
    wc.row_dimensions[i].height = 54
for k, col in [("M0_ZTIPO", "R"), ("M0_ZFUNC", "S"), ("M0_ZREGTRB", "T"), ("M0_ZCONSOL", "W"), ("UF", "M")]:
    dv = DataValidation(type="list", formula1="=" + DR[k], allow_blank=True); wc.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wc.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---------------- Dicionario ----------------
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Origem", "Descrição", "Valores / regra"], [14, 6, 6, 12, 90, 34], {
 "Campo": "Nome técnico do campo na SM0 (SIGAMAT).", "Tipo": "C = caractere; N = numérico; D = data.",
 "Tam.": "Tamanho usual no dicionário (pode variar por release; conferir no ambiente).",
 "Origem": "Padrão do Protheus ou customizado (M0_Z*).", "Descrição": "Significado do campo.",
 "Valores / regra": "Valores permitidos ou regra de preenchimento."})
for r, row in enumerate(dic, 2):
    for c, val in enumerate(row, 1): wdi.cell(row=r, column=c, value=val).font = PRETO

# ---------------- Checagens ----------------
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 62, 11, 10, 12, 72], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com a aba SM0: quantidade de casos que falham.",
 "Esperado": "Valor esperado do resultado (entrada).",
 "Status": "OK = resultado igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.",
 "Como ler": "Interpretação do resultado e o que corrigir."})
chk = [("Chave empresa + filial única (PK)", f'=COUNTIFS(SM0!{R("AE")},">1")', "Estabelecimentos com chave repetida."),
 ("CNPJ único (índice 2)", f'=COUNTIFS(SM0!{R("AF")},">1")', "CNPJ repetido entre estabelecimentos."),
 ("CNPJ com 14 dígitos numéricos", f'=SUM(SM0!{R("AG")})', "CNPJ com máscara, letra ou tamanho errado."),
 ("Raiz do CNPJ igual na empresa e distinta entre empresas", f'=SUM(SM0!{R("AH")})', "Filial com raiz diferente da matriz, ou duas empresas com a mesma raiz."),
 ("Sede (Matriz/Subsidiária) = 0001; Filial ≠ 0001", f'=SUM(SM0!{R("AI")})', "Tipo incoerente com o número do estabelecimento."),
 ("Dígitos verificadores do CNPJ válidos", f'=SUM(SM0!{R("AL")})', "CNPJ digitado errado (DV não confere)."),
 ("Controladora existe e participação entre 0 e 100%", f'=SUM(SM0!{R("AM")})', "Subsidiária sem controladora válida, ou Matriz/Filial com controladora preenchida."),
 ("Valores dentro dos domínios", f'=SUM(SM0!{R("AN")})', "Valores fora das listas da aba Dominios."),
 ("Município pertence à UF (código IBGE)", f'=SUM(SM0!{R("AO")})', "M0_CODMUN de outra UF."),
 ("Uma sede por empresa", f'=COUNTIFS(SM0!{R("AP")},"<>1")', "Empresa sem sede ou com duas sedes."),
 ("Tamanho de M0_CODIGO e M0_CODFIL", f'=SUM(SM0!{R("AQ")})', "Código fora do tamanho de Premissas."),
 ("Operação iniciada antes do início dos dados", f'=SUM(SM0!{R("AR")})', "Estabelecimento aberto depois de 01/2024 exige histórico parcial.")]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=3, value=f).font = VERDE; wk.cell(row=r, column=4, value=0).font = AZUL
    wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")').font = PRETO
    wk.cell(row=r, column=6, value=como).font = PRETO
extra = [("Inscrição estadual de SP com DV válido", "OK (Python)", "Testado no script Python em 07/12/2026 (regra da SEFAZ-SP, 2 DVs). Refazer se mudar a IE."),
         ("M0_CODMUN existe na CC2 (municípios)", "ALERTA", "CC2 ainda não construída; teste entra quando a CC2 existir."),
         ("Toda filial dos fatos (*_FILIAL + empresa) existe na SM0", "ALERTA", "Entra quando houver fatos (Etapa 3).")]
r0 = len(chk) + 2
for k, (t, s, como) in enumerate(extra):
    r = r0 + k
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=5, value=s).font = PRETO; wk.cell(row=r, column=6, value=como).font = PRETO
r = r0 + len(extra) + 1
wk.cell(row=r, column=2, value="Resumo").font = NEG
wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")').font = PRETO; wk.cell(row=r, column=4, value="erros").font = PRETO
wk.cell(row=r + 1, column=2, value="Estabelecimentos / empresas").font = PRETO
wk.cell(row=r + 1, column=3, value=f'=COUNTA(SM0!{R("Y")})').font = VERDE
wk.cell(row=r + 1, column=4, value=f'=COUNTIFS(SM0!{R("AB")},{P["SEDE"]})').font = VERDE

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 52, 40, 72, 16, 46], {
 "#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."})
dec = [
 ("3 estabelecimentos (D02): 01-01 Matriz em Campinas/SP (administrativo + produção), 01-02 Filial em Ribeirão Preto/SP (produção), 02-01 Subsidiária comercial em São Paulo/SP", "Filial em outro estado (ex.: MG)", "Tudo em SP: transferência Matriz ↔ Filial sem ICMS interestadual; a subsidiária fica no maior mercado de bares (Grande SP). O ICMS interestadual já aparece nas vendas a clientes de outras UFs (ZTR).", "Aprovada (Dennis)"),
 ("Duas empresas no Protheus (01 e 02), não uma empresa com 3 filiais", "Subsidiária como filial 03 da empresa 01", "Subsidiária é outra pessoa jurídica (outra raiz de CNPJ, contabilidade e IR próprios). No Protheus isso é outra empresa, com tabelas próprias (sufixo 020).", "Aprovada (Dennis)"),
 ("Chave do estabelecimento nos fatos: EMPFIL = M0_CODIGO + M0_CODFIL (0101, 0102, 0201). No bronze, a carga acrescenta a empresa (sufixo da tabela) a *_FILIAL; silver e Power BI usam EMPFIL", "Usar só *_FILIAL", "*_FILIAL = 01 existe nas duas empresas; sem a empresa, Matriz e Subsidiária se misturam. Afeta todos os fatos com FILIAL na PK e as FKs para SM0 (ZJD, ZOR, ZDR, ZIC...).", "Aprovada (Dennis)"),
 ("Empresa 01 (Matriz + Filial) no Lucro Real; subsidiária 02 no Lucro Presumido", "Lucro Real nas duas empresas", "Escolha do Dennis. Na subsidiária: IRPJ/CSLL sobre receita presumida (8% e 12% no comércio), PIS/COFINS cumulativo (0,65% e 3%) sem crédito na compra intercompany até 2026, sem IR diferido. A partir de 2027, CBS/IBS com crédito amplo. Limite de receita do Presumido (R$ 78 milhões/ano) a testar quando houver faturamento.", "Aprovada (Dennis)"),
 ("Subsidiária 100% consolidada integralmente; investimento por equivalência na controladora (CPC 18), eliminado na consolidação (ZIC)", "Não consolidar; ou participação < 100% (com participação de não controladores)", "D02. Contas 120201001 e 530101004 já existem no CT1. Participação 100% evita participação de não controladores.", "Aprovada (Dennis)"),
 ("CNPJ e IE fictícios com dígito verificador válido; filiais da mesma empresa com a mesma raiz", "Números aleatórios sem DV", "O cadastro passa nas validações como num ambiente real. Raízes geradas com semente 42 (P01). Não verificado contra a base da Receita (consulta externa bloqueada nesta sessão).", "Aprovada (Dennis)"),
 ("Região comercial fora da SM0: sai do município (M0_CODMUN → CC2 → ZRG)", "Campo de região na SM0", "Mesma regra do cliente (D23); evita duas fontes para a região.", "Aprovada (Dennis)"),
 ("Capacidade de produção e custos fixos por fábrica ficam em premissas (ZPR) e centros de custo (CTT), não na SM0", "Campos de capacidade na SM0", "SM0 é cadastro estável; capacidade muda por versão do orçamento.", "Aprovada (Dennis)"),
 ("Nome fictício 'Lupulária' (Cervejaria Lupulária Ltda; Lupulária Distribuidora de Bebidas Ltda)", "—", "Nome inventado para o portfólio público; altere em M0_NOME e M0_NOMECOM se preferir outro.", "Aprovada (Dennis)"),
]
for r, row in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1).font = PRETO
    for c, val in enumerate(row, 2):
        cell = wdc.cell(row=r, column=c, value=val); cell.font = PRETO; cell.alignment = Alignment(wrap_text=True, vertical="top")
    wdc.cell(row=r, column=6).font = AZUL

for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("SM0", offset=-3)
wb.save(OUT); print("ok", n, "estabelecimentos")
