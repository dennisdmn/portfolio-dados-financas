# Gerador da SA3 (vendedores) — Etapa 2, padrão do gera_se4.py
# uso: python3 gera_sa3.py ZGE_gestores_v1.xlsx saida.xlsx revisao
import sys, random, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
ZGE_IN, OUT, REV = sys.argv[1], sys.argv[2], sys.argv[3]
F = "Arial"; D = datetime.date
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10); VERDE = Font(name=F, size=10, color="008000")
NEG = Font(name=F, size=10, bold=True); TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC"); FINA = PatternFill("solid", fgColor="F2F2F2")
BORDA = Border(bottom=Side(style="thin", color="BFBFBF"))
wb = Workbook(); wb.calculation.fullCalcOnLoad = True
def cab(ws, row, nomes, larg, notas):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[L(i)].width = larg[i - 1]
        t = notas.get(n); assert t, (ws.title, n)
        cm = Comment(t, "Modelo"); cm.width, cm.height = 320, 110; c.comment = cm
def wrap(ws, r1, r2, c1, c2):
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1): ws.cell(row=r, column=c).alignment = Alignment(wrap_text=True, vertical="top")
def cpf(base9):
    d1 = (sum(int(a) * b for a, b in zip(base9, range(10, 1, -1))) * 10 % 11) % 10
    s = base9 + str(d1); d2 = (sum(int(a) * b for a, b in zip(s, range(11, 1, -1))) * 10 % 11) % 10
    return s + str(d2)
random.seed(42)
CAN = [("1", "Distribuidores", 2.0), ("2", "Bares e restaurantes", 5.0), ("3", "Taproom e e-commerce", 0.0), ("4", "Exportação", 3.0)]
EST = [("0101", "Matriz Campinas", D(2018, 3, 1)), ("0102", "Filial Ribeirão Preto", D(2021, 8, 1)), ("0201", "Subsidiária São Paulo", D(2022, 4, 1))]
INT, EXT = "Interno", "Externo"
# código, nome, nome reduzido, tipo, canal, comissão %, empresa-filial, gestor, início, fornecedor reservado (SA2)
V = [("000001", "Venda direta - Taproom Campinas", "TAPROOM CAMP", INT, "3", 0, "0101", "G009", D(2018, 3, 1), ""),
 ("000002", "Venda direta - E-commerce", "ECOMMERCE", INT, "3", 0, "0201", "G011", D(2022, 4, 1), ""),
 ("000010", "Marcelo Prates Duarte", "MARCELO PRATES", INT, "1", 1.5, "0201", "G011", D(2022, 6, 1), ""),
 ("000011", "Simone Vilela Cardoso", "SIMONE VILELA", INT, "1", 1.5, "0102", "G010", D(2021, 10, 1), ""),
 ("000020", "Rafael Andrade Pimentel", "RAFAEL ANDRADE", EXT, "2", 5, "0201", "G011", D(2022, 7, 1), "000001"),
 ("000021", "Tatiane Moraes Bueno", "TATIANE MORAES", EXT, "2", 5, "0201", "G011", D(2023, 2, 1), "000002"),
 ("000022", "Diego Salgado Ferraz", "DIEGO SALGADO", INT, "2", 3, "0101", "G009", D(2018, 6, 1), ""),
 ("000023", "Priscila Nogueira Lacerda", "PRISCILA NOGUEIRA", INT, "2", 3, "0101", "G009", D(2019, 9, 2), ""),
 ("000024", "Leandro Cunha Brito", "LEANDRO CUNHA", EXT, "2", 5, "0102", "G010", D(2021, 11, 1), "000003"),
 ("000025", "Vanessa Teixeira Lopes", "VANESSA TEIXEIRA", INT, "2", 3, "0102", "G010", D(2022, 1, 3), ""),
 ("000030", "Henrique Bastos Villela", "HENRIQUE BASTOS", EXT, "4", 2, "0101", "G002", D(2019, 3, 1), "000004")]
n = len(V); last = n + 1
zsrc = load_workbook(ZGE_IN)["ZGE"]
ZR = [(r[1], r[2], r[5]) for r in zsrc.iter_rows(min_row=2, values_only=True) if r[1]]
assert len(ZR) == 18, len(ZR)

ws = wb.active; ws.title = "LEIAME"
txt = [(f"SA3 — Vendedores | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV} (aprovada pelo Dennis em 09/12/2026)", TIT),
 ("Dados 100% fictícios (nomes, CPFs com dígito válido, e-mails em domínio reservado). SA3 é tabela padrão do Protheus (A3_*); A3_Z* são campos customizados.", PRETO), ("", PRETO),
 ("Abas", NEG), ("SA3 — cadastro: um vendedor por linha. Cálculo e controle à direita.", PRETO),
 ("Premissas — canais com comissão máxima (editável), estabelecimentos (cópia da SM0), regra de pagamento da comissão (D30).", PRETO),
 ("ZGE_ref — cópia da ZGE v1 só para checagem de FK. A relação oficial SA3 × ZGE fica na silver (Etapa 5) e no Power BI (Etapa 6).", PRETO),
 ("Dicionario, Dominios, Checagens, Decisoes — como nas demais dimensões (coluna F de Decisoes é para seu comentário).", PRETO), ("", PRETO),
 ("Fonte azul = entrada | amarelo = premissa-chave | preta = fórmula | verde = cópia de outra tabela | cinza = controle", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Uso a jusante: A1_VEND (SA1), F2_VEND1 (SF2) e E3_VEND (SE3, comissões) apontam para A3_COD. A3_FORNECE aponta para a SA2 (comissão de externo paga por SE2).", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.column_dimensions["A"].width = 140

wp = wb.create_sheet("Premissas"); wp["A1"] = "Premissas da SA3"; wp["A1"].font = TIT
cab(wp, 3, ["Canal (ZCN_CODIGO)", "Canal", "Comissão máxima (%)", "Vendedores"], [20, 28, 20, 14], {
 "Canal (ZCN_CODIGO)": "Código proposto do canal (mesmos da SE4, D72).", "Canal": "Nome do canal.",
 "Comissão máxima (%)": "Teto da comissão do canal sobre o faturamento (editável). Zero = canal sem comissão (e-commerce, D30; taproom, proposta). Checagem 7.",
 "Vendedores": "Fórmula. Quantidade de vendedores no canal. Checagem 11."})
for r, (c, nm, mx) in enumerate(CAN, 4):
    wp.cell(row=r, column=1, value=c).number_format = "@"; wp.cell(row=r, column=2, value=nm)
    x = wp.cell(row=r, column=3, value=mx); x.font = AZUL; x.fill = FAMA; x.number_format = "0.0"
    wp.cell(row=r, column=4, value=f"=COUNTIFS(SA3!$F$2:$F${last},A{r})")
    for c2 in (1, 2, 4): wp.cell(row=r, column=c2).font = PRETO
wp["A9"] = "Outras premissas"; wp["A9"].font = NEG
cab(wp, 10, ["Premissa", "Valor", "Uso"], [44, 22, 90], {"Premissa": "Nome do parâmetro.", "Valor": "Valor editável.", "Uso": "Onde é usado."})
outras = [("Pagamento da comissão na baixa (A3_ALBAIXA, %)", 100, "D30: comissão paga no recebimento (Lei 4.886/65, art. 32). A3_ALEMISS = 100 − este valor. Checagem 6."),
          ("Início dos dados do modelo", D(2024, 1, 1), "Todo vendedor da v1 já está ativo antes desta data. Checagem 9."),
          ("Domínio dos e-mails fictícios", "@lupularia.example", "Sufixo obrigatório do A3_EMAIL. Checagem 3.")]
for r, (a, b, c) in enumerate(outras, 11):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    if isinstance(b, D): x.number_format = "dd/mm/yyyy"
    wp.cell(row=r, column=3, value=c).font = PRETO
PBX, PINI, PDOM = "Premissas!$B$11", "Premissas!$B$12", "Premissas!$B$13"
wp["A16"] = "Estabelecimentos (referência: SM0 v1)"; wp["A16"].font = NEG
cab(wp, 17, ["EMPFIL", "Estabelecimento", "Início da operação"], [44, 22, 90], {
 "EMPFIL": "Chave do estabelecimento (D36), cópia da SM0 v1.", "Estabelecimento": "Nome curto, cópia da SM0 v1.",
 "Início da operação": "M0_ZINIOPE. A3_ZDTINI não pode ser anterior. Checagem 9."})
for r, row in enumerate(EST, 18):
    for c, v in enumerate(row, 1):
        x = wp.cell(row=r, column=c, value=v); x.font = VERDE; x.number_format = "dd/mm/yyyy" if isinstance(v, D) else "@"
PC = lambda c: f"Premissas!${c}$4:${c}$7"; PE = lambda c: f"Premissas!${c}$18:${c}$20"

wd = wb.create_sheet("Dominios")
doms = {"A3_ZTIPO": [INT, EXT], "A3_MSBLQL": ["1", "2"], "A3_ZCANAL": [c[0] for c in CAN], "A3_ZEMPFI": [e[0] for e in EST]}
cab(wd, 1, list(doms), [12, 12, 12, 12], {k: f"Valores permitidos para {k} (lista de validação na aba SA3)." for k in doms})
DR = {}
for j, (k, v) in enumerate(doms.items(), 1):
    for i, x in enumerate(v, 2):
        wd.cell(row=i, column=j, value=x).font = AZUL; wd.cell(row=i, column=j).number_format = "@"
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(v) + 1}"

wr = wb.create_sheet("ZGE_ref"); lr = len(ZR) + 1; RR = lambda c: f"ZGE_ref!${c}$2:${c}${lr}"
cab(wr, 1, ["ZGE_CODIGO", "ZGE_NOME", "ZGE_SUPER"], [12, 32, 12], {
 "ZGE_CODIGO": "Código do gestor, cópia da ZGE v1. Aba só para checagem de FK: a relação oficial fica na silver e no Power BI.",
 "ZGE_NOME": "Nome do gestor, cópia da ZGE v1.", "ZGE_SUPER": "Superior imediato, cópia da ZGE v1. Usado para saber se o gestor é da área comercial (G002 ou subordinado)."})
for i, row in enumerate(ZR, 2):
    for c, v in enumerate(row, 1): x = wr.cell(row=i, column=c, value=v or None); x.font = VERDE; x.number_format = "@"

wz = wb.create_sheet("SA3")
cols = ["A3_FILIAL", "A3_COD", "A3_NOME", "A3_NREDUZ", "A3_ZTIPO", "A3_ZCANAL", "A3_ZEMPFI", "A3_ZGESTOR", "A3_COMIS", "A3_ALEMISS",
        "A3_ALBAIXA", "A3_CGC", "A3_EMAIL", "A3_FORNECE", "A3_LOJA", "A3_ZDTINI", "A3_ZDTFIM", "A3_MSBLQL",
        "Canal (nome)", "Gestor (nome)", "Estabelecimento",
        "Ctrl: qtd código", "Ctrl: CPF", "Ctrl: e-mail", "Ctrl: fora do domínio", "Ctrl: atributos vazios", "Ctrl: regra D30",
        "Ctrl: comissão acima do teto", "Ctrl: gestor", "Ctrl: data de início", "Ctrl: fornecedor repetido"]
dic = [("A3_FILIAL", "C", 2, "Filial dona do registro. Vazio = vendedor compartilhado por todas as filiais (D66 e padrão do Protheus).", "Vazio", "Padrão"),
 ("A3_COD", "C", 6, "Código do vendedor (chave primária). Valor gravado em A1_VEND, F2_VEND1 e E3_VEND. Faixas: 0000x taproom/e-commerce, 0001x distribuidores, 0002x bares, 0003x exportação.", "Único", "Padrão"),
 ("A3_NOME", "C", 40, "Nome do vendedor (fictício). Nos canais sem vendedor, nome do ponto de venda.", "Texto", "Padrão"),
 ("A3_NREDUZ", "C", 20, "Nome reduzido, em maiúsculas.", "Texto", "Padrão"),
 ("A3_ZTIPO", "C", 7, "Interno (empregado, recebe a comissão pela folha) ou Externo (representante autônomo, recebe por título a pagar na SE2).", "Dominios", "Customizado"),
 ("A3_ZCANAL", "C", 1, "Canal de venda do vendedor (FK para ZCN_CODIGO). Um canal por vendedor.", "FK → ZCN", "Customizado"),
 ("A3_ZEMPFI", "C", 4, "Estabelecimento de lotação (EMPFIL, D36). Define a empresa cuja comissão é despesa.", "Dominios", "Customizado"),
 ("A3_ZGESTOR", "C", 6, "Gestor comercial do vendedor (FK para ZGE_CODIGO): G002 ou subordinado a ele. Usado para metas e justificativas por gestor.", "FK → ZGE", "Customizado"),
 ("A3_COMIS", "N", 5, "Percentual de comissão sobre o faturamento líquido. Limitado pelo teto do canal (Premissas).", "0 a teto do canal", "Padrão"),
 ("A3_ALEMISS", "N", 5, "Percentual da comissão pago na emissão da nota. Zero (D30): a comissão é paga no recebimento.", "0", "Padrão"),
 ("A3_ALBAIXA", "N", 5, "Percentual da comissão pago na baixa do título. 100 (D30, Lei 4.886/65 art. 32). A3_ALEMISS + A3_ALBAIXA = 100.", "100", "Padrão"),
 ("A3_CGC", "C", 14, "CPF fictício com dígito verificador válido (11 dígitos, só números).", "Único", "Padrão"),
 ("A3_EMAIL", "C", 60, "E-mail fictício no domínio reservado .example (Premissas).", "Único", "Padrão"),
 ("A3_FORNECE", "C", 6, "Fornecedor (SA2) do vendedor externo, para pagar a comissão. Vazio nos internos. Códigos 000001–000004 reservados para a SA2.", "FK → SA2", "Padrão"),
 ("A3_LOJA", "C", 2, "Loja do fornecedor (SA2). 01 nos externos.", "01 ou vazio", "Padrão"),
 ("A3_ZDTINI", "D", 8, "Início no cargo. Não anterior à operação do estabelecimento nem posterior ao início dos dados.", "Data", "Customizado"),
 ("A3_ZDTFIM", "D", 8, "Saída. Vazio = ativo. Na v1 todos ativos (sem troca de vendedor, como na ZGE: D51).", "Data ou vazio", "Customizado"),
 ("A3_MSBLQL", "C", 1, "Registro bloqueado: 1 = sim; 2 = não.", "Dominios", "Padrão")]
EX = {"Canal (nome)": "Fórmula. Nome do canal (Premissas).", "Gestor (nome)": "Fórmula. Nome do gestor (ZGE_ref).",
 "Estabelecimento": "Fórmula. Nome do estabelecimento (Premissas, cópia da SM0).",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: CPF": "Controle. 1 se o CPF se repete ou não tem 11 dígitos. Checagem 2.",
 "Ctrl: e-mail": "Controle. 1 se o e-mail se repete ou fora do domínio fictício. Checagem 3.",
 "Ctrl: fora do domínio": "Controle. Campos fora da aba Dominios. Checagem 4.",
 "Ctrl: atributos vazios": "Controle. Obrigatórios vazios (externo exige fornecedor e loja; interno não pode ter). Checagem 5.",
 "Ctrl: regra D30": "Controle. 1 se A3_ALBAIXA ≠ valor de Premissas ou A3_ALEMISS + A3_ALBAIXA ≠ 100. Checagem 6.",
 "Ctrl: comissão acima do teto": "Controle. 1 se A3_COMIS passa do teto do canal. Checagem 7.",
 "Ctrl: gestor": "Controle. 1 se o gestor não existe na ZGE ou não é G002 nem subordinado direto. Checagem 8.",
 "Ctrl: data de início": "Controle. 1 se A3_ZDTINI vazia, posterior ao início dos dados ou anterior à operação do estabelecimento. Checagem 9.",
 "Ctrl: fornecedor repetido": "Controle. 1 se o fornecedor se repete entre vendedores. Checagem 10."}
notas = {d[0]: d[3] for d in dic}; notas.update(EX)
cab(wz, 1, cols, [8, 9, 32, 20, 9, 8, 9, 10, 9, 10, 10, 14, 36, 10, 7, 11, 11, 9, 24, 28, 22] + [12] * 10, notas)
wz.freeze_panes = "D2"
R = lambda c: f"${c}$2:${c}${last}"
for i, (cod, nome, nred, tipo, can, com, emp, ges, ini, forn) in enumerate(V, 2):
    k = i - 1; base = random.randint(10**8, 10**9 - 1)
    pn = nome.split(); em = (pn[0] + "." + pn[-1]).lower().translate(str.maketrans("áéíóúâêôãõç", "aeiouaeoaoc")) + "@lupularia.example"
    if cod == "000001": em = "taproom.campinas@lupularia.example"
    if cod == "000002": em = "ecommerce@lupularia.example"
    vals = {"B": cod, "C": nome, "D": nred, "E": tipo, "F": can, "G": emp, "H": ges, "I": com, "J": 0, "K": 100,
            "L": cpf(str(base)), "M": em, "N": forn or None, "O": "01" if forn else None, "P": ini, "R": "2"}
    for col, v in vals.items():
        c = wz[f"{col}{i}"]; c.value = v; c.font = AZUL
        c.number_format = "dd/mm/yyyy" if col == "P" else ("0.0" if col in "IJK" else "@")
    wz[f"Q{i}"].number_format = "dd/mm/yyyy"; wz[f"Q{i}"].font = AZUL
    wz[f"S{i}"] = f'=IFERROR(INDEX({PC("B")},MATCH(F{i},{PC("A")},0)),"NÃO ENCONTRADO")'
    wz[f"T{i}"] = f'=IFERROR(INDEX({RR("B")},MATCH(H{i},{RR("A")},0)),"NÃO ENCONTRADO")'
    wz[f"U{i}"] = f'=IFERROR(INDEX({PE("B")},MATCH(G{i},{PE("A")},0)),"NÃO ENCONTRADO")'
    wz[f"V{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wz[f"W{i}"] = f'=IF(OR(COUNTIFS({R("L")},L{i})>1,LEN(L{i})<>11,NOT(ISNUMBER(--L{i}))),1,0)'
    wz[f"X{i}"] = f'=IF(COUNTIFS({R("M")},M{i})>1,1,IF(RIGHT(M{i},LEN({PDOM}))={PDOM},0,1))'
    wz[f"Y{i}"] = "=" + "+".join(f'IF(COUNTIFS({DR[k2]},{c}{i})=0,1,0)' for k2, c in [("A3_ZTIPO", "E"), ("A3_ZCANAL", "F"), ("A3_ZEMPFI", "G"), ("A3_MSBLQL", "R")])
    wz[f"Z{i}"] = ("=" + "+".join(f'({c}{i}="")' for c in "BCDEFGHIJKLMPR") +
                   f'+IF(E{i}="{EXT}",(N{i}="")+(O{i}=""),(N{i}<>"")+(O{i}<>""))')
    wz[f"AA{i}"] = f'=IF(AND(K{i}={PBX},J{i}+K{i}=100),0,1)'
    wz[f"AB{i}"] = f'=IFERROR(IF(I{i}<=INDEX({PC("C")},MATCH(F{i},{PC("A")},0)),0,1),1)'
    wz[f"AC{i}"] = f'=IF(COUNTIFS({RR("A")},H{i})<>1,1,IF(OR(H{i}="G002",IFERROR(INDEX({RR("C")},MATCH(H{i},{RR("A")},0)),"")="G002"),0,1))'
    wz[f"AD{i}"] = f'=IF(P{i}="",1,IF(P{i}>={PINI},1,IF(AND(Q{i}<>"",Q{i}<P{i}),1,IFERROR(IF(P{i}<INDEX({PE("C")},MATCH(G{i},{PE("A")},0)),1,0),1))))'
    wz[f"AE{i}"] = f'=IF(N{i}="",0,IF(COUNTIFS({R("N")},N{i})>1,1,0))'
    for c in range(19, 32): wz.cell(row=i, column=c).font = PRETO
    for c in range(22, 32): wz.cell(row=i, column=c).fill = FINA
    for c in range(1, 19): wz.cell(row=i, column=c).border = BORDA
for k2, col in [("A3_ZTIPO", "E"), ("A3_ZCANAL", "F"), ("A3_ZEMPFI", "G"), ("A3_MSBLQL", "R")]:
    dv = DataValidation(type="list", formula1="=" + DR[k2], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref = f"A1:{L(len(cols))}{last}"

wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Descrição", "Valores / regra", "Origem"], [14, 6, 6, 110, 18, 14], {
 "Campo": "Nome do campo na SA3.", "Tipo": "C = caractere; N = numérico; D = data.", "Tam.": "Tamanho proposto (SX3).", "Descrição": "Significado do campo.",
 "Valores / regra": "Valores permitidos ou regra.", "Origem": "Padrão do Protheus ou Customizado (Z). Nomes dos campos padrão conforme o dicionário do Protheus; tamanhos são propostos e não foram conferidos no SX3."})
for r, row in enumerate(dic, 2):
    for c, v in enumerate(row, 1): wdi.cell(row=r, column=c, value=v).font = PRETO
wrap(wdi, 2, len(dic) + 1, 4, 4)

wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 62, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com as abas SA3 e Premissas: casos que falham.",
 "Esperado": "Valor esperado (entrada).", "Status": "OK = igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.", "Como ler": "O que significa e o que corrigir."})
Z = lambda c: f"SA3!{R(c)}"
chk = [("Código do vendedor único (PK)", f'=COUNTIFS({Z("V")},">1")', "Códigos repetidos."),
 ("CPF único com 11 dígitos", f'=SUM({Z("W")})', "CPF repetido ou mal formatado."),
 ("E-mail único e no domínio fictício", f'=SUM({Z("X")})', "E-mail repetido ou fora de .example."),
 ("Valores dentro dos domínios", f'=SUM({Z("Y")})', "Valores fora das listas da aba Dominios."),
 ("Atributos obrigatórios preenchidos (externo com fornecedor)", f'=SUM({Z("Z")})', "Campo vazio; externo sem fornecedor ou interno com fornecedor."),
 ("Regra D30: comissão paga na baixa (100%) e nada na emissão", f'=SUM({Z("AA")})', "A3_ALBAIXA diferente de Premissas ou soma diferente de 100."),
 ("Comissão dentro do teto do canal", f'=SUM({Z("AB")})', "Comissão maior que o teto de Premissas; canal sem comissão com percentual."),
 ("Gestor existe na ZGE e é G002 ou subordinado direto", f'=SUM({Z("AC")})', "Gestor inexistente ou fora da área comercial."),
 ("Data de início entre a operação do estabelecimento e o início dos dados", f'=SUM({Z("AD")})', "Vendedor que entra depois de 01/2024 ou antes da operação."),
 ("Fornecedor (externo) sem repetição", f'=SUM({Z("AE")})', "Mesmo fornecedor em dois vendedores."),
 ("Todo canal tem ao menos um vendedor", "=COUNTIFS(Premissas!$D$4:$D$7,0)", "Canal sem vendedor: não há quem receba a venda."),
]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1); wk.cell(row=r, column=2, value=t); wk.cell(row=r, column=3, value=f)
    wk.cell(row=r, column=4, value=0).font = AZUL; wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")'); wk.cell(row=r, column=6, value=como)
r0 = len(chk) + 2
for k, (t, como) in enumerate([("Todo A3_FORNECE existe na SA2", "Entra com a SA2 (fornecedores)."), ("Toda A1_VEND (SA1) existe na SA3", "Entra com a SA1 (próxima dimensão).")]):
    wk.cell(row=r0 + k, column=1, value=r0 + k - 1); wk.cell(row=r0 + k, column=2, value=t); wk.cell(row=r0 + k, column=5, value="ALERTA"); wk.cell(row=r0 + k, column=6, value=como)
r = r0 + 3
wk.cell(row=r, column=2, value="Resumo").font = NEG; wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")'); wk.cell(row=r, column=4, value="erros")
for k, (t, f) in enumerate([("Vendedores (total)", f'=COUNTA({Z("B")})'), ("Internos", f'=COUNTIFS({Z("E")},"{INT}")'), ("Externos", f'=COUNTIFS({Z("E")},"{EXT}")')], 1):
    wk.cell(row=r + k, column=2, value=t); wk.cell(row=r + k, column=3, value=f)
for row in wk.iter_rows(min_row=2):
    for c in row:
        if c.value is not None and c.column != 4: c.font = PRETO
wrap(wk, 2, r + 3, 2, 2); wrap(wk, 2, r + 3, 6, 6)

wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 55, 38, 70, 14, 40], {
 "#": "Número da decisão (ID D73+ atribuído na aprovação).", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis); entrada livre."})
dec = [("11 vendedores: 2 pontos de venda direta (taproom e e-commerce), 2 key accounts de distribuidores, 6 de bares (3 externos, 3 internos) e 1 agente de exportação", "Um vendedor por cliente", "Cobre os 4 canais da D03 com carteira pequena; os clientes da SA1 são distribuídos entre eles."),
 ("SA3 compartilhada (A3_FILIAL vazio), com A3_ZEMPFI para a empresa de lotação", "SA3 por filial", "Mesmo critério de CT1, CTT, ZGE, SB1 e SE4; a silver separa por EMPFIL."),
 ("Comissão paga no recebimento: A3_ALEMISS = 0 e A3_ALBAIXA = 100 (D30), com a soma verificada por checagem", "Comissão na emissão", "D30 já aprovada; a despesa é lançada no faturamento (competência) e o passivo 210601004 baixa no recebimento."),
 ("Teto de comissão por canal em Premissas: distribuidores 2%, bares 5%, exportação 3%; taproom e e-commerce 0%", "Comissão única", "Percentuais fictícios de mercado, premissa editável. Taproom 0% é proposta (D30 só cita o e-commerce)."),
 ("Interno recebe a comissão pela folha (3%); externo é representante autônomo e recebe por título na SE2, com A3_FORNECE/A3_LOJA (códigos 000001–000004 reservados para a SA2)", "Todos como fornecedor", "Reproduz a prática: representante é fornecedor, empregado não. Evita criar a SA2 antes da hora."),
 ("Gestor comercial em A3_ZGESTOR (FK ZGE), restrito a G002 e seus subordinados diretos (G009, G010, G011)", "Sem gestor no vendedor", "Metas e justificativas de desvio por gestor (ZGE). Não usa A3_GEREN do Protheus, que aponta para outro vendedor."),
 ("Um canal por vendedor (A3_ZCANAL); cliente de outro canal usa outro vendedor", "Vendedor em vários canais", "Mantém canal na venda coerente com a classe de valor (D25) sem tabela de relação."),
 ("CPF fictício com dígito válido; e-mail em lupularia.example; sem troca de vendedor em 2024–2026", "Histórico de carteira (troca de vendedor)", "Mesmo critério de dados pessoais (D52) e de histórico (D51). Troca de vendedor pode entrar como evento de cenário depois."),
 ("Aba ZGE_ref = cópia da ZGE v1 só para checagem de FK; relação oficial na silver (Etapa 5) e no Power BI (Etapa 6)", "Testar a FK só no Python", "Padrão já aprovado para as abas _ref (D45).")]
for r, (a, b, c) in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1)
    for col, v in enumerate((a, b, c, f"Aprovada (Dennis, 09/12/2026; D{71 + r})"), 2): wdc.cell(row=r, column=col, value=v)
    for col in range(1, 6): wdc.cell(row=r, column=col).font = PRETO
    wdc.cell(row=r, column=6).font = AZUL
wrap(wdc, 2, len(dec) + 1, 2, 4)
for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("SA3", offset=-4)
wb.save(OUT); print("ok", n, wb.sheetnames)
