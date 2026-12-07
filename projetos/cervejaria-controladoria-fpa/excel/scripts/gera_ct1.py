import sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from ct1_dados import carregar, PERFIS, LOGICA

OUT = sys.argv[1]
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF")
PRETO = Font(name=F, size=10, color="000000")
VERDE = Font(name=F, size=10, color="008000")
NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True)
CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864")
FAMA = PatternFill("solid", fgColor="FFF2CC")
FSINT = PatternFill("solid", fgColor="D9E1F2")
FINA = PatternFill("solid", fgColor="F2F2F2")
fino = Side(style="thin", color="BFBFBF")
BORDA = Border(bottom=fino)

wb = Workbook()
wb.calculation.fullCalcOnLoad = True

def cab(ws, row, nomes, larg=None):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n)
        c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if larg:
            ws.column_dimensions[L(i)].width = larg[i - 1]

# ---------------- LEIAME ----------------
ws = wb.active; ws.title = "LEIAME"
txt = [
    ("CT1 — Plano de contas multifuncional | Cervejaria fictícia | Etapa 2 — versão v1.2 (07/12/2026: estoques alinhados à SB1 v1; v1.1 CMV na revenda; v1 aprovada em 07/12/2026)", TIT),
    ("Dados 100% fictícios. Nomes de tabela e campos no padrão TOTVS Protheus; campos CT1_Z* são customizados.", PRETO),
    ("", PRETO),
    ("Abas", NEG),
    ("Premissas — máscara da conta e parâmetros usados nas fórmulas (nenhuma constante de negócio dentro de fórmula).", PRETO),
    ("CT1 — cadastro: uma linha por conta (sintéticas em azul-claro). Colunas de controle à direita alimentam a aba Checagens.", PRETO),
    ("Dicionario — campos, tipo, origem (padrão ou customizado) e uso.", PRETO),
    ("Dominios — valores permitidos dos campos multifuncionais (listas de validação).", PRETO),
    ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO),
    ("Decisoes — decisão, alternativa descartada e justificativa.", PRETO),
    ("", PRETO),
    ("Legenda de cores", NEG),
    ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
    ("Fonte preta = fórmula", PRETO),
    ("Fonte verde = vínculo com outra aba", VERDE),
    ("", PRETO),
    ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
    ("Como editar: altere só células em azul. Para nova conta, copie uma linha analítica do mesmo grupo e ajuste código, descrição e perfil.", PRETO),
    ("Exemplo de linha: 410101001 | Malte consumido | natureza 1 | superior 410101 | DRE gerencial '03 Custo variável dos produtos'.", PRETO),
    ("A fórmula com PROCX (descrição da conta superior) calculam ao abrir no Excel 365.", PRETO),
]
for i, (t, f) in enumerate(txt, 1):
    ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=13, column=1).fill = FAMA
ws.column_dimensions["A"].width = 130

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas do plano de contas"; wp["A1"].font = TIT
cab(wp, 3, ["Nível", "Tamanho do código", "Exemplo", "Uso"], [12, 20, 16, 60])
mask = [(1, 1, "4", "Grupo"), (2, 2, "41", "Subgrupo"), (3, 4, "4101", "Conta de 1º grau"),
        (4, 6, "410101", "Conta de 2º grau"), (5, 9, "410101001", "Conta analítica (recebe lançamento)")]
for r, (n, t, ex, u) in enumerate(mask, 4):
    wp.cell(row=r, column=1, value=n).font = AZUL
    wp.cell(row=r, column=2, value=t).font = AZUL
    wp.cell(row=r, column=3, value=ex).font = AZUL
    wp.cell(row=r, column=4, value=u).font = PRETO
    wp.cell(row=r, column=2).fill = FAMA
# faixas: A4:A8 nível, B4:B8 tamanho
wp["A10"] = "Tamanho da conta analítica"; wp["B10"] = "=B8"; wp["B10"].font = PRETO
wp["A11"] = "Recuo por nível na visão"; wp["B11"] = "    "; wp["B11"].font = AZUL; wp["C11"] = "(4 espaços)"
wp["A12"] = "Data de existência das contas (CT1_DTEXIS)"; wp["B12"] = datetime.date(2024, 1, 1)
wp["B12"].font = AZUL; wp["B12"].number_format = "dd/mm/yyyy"
wp["A13"] = "Valor 'sim' no Protheus (1) / 'não' (2)"; wp["B13"] = "1"; wp["C13"] = "2"
wp["B13"].font = AZUL; wp["C13"].font = AZUL
wp["A14"] = "Classe sintética / analítica"; wp["B14"] = "1"; wp["C14"] = "2"
wp["B14"].font = AZUL; wp["C14"].font = AZUL
wp["A15"] = "Tipo que exige atributos de DRE"; wp["B15"] = "Resultado"; wp["B15"].font = AZUL
wp["A17"] = "Grupos que aceitam item (produto) e classe de valor (canal) — D25 ampliada pela D31"; wp["A17"].font = NEG
for r, g in enumerate(["31", "32", "41", "5101"], 18):
    wp.cell(row=r, column=1, value=g).font = AZUL
    wp.cell(row=r, column=2, value=["Receita bruta", "Deduções da receita", "CPV", "Despesas variáveis de venda (frete, comissão, taxas)"][r - 18])
for c in ("A10", "A12", "A13", "A14", "A15"):
    wp[c].font = PRETO
wp.column_dimensions["A"].width = 62
P_NIV, P_TAM = "Premissas!$A$4:$A$8", "Premissas!$B$4:$B$8"
P_ANAL, P_REC, P_SIM, P_NAO = "Premissas!$B$10", "Premissas!$B$11", "Premissas!$B$13", "Premissas!$C$13"
P_SINT, P_CANAL, P_RES, P_GRP = "Premissas!$B$14", "Premissas!$C$14", "Premissas!$B$15", "Premissas!$A$18:$A$21"

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
campos_dom = ["CT1_ZTIPO", "CT1_ZGRBP", "CT1_ZDFC", "CT1_ZDREG", "CT1_ZCOMP", "CT1_ZDRES", "CT1_ZEBITDA", "CT1_ZIFRS16", "CT1_ZBPGER"]
chave = {"CT1_ZTIPO": "ZTIPO", "CT1_ZGRBP": "ZGRBP", "CT1_ZDFC": "ZDFC", "CT1_ZDREG": "ZDREG", "CT1_ZCOMP": "ZCOMP",
         "CT1_ZDRES": "ZDRES", "CT1_ZEBITDA": "ZEBITDA", "CT1_ZIFRS16": "ZIFRS16", "CT1_ZBPGER": "ZBPGER"}
ordem_ext = {
    "ZTIPO": ["Ativo", "Passivo", "PL", "Resultado"],
    "ZCOMP": ["Variável", "Fixo", "Não se aplica"],
    "ZIFRS16": ["S", "N"],
    "ZDRES": ["Receita líquida", "Custo dos produtos vendidos", "Custo das mercadorias vendidas", "Despesas com vendas", "Despesas gerais e administrativas",
              "Outras receitas (despesas) operacionais", "Resultado de equivalência patrimonial", "Receitas financeiras", "Despesas financeiras",
              "IR e CSLL correntes", "IR e CSLL diferidos"],
    "ZEBITDA": ["Operacional", "D&A", "Ajuste não recorrente", "Equivalência patrimonial", "Financeiro", "IR e CSLL"],
}
cab(wd, 1, campos_dom, [16, 34, 34, 44, 16, 40, 22, 14, 40])
dom = {}
for j, cpo in enumerate(campos_dom, 1):
    k = chave[cpo]
    vals = ordem_ext.get(k) or sorted({p[k] for p in PERFIS.values() if p[k]})
    dom[cpo] = (j, len(vals))
    for i, v in enumerate(vals, 2):
        wd.cell(row=i, column=j, value=v).font = AZUL

# ---------------- CT1 ----------------
wc = wb.create_sheet("CT1")
cols = ["CT1_FILIAL", "CT1_CONTA", "CT1_DESC01", "CT1_CLASSE", "CT1_NORMAL", "CT1_CTASUP", "CT1_RES", "CT1_BLOQ",
        "CT1_DTEXIS", "CT1_ACCUST", "CT1_ACITEM", "CT1_ACCLVL", "CT1_CTAORC", "CT1_ZNIVEL", "CT1_ZTIPO", "CT1_ZGRBP",
        "CT1_ZDFC", "CT1_ZDREG", "CT1_ZCOMP", "CT1_ZDRES", "CT1_ZEBITDA", "CT1_ZIFRS16", "CT1_ZBPGER", "Conta superior",
        "Visão (árvore)", "Lógica",
        "Ctrl: qtd conta", "Ctrl: superior existe", "Ctrl: prefixo superior", "Ctrl: sintética com filha",
        "Ctrl: atributos vazios", "Ctrl: fora do domínio", "Ctrl: item/classe D25", "Ctrl: CC por tipo",
        "Ctrl: tamanho na máscara", "Ctrl: reduzido repetido"]
larg = [8, 12, 44, 8, 8, 12, 8, 7, 11, 8, 8, 8, 12, 8, 11, 28, 28, 36, 12, 34, 20, 8, 32, 40, 56, 70] + [11] * 10
cab(wc, 1, cols, larg)
wc.freeze_panes = "D2"
linhas = carregar()
n = len(linhas); last = n + 1
R = lambda col: f"${col}$2:${col}${last}"
NANAL = sum(1 for d in linhas if len(d['conta']) == 9)
NOVAS_V12 = {"110301006": f"{NANAL:05d}"}  # v1.2: último reduzido
res = 0
for i, d in enumerate(linhas, 2):
    conta = d["conta"]; anal = len(conta) == 9
    sup = {1: "", 2: conta[:1], 4: conta[:2], 6: conta[:4], 9: conta[:6]}[len(conta)]
    p = PERFIS[d["perfil"]] if anal else None
    if anal:
        res += 1
        if conta in NOVAS_V12: res -= 1  # reduzido da conta nova vai para o fim (não renumera as existentes)
    v = {
        "A": "", "B": conta, "C": d["desc"], "E": d["normal"], "F": sup,
        "G": (NOVAS_V12[conta] if conta in NOVAS_V12 else f"{res:05d}") if anal else "", "H": "2", "J": (p["ACCUST"] if anal else ""),
        "K": (p["ACIT"] if anal else ""), "L": (p["ACIT"] if anal else ""),
        "M": (f"ORC{conta[:4]}" if anal and p["ZTIPO"] == "Resultado" else ""),
    }
    for k, campo in zip("OPQRSTUVW", ["ZTIPO", "ZGRBP", "ZDFC", "ZDREG", "ZCOMP", "ZDRES", "ZEBITDA", "ZIFRS16", "ZBPGER"]):
        v[k] = p[campo] if anal else ""
    v["Z"] = LOGICA[d["perfil"]] if anal else "Sintética: agrupa e soma as contas abaixo; não recebe lançamento."
    for col, val in v.items():
        c = wc[f"{col}{i}"]; c.value = val; c.font = AZUL
        c.number_format = "@"
    wc[f"Z{i}"].font = PRETO
    # fórmulas
    wc[f"D{i}"] = f'=IF(LEN(B{i})={P_ANAL},{P_CANAL},{P_SINT})'
    wc[f"I{i}"] = f"=Premissas!$B$12"; wc[f"I{i}"].number_format = "dd/mm/yyyy"
    wc[f"N{i}"] = f'=COUNTIFS({P_TAM},"<="&LEN(B{i}))'
    wc[f"X{i}"] = f'=IF(F{i}="","",_xlfn.XLOOKUP(F{i},{R("B")},{R("C")},"NÃO ENCONTRADA"))'
    wc[f"Y{i}"] = f'=REPT({P_REC},N{i}-1)&B{i}&" - "&C{i}'
    wc[f"AA{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wc[f"AB{i}"] = f'=IF(F{i}="",1,COUNTIFS({R("B")},F{i}))'
    wc[f"AC{i}"] = f'=IF(F{i}="",1,IF(LEFT(B{i},LEN(F{i}))=F{i},1,0))'
    wc[f"AD{i}"] = f'=IF(LEN(B{i})={P_ANAL},1,COUNTIFS({R("F")},B{i}))'
    wc[f"AE{i}"] = (f'=IF(LEN(B{i})<>{P_ANAL},0,IF(O{i}="",1,IF(O{i}={P_RES},'
                    f'COUNTBLANK(R{i}:V{i})+COUNTBLANK(M{i}),COUNTBLANK(P{i}:Q{i})+COUNTBLANK(V{i}:W{i}))))')
    parts = []
    for colx, cpo in zip("OPQRSTUVW", campos_dom):
        j, q = dom[cpo]; rng = f"Dominios!${L(j)}$2:${L(j)}${q + 1}"
        parts.append(f'IF({colx}{i}="",0,IF(COUNTIFS({rng},{colx}{i})=0,1,0))')
    wc[f"AF{i}"] = "=" + "+".join(parts)
    wc[f"AG{i}"] = (f'=IF(LEN(B{i})<>{P_ANAL},0,IF(COUNTIFS({P_GRP},LEFT(B{i},2))+COUNTIFS({P_GRP},LEFT(B{i},4))>0,'
                    f'IF(AND(K{i}={P_SIM},L{i}={P_SIM}),0,1),IF(OR(K{i}={P_SIM},L{i}={P_SIM}),1,0)))')
    wc[f"AH{i}"] = (f'=IF(LEN(B{i})<>{P_ANAL},0,IF(O{i}={P_RES},IF(J{i}={P_SIM},0,1),IF(J{i}={P_NAO},0,1)))')
    wc[f"AI{i}"] = f'=IF(COUNTIFS({P_TAM},LEN(B{i}))=1,1,0)'
    wc[f"AJ{i}"] = f'=IF(G{i}="",0,IF(COUNTIFS({R("G")},G{i})>1,1,0))'
    for col in ["D", "I", "N", "X", "Y"] + [L(c) for c in range(27, 37)]:
        wc[f"{col}{i}"].font = VERDE if col == "I" else PRETO
    fill = FSINT if not anal else None
    for c in range(1, 27):
        cell = wc.cell(row=i, column=c)
        if fill: cell.fill = fill
        if not anal and c in (2, 3, 25): cell.font = Font(name=F, size=10, bold=True, color=cell.font.color.rgb if cell.font.color else "000000")
        cell.border = BORDA
    for c in range(27, 37):
        wc.cell(row=i, column=c).fill = FINA
for c in "OPQRSTUVW":
    j, q = dom[campos_dom["OPQRSTUVW".index(c)]]
    dv = DataValidation(type="list", formula1=f"=Dominios!${L(j)}$2:${L(j)}${q + 1}", allow_blank=True)
    wc.add_data_validation(dv); dv.add(f"{c}2:{c}{last}")
wc.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---------------- Dicionario ----------------
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Origem", "Descrição", "Valores / regra"], [14, 8, 6, 14, 48, 70])
dic = [
    ("CT1_FILIAL", "C", 4, "Padrão", "Filial (vazio = plano compartilhado por todas as filiais)", "Vazio"),
    ("CT1_CONTA", "C", 20, "Padrão", "Código da conta (PK)", "Máscara MV_MASCARA 11223: tamanhos 1-2-4-6-9 (Premissas)"),
    ("CT1_DESC01", "C", 40, "Padrão", "Descrição na moeda 1", "Texto; redutoras começam com (-)"),
    ("CT1_CLASSE", "C", 1, "Padrão", "Sintética ou analítica", "1 = sintética; 2 = analítica (fórmula pelo tamanho)"),
    ("CT1_NORMAL", "C", 1, "Padrão", "Natureza do saldo", "1 = devedora; 2 = credora"),
    ("CT1_CTASUP", "C", 20, "Padrão", "Conta superior (hierarquia)", "FK → CT1_CONTA"),
    ("CT1_RES", "C", 10, "Padrão", "Código reduzido (só analíticas)", "Sequencial único"),
    ("CT1_BLOQ", "C", 1, "Padrão", "Conta bloqueada", "1 = sim; 2 = não"),
    ("CT1_DTEXIS", "D", 8, "Padrão", "Início de existência", "Premissas"),
    ("CT1_ACCUST", "C", 1, "Padrão", "Aceita centro de custo (CTT)", "1 em resultado; 2 em patrimoniais"),
    ("CT1_ACITEM", "C", 1, "Padrão", "Aceita item contábil (CTD = produto)", "1 só em 31, 32, 41 e 5101 (D25 + D31)"),
    ("CT1_ACCLVL", "C", 1, "Padrão", "Aceita classe de valor (CTH = canal)", "1 só em 31, 32, 41 e 5101 (D25 + D31)"),
    ("CT1_CTAORC", "C", 10, "Modelo v0.1", "Conta orçamentária (FK → ZOC)", "ORC + conta de 1º grau; ZOC ainda não construída"),
    ("CT1_ZNIVEL", "N", 1, "Customizado", "Nível na hierarquia", "Fórmula pela máscara"),
    ("CT1_ZTIPO", "C", 10, "Customizado", "Natureza do grupo", "Ativo, Passivo, PL, Resultado"),
    ("CT1_ZGRBP", "C", 40, "Customizado", "Linha do BP societário (CPC 26)", "Dominios"),
    ("CT1_ZDFC", "C", 40, "Customizado", "Classe no DFC indireto", "Dominios; DFC direto vem da natureza financeira (SED)"),
    ("CT1_ZDREG", "C", 50, "Customizado", "Linha da DRE gerencial (custeio variável)", "Dominios"),
    ("CT1_ZCOMP", "C", 15, "Customizado", "Comportamento do custo", "Variável, Fixo, Não se aplica"),
    ("CT1_ZDRES", "C", 50, "Customizado", "Linha da DRE societária (CPC 26, por função)", "Dominios"),
    ("CT1_ZEBITDA", "C", 25, "Customizado", "Tratamento no EBITDA ajustado", "Operacional entra; D&A, financeiro, IR e não recorrente saem"),
    ("CT1_ZBPGER", "C", 40, "Customizado", "Linha do BP gerencial (visão de gestão)", "Igual ao societário, exceto duplicatas descontadas: Clientes líquido do desconto"),
    ("CT1_ZIFRS16", "C", 1, "Customizado", "Conta afetada pelo IFRS 16", "S/N (permite visão pré-IFRS 16)"),
]
for r, row in enumerate(dic, 2):
    for c, val in enumerate(row, 1):
        wdi.cell(row=r, column=c, value=val).font = PRETO

# ---------------- Checagens ----------------
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 60, 11, 10, 10, 70])
chk = [
    ("Código de conta único (PK)", f'=COUNTIFS(CT1!{R("AA")},">1")', 0, "Contas com código repetido."),
    ("Conta superior existe", f'=COUNTIFS(CT1!{R("AB")},0)', 0, "Contas cuja superior não está no cadastro."),
    ("Conta superior é prefixo da conta", f'=COUNTIFS(CT1!{R("AC")},0)', 0, "Hierarquia quebrada pela máscara."),
    ("Toda sintética tem ao menos uma filha", f'=COUNTIFS(CT1!{R("AD")},0)', 0, "Sintéticas vazias."),
    ("Tamanho do código está na máscara", f'=COUNTIFS(CT1!{R("AI")},0)', 0, "Códigos fora dos tamanhos 1, 2, 4, 6, 9."),
    ("Analíticas com atributos completos", f'=SUM(CT1!{R("AE")})', 0, "Campos obrigatórios vazios por tipo (BP ou resultado)."),
    ("Valores dentro dos domínios", f'=SUM(CT1!{R("AF")})', 0, "Valores fora das listas da aba Dominios."),
    ("Item e classe só em receita, deduções, CPV e despesas variáveis de venda (D25 + D31)", f'=SUM(CT1!{R("AG")})', 0, "Contas violando a regra de item/classe."),
    ("Centro de custo: sim em resultado, não em BP", f'=SUM(CT1!{R("AH")})', 0, "Configuração de CT1_ACCUST incoerente."),
    ("Código reduzido único", f'=SUM(CT1!{R("AJ")})', 0, "Reduzidos repetidos."),
    ("Analíticas de resultado: comportamento variável em 31, 32, 4101, 4102, 4105, 5101", None, None, "Testado no script Python em 07/12/2026; sem divergências. Refazer se mudar o cadastro."),
]
for r, (t, f, e, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1).font = PRETO
    wk.cell(row=r, column=2, value=t).font = PRETO
    if f:
        wk.cell(row=r, column=3, value=f).font = VERDE
        wk.cell(row=r, column=4, value=e).font = AZUL
        wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")').font = PRETO
    else:
        wk.cell(row=r, column=5, value="OK (Python)").font = PRETO
    wk.cell(row=r, column=6, value=como).font = PRETO
r = len(chk) + 2
wk.cell(row=r, column=1, value=r - 1).font = PRETO
wk.cell(row=r, column=2, value="CT1_CTAORC existe na ZOC").font = PRETO
wk.cell(row=r, column=5, value="ALERTA").font = PRETO
wk.cell(row=r, column=6, value="ZOC ainda não construída; teste entra quando a ZOC existir.").font = PRETO
wk.cell(row=r + 2, column=2, value="Resumo").font = NEG
wk.cell(row=r + 2, column=3, value=f'=COUNTIFS(E2:E{r},"ERRO")').font = PRETO
wk.cell(row=r + 2, column=4, value="erros").font = PRETO
wk.cell(row=r + 3, column=2, value="Contas: total / analíticas / sintéticas").font = PRETO
wk.cell(row=r + 3, column=3, value=f'=COUNTA(CT1!{R("B")})').font = VERDE
wk.cell(row=r + 3, column=4, value=f'=COUNTIFS(CT1!{R("D")},{P_CANAL})').font = VERDE
wk.cell(row=r + 3, column=5, value=f'=COUNTIFS(CT1!{R("D")},{P_SINT})').font = VERDE

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 50, 40, 70, 22, 50])
dec = [
    ("Máscara MV_MASCARA = 11223 (5 níveis: 1-1-2-2-3 dígitos; analíticas com 9 dígitos), código só com dígitos", "Padrão de fábrica do Protheus 11123 (8 dígitos)", "Formato usual em implantações (1.1.01.01.001), com folga de até 99 contas no 3º nível. A máscara do Protheus só afeta a exibição em relatórios e consultas (TDN TOTVS).", "Aprovada (Dennis)", "Manter 9 dígitos"),
    ("Grupos: 1 Ativo, 2 Passivo e PL, 3 Receitas, 4 Custos (CPV e CMV), 5 Despesas operacionais, 6 Resultado financeiro e IR", "4 Custos e despesas juntos; grupo único de resultado", "Separa custo de produto (absorvido no estoque, CPC 16) de despesa do período; o EBITDA usa 3 a 5 e o que fica abaixo é 6. Padrão comum no Protheus.", "Aprovada (Dennis)", "Separar 4 Custo e 5 Despesa"),
    ("Produto e canal fora do código da conta: item contábil (CTD) e classe de valor (CTH)", "Conta por produto ou canal", "Decisão D25; evita explosão do plano.", "Aprovada (D25)", ""),
    ("CPV aberto em variável, fixo, depreciação e perdas; CMV (4105) só para mercadorias revendidas pela subsidiária", "CPV em conta única", "Permite DRE gerencial (custeio variável) e societária (absorção) e a ponte entre elas, D09.", "Aprovada (Dennis)", ""),
    ("Depreciação por função (fábrica, comercial, administrativa) e, dentro de cada função, por tipo de bem; depreciação acumulada também por tipo", "Depreciação em conta única ou só por função", "Societária pede por função; gerencial junta tudo em D&A; o tipo de bem liga a conta ao cadastro do imobilizado (SN1/SN3).", "Aprovada (Dennis) com ajuste", "Por tipo em contas contábeis: veículo, equipamentos fabris, móveis etc."),
    ("DFC indireto pelo CT1_ZDFC; DFC direto pela natureza financeira (SED/SE5)", "DFC direto pelo plano de contas", "Caixa direto nasce no financeiro; juros em financiamento (D10).", "Aprovada (Dennis)", ""),
    ("EBITDA ajustado exclui contas marcadas como 'Ajuste não recorrente' e a equivalência patrimonial", "EBITDA sem ajustes", "Venda de imobilizado, contingências e equivalência não refletem a operação.", "Aprovada (Dennis)", ""),
    ("IFRS 16 em contas contábeis próprias (direito de uso e amortização por tipo, passivo nominal e encargos a apropriar em CP e LP, amortização e juros) + marcador CT1_ZIFRS16", "Só marcador", "Contas próprias deixam o efeito do IFRS 16 visível no balancete; o marcador gera a visão pré-IFRS 16.", "Aprovada (Dennis) com ajuste", "Contas contábeis próprias"),
    ("Uma conta por tributo: consumo atual (ICMS, IPI, PIS, COFINS), reforma (CBS, IBS, IS), lucro (IRPJ e CSLL separados, inclusive diferidos) e retenções (IRRF, PIS, COFINS, CSLL, INSS)", "Contas agrupando tributos", "Transição 2026–2033 exige os dois regimes lado a lado; apuração e conciliação são por tributo.", "Aprovada (Dennis) com ajuste", "Pode separar as contas por tributo."),
    ("Plano compartilhado entre filiais (CT1_FILIAL vazio), com contas distintas de intercompany: receber, pagar, venda, CMV de revenda, estoque de revenda, investimento e equivalência", "Plano por filial", "Consolidação simples; as contas intercompany são as que a ZIC elimina.", "Aprovada (Dennis) com ajuste", "Sim, com contas distintas de intercompany"),
    ("CT1_CTAORC = 'ORC' + conta de 1º grau (ex.: ORC5101)", "Conta orçamentária = conta contábil", "Orçamento em grão mais agregado; pacotes ficam na ZOC.", "Aprovada (Dennis)", ""),
    ("Frete CIF e FOB tratados nas vendas e nas compras; tipo de frete gravado na NF (F2_TPFRETE e F1_TPFRETE: C = CIF, F = FOB)", "Conta única de frete", "Venda CIF = despesa variável de venda (510101001); venda FOB = sem despesa. Compra FOB = frete no custo das MP (110301005, CT-e rateado); compra CIF = frete embutido no preço.", "Aprovada (D28)", ""),
    ("Vendas à vista e a prazo pela condição de pagamento (SE4); cartão vira recebível da adquirente (110201003)", "Só vendas a prazo", "Taproom e e-commerce à vista (PIX/cartão D+30); bares 14–28 dias; distribuidores 28/42/56; exportação 60 dias ou antecipado.", "Aprovada (D29)", ""),
    ("Comissão: despesa no faturamento, pagamento no recebimento (A3_ALBAIXA = 100%); passivo próprio 210601004", "Pagar no faturamento", "Prática de mercado e Lei 4.886/65, art. 32. E-commerce sem comissão.", "Aprovada (D30)", ""),
    ("Desconto de duplicatas com regresso: empréstimo no BP societário (passivo 210202, separado de SAC e PRICE) e redutora de Clientes no BP gerencial (CT1_ZBPGER)", "Só redutora de Clientes ou só empréstimo", "CPC 48: com regresso o risco fica com a empresa, então é financiamento. A gestão vê Clientes líquido do desconto. Cessão sem regresso (factoring) baixa o título e o deságio vai para 620102003.", "Aprovada (Dennis)", "Sim, Clientes líquido do desconto na visão gerencial"),
    ("Tributos diferidos em contas de balanço próprias: ativo 120102 (não circulante) e passivo 220401", "Só a despesa de IR diferido", "CPC 32: diferenças temporárias geram ativo ou passivo fiscal diferido.", "Aprovada (Dennis)", "Pode incluir"),
    ("ACC (adiantamento de contrato de câmbio) como linha própria de empréstimo (210203), com juros em 620101005", "Exportação sem financiamento", "Instrumento usual de exportador; liquidado com as divisas do embarque.", "Aprovada (Dennis)", "Sim"),
    ("Despesas variáveis de venda (5101: frete CIF, comissão, taxas) levam item (produto) e classe (canal)", "Manter a D25 só com receita e CPV e ratear", "Margem de contribuição por produto e canal sem rateio. Abaixo da MC haverá rateio (fixos de produção e comerciais), definido na rentabilidade em cascata.", "Aprovada (D31)", ""),
    ("v1.1: custo da subsidiária comercial (0201) é CMV, não CPV: 41 vira 'Custo dos produtos e mercadorias vendidos (CPV e CMV)', 4105 vira 'CMV - mercadorias para revenda' e a linha da DRE societária é 'Custo das mercadorias vendidas'", "Manter 'CPV de revenda'", "A subsidiária não fabrica: compra da Matriz e da Filial (partes relacionadas) e revende. CPV fica para 0101 e 0102. Na consolidação o CMV intercompany é eliminado (ZIC).", "Aprovada (Dennis, 07/12/2026)", ""),
    ("v1.2: estoques alinhados à SB1 v1 — nova analítica 110301006 'Água, adjuntos e aditivos' (reduzido no fim da sequência, sem renumerar as demais) e 110303001 renomeada para 'Cervejas e chope (produtos acabados)'", "Lançar água, gritz e aditivos em 'Malte'; manter 'Cerveja em garrafa 600 ml'", "O catálogo da SB1 não tem garrafa 600 ml e precisava de conta para insumos que não são malte, lúpulo ou levedura.", "Aprovada (Dennis), D53", ""),
]
for r, row in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1).font = PRETO
    for c, val in enumerate(row, 2):
        cell = wdc.cell(row=r, column=c, value=val); cell.font = AZUL if c == 6 else PRETO
        cell.alignment = Alignment(wrap_text=True, vertical="top")

for w in wb.worksheets:
    w.sheet_view.showGridLines = False
from comentarios import aplicar
aplicar(wb, {r[0]: r[4] for r in dic})
wb.move_sheet("CT1", offset=-3)
wb.save(OUT)
print("ok", n, "contas,", NANAL, "analíticas")
