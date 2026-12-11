# Gerador da SG1 (estrutura de produto) — Etapa 2, padrão do gera_sb1.py
# uso: python3 gera_sg1.py SB1_produtos_v1.2.xlsx saida.xlsx revisao
import sys, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

SB1_IN, OUT, REV = sys.argv[1], sys.argv[2], sys.argv[3]
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10, color="000000")
VERDE = Font(name=F, size=10, color="008000"); NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC")
FINA = PatternFill("solid", fgColor="F2F2F2")
WR = Alignment(wrap_text=True, vertical="top")
PCT, DT = "0.0%", "dd/mm/yyyy"
wb = Workbook(); wb.calculation.fullCalcOnLoad = True

def cab(ws, row, nomes, larg, notas):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(i)].width = larg[i - 1]
        txt = notas.get(n); assert txt and txt.strip(), (ws.title, n)
        cm = Comment(txt, "Modelo"); cm.width, cm.height = 320, 120; c.comment = cm

def put(ws, r, c, v, font=PRETO, fmt=None, fill=None):
    x = ws.cell(row=r, column=c, value=v); x.font = font
    if fmt: x.number_format = fmt
    if fill: x.fill = fill
    return x

# ---------------- SB1 vigente (só leitura) ----------------
sb = load_workbook(SB1_IN, data_only=True)["SB1"]
h = [c.value for c in sb[1]]; ix = {n: i for i, n in enumerate(h)}
SB = [r for r in sb.iter_rows(min_row=2, values_only=True) if r[ix["B1_COD"]]]
NSB = len(SB)  # linhas 2..NSB+1
SBLAST = NSB + 1
desc = {r[ix["B1_COD"]]: r[ix["B1_DESC"]] for r in SB}
tipo = {r[ix["B1_COD"]]: r[ix["B1_TIPO"]] for r in SB}
forma = {r[ix["B1_COD"]]: r[ix["B1_ZFORMA"]] for r in SB}
grupo = {r[ix["B1_COD"]]: r[ix["B1_GRUPO"]] for r in SB}
PAs = [c for c in desc if tipo[c] == "PA"]; PIs = [c for c in desc if tipo[c] == "PI"]
assert len(PAs) == 14 and len(PIs) == 4

# ---------------- premissas (entrada, fictícias) ----------------
# receita: kg (ou L de água) por 1.000 L de cerveja maturada a granel
REC = {
 "PI0001": [("MP0001", 160), ("MP0012", 25), ("MP0007", 0.25), ("MP0005", 0.25), ("MP0008", 0.8), ("MP0011", 1100), ("MP0013", 0.15), ("MP0014", 0.8), ("MP0015", 0.1)],
 "PI0002": [("MP0001", 140), ("MP0002", 40), ("MP0007", 0.25), ("MP0005", 0.3), ("MP0008", 0.8), ("MP0011", 1100), ("MP0013", 0.15), ("MP0014", 0.8), ("MP0015", 0.1)],
 "PI0003": [("MP0001", 190), ("MP0004", 15), ("MP0007", 0.4), ("MP0006", 2.5), ("MP0009", 0.8), ("MP0011", 1100), ("MP0013", 0.15), ("MP0014", 0.8), ("MP0015", 0.1)],
 "PI0004": [("MP0003", 90), ("MP0001", 90), ("MP0005", 0.3), ("MP0010", 0.8), ("MP0011", 1100), ("MP0013", 0.15), ("MP0014", 0.8), ("MP0015", 0.1)],
}
PI_DO_ESTILO = {"Pilsen": "PI0001", "Puro Malte": "PI0002", "IPA": "PI0003", "Weiss": "PI0004"}
# embalagem por unidade de venda (UM da SB1): formato -> [(papel, componente por estilo ou único, qtd)]
LATA = {"350": {"Pilsen": "EM0001", "Puro Malte": "EM0002"}, "473": {"Pilsen": "EM0003", "Puro Malte": "EM0004", "IPA": "EM0005"}}
ROT = {"Pilsen": "EM0009", "Puro Malte": "EM0010", "IPA": "EM0011", "Weiss": "EM0012"}
CONS = [("Lata 350 ml", "Recipiente", 12), ("Lata 350 ml", "Tampa", 12), ("Lata 350 ml", "Caixa", 1), ("Lata 350 ml", "Filme", 0.02),
        ("Lata 473 ml", "Recipiente", 12), ("Lata 473 ml", "Tampa", 12), ("Lata 473 ml", "Caixa", 1), ("Lata 473 ml", "Filme", 0.02),
        ("Long neck 355 ml", "Recipiente", 24), ("Long neck 355 ml", "Tampa", 24), ("Long neck 355 ml", "Rótulo", 24), ("Long neck 355 ml", "Caixa", 1), ("Long neck 355 ml", "Filme", 0.025)]
PERDA = [("PA01", "Envase em lata: cerveja a granel perdida no enchimento", 0.02), ("PA02", "Envase em long neck", 0.025), ("PA03", "Envase em barril", 0.01),
         ("Recipiente", "Lata ou garrafa quebrada/amassada", 0.01), ("Tampa", "Tampa ou tampinha perdida", 0.01), ("Rótulo", "Rótulo descartado", 0.02),
         ("Caixa", "Caixa de papelão danificada", 0.005), ("Filme", "Filme stretch (sem perda adicional)", 0.0),
         ("MP01", "Malte: perda de moagem e manuseio", 0.005), ("MP02", "Lúpulo", 0.0), ("MP03", "Levedura", 0.0), ("MP04", "Água e demais insumos", 0.01)]
CX = {"350": "Lata 350 ml", "473": "Lata 473 ml"}

def em_lata(pa):
    f = forma[pa]; est = [k for k in PI_DO_ESTILO if k.upper() in desc[pa]]
    est = sorted(est, key=len)[-1]  # "Puro Malte" ganha de nada; estilos não se sobrepõem
    return est, f

# linhas da SG1: (pai, comp, papel)
ROWS = []
for pa in PAs:
    est, f = em_lata(pa)
    ROWS.append((pa, PI_DO_ESTILO[est], "Granel"))
    if f.startswith("Lata"):
        n = f.split()[1]
        ROWS += [(pa, LATA[n][est], "Recipiente"), (pa, "EM0006", "Tampa"), (pa, {"350": "EM0013", "473": "EM0014"}[n], "Caixa"), (pa, "EM0016", "Filme")]
    elif f.startswith("Long neck"):
        ROWS += [(pa, "EM0007", "Recipiente"), (pa, "EM0008", "Tampa"), (pa, ROT[est], "Rótulo"), (pa, "EM0015", "Caixa"), (pa, "EM0016", "Filme")]
for pi in PIs:
    ROWS += [(pi, mp, "Insumo") for mp, _ in REC[pi]]
N = len(ROWS); LAST = N + 1
for p, c, _ in ROWS: assert p in desc and c in desc, (p, c)

# ---------------- aba Premissas ----------------
wp = wb.active; wp.title = "Premissas"
put(wp, 1, 1, "Premissas da SG1 (valores fictícios e editáveis, em azul)", TIT)
put(wp, 2, 1, "Receitas, consumos e perdas são premissas do modelo, sem fonte externa. Mudar aqui recalcula G1_QUANT e G1_PERDA na aba SG1.", PRETO)
NP = {"Parâmetro": "Nome do parâmetro geral.", "Valor": "Valor do parâmetro (entrada editável).", "Uso": "Onde o parâmetro é usado.",
      "PI": "Código do produto intermediário (cerveja maturada a granel) que recebe a receita.", "Componente (MP)": "Código da matéria-prima usada na receita.",
      "Descrição do componente": "Fórmula. Descrição da matéria-prima na SB1.", "Qtd por 1.000 L": "Quantidade da matéria-prima (UM da SB1: kg ou L de água) para 1.000 L de cerveja maturada. Entrada editável.",
      "Chave": "Fórmula. Chave de busca usada pela SG1.", "Formato": "Formato do produto acabado (B1_ZFORMA da SB1).", "Papel": "Função do componente na embalagem: Recipiente (lata/garrafa), Tampa, Rótulo, Caixa ou Filme.",
      "Qtd por UM de venda": "Quantidade do componente por unidade de venda do PA (caixa). Entrada editável.", "Chave de perda": "Grupo do PA (envase), papel da embalagem ou grupo da matéria-prima.",
      "Descrição": "O que a perda representa.", "Perda": "Percentual de perda estrutural (G1_PERDA). Necessidade = quantidade ÷ (1 − perda). Entrada editável."}
cab(wp, 4, ["Parâmetro", "Valor", "Uso"], [34, 16, 70], NP)
put(wp, 5, 1, "Início do histórico (36 meses)"); put(wp, 5, 2, datetime.date(2024, 1, 1), AZUL, DT); put(wp, 5, 3, "Piso de G1_INI: a estrutura vale desde o início do histórico ou do lançamento do pai, o que for maior.")
put(wp, 6, 1, "Fim de vigência (sem prazo)"); put(wp, 6, 2, datetime.date(2049, 12, 31), AZUL, DT); put(wp, 6, 3, "G1_FIM padrão: 31/12/2049, mesma convenção do exemplo do TDN (MATA200).")
put(wp, 7, 1, "Base da receita (litros)"); put(wp, 7, 2, 1000, AZUL, "#,##0"); put(wp, 7, 3, "A receita é escrita por 1.000 L; G1_QUANT = quantidade ÷ base (quantidade para 1 L do conjunto).")
r0 = 10
put(wp, r0 - 1, 1, "Receita do granel (PI → MP), por 1.000 L de cerveja maturada", NEG)
cab(wp, r0, ["PI", "Componente (MP)", "Descrição do componente", "Qtd por 1.000 L", "Chave"], [34, 16, 70, 18, 18], NP)
rr = r0 + 1; REC_FIRST = rr
for pi in PIs:
    for mp, q in REC[pi]:
        put(wp, rr, 1, pi, AZUL); put(wp, rr, 2, mp, AZUL)
        put(wp, rr, 3, f'=INDEX(SB1_ref!$B$2:$B${SBLAST},MATCH(B{rr},SB1_ref!$A$2:$A${SBLAST},0))', VERDE)
        put(wp, rr, 4, q, AZUL, "#,##0.00"); put(wp, rr, 5, f'=A{rr}&"|"&B{rr}')
        rr += 1
REC_LAST = rr - 1
c0 = rr + 2
put(wp, c0 - 1, 1, "Consumo de embalagem por unidade de venda (PA em caixa). Barril não tem embalagem: o casco retornável não entra na estrutura.", NEG)
cab(wp, c0, ["Formato", "Papel", "Qtd por UM de venda", "Chave"], [34, 16, 70, 18], NP)
rr = c0 + 1; CONS_FIRST = rr
for fo, pa, q in CONS:
    put(wp, rr, 1, fo, AZUL); put(wp, rr, 2, pa, AZUL); put(wp, rr, 3, q, AZUL, "#,##0.000"); put(wp, rr, 4, f'=A{rr}&"|"&B{rr}')
    rr += 1
CONS_LAST = rr - 1
p0 = rr + 2
put(wp, p0 - 1, 1, "Perdas padrão (G1_PERDA)", NEG)
cab(wp, p0, ["Chave de perda", "Perda", "Descrição"], [34, 16, 70], NP)
rr = p0 + 1; PER_FIRST = rr
for k, d, v in PERDA:
    put(wp, rr, 1, k, AZUL); put(wp, rr, 2, v, AZUL, PCT); put(wp, rr, 3, d)
    rr += 1
PER_LAST = rr - 1
wp.column_dimensions["D"].width = 18; wp.column_dimensions["E"].width = 18
PR = lambda col, a, b: f"Premissas!${col}${a}:${col}${b}"

# ---------------- aba SB1_ref ----------------
wr = wb.create_sheet("SB1_ref")
NR = {"B1_COD": "Código do produto (cópia da SB1 v1.2, só para checagem de chave estrangeira).", "B1_DESC": "Descrição (cópia da SB1).", "B1_TIPO": "Tipo: PA, PI, MP, EM ou ME (cópia da SB1).",
      "B1_GRUPO": "Grupo do produto (cópia da SB1).", "B1_UM": "Unidade de medida (cópia da SB1).", "B1_CONV": "Litros por UM de venda (cópia da SB1). Vira a quantidade de granel por caixa ou barril.",
      "B1_ZEMPFI": "Empresa/filial onde o produto é usado (cópia da SB1).", "B1_ZESTIL": "Estilo da cerveja (cópia da SB1).", "B1_ZFORMA": "Formato do PA (cópia da SB1).", "B1_ZDTLAN": "Data de lançamento (cópia da SB1).",
      "Ctrl: estrutura do pai": "Controle. PA e PI devem ter estrutura; MP, EM e ME não podem ser pai. Esperado: 0. Alimenta a Checagem 9.",
      "Ctrl: componente sem uso": "Controle. PI, MP e EM devem entrar em alguma estrutura. Esperado: 0. Alimenta a Checagem 10."}
cab(wr, 1, list(NR), [12, 50, 9, 10, 8, 10, 14, 14, 18, 13, 16, 16], NR)
src = ["B1_COD", "B1_DESC", "B1_TIPO", "B1_GRUPO", "B1_UM", "B1_CONV", "B1_ZEMPFI", "B1_ZESTIL", "B1_ZFORMA", "B1_ZDTLAN"]
for i, r in enumerate(SB, 2):
    for j, k in enumerate(src, 1):
        v = r[ix[k]]
        if isinstance(v, datetime.datetime): v = v.date()
        put(wr, i, j, v, PRETO, DT if k == "B1_ZDTLAN" else None)
    put(wr, i, 11, f'=IF(OR(C{i}="PA",C{i}="PI"),IF(COUNTIF(SG1!$B$2:$B${LAST},A{i})=0,1,0),IF(COUNTIF(SG1!$B$2:$B${LAST},A{i})>0,1,0))')
    put(wr, i, 12, f'=IF(OR(C{i}="PI",C{i}="MP",C{i}="EM"),IF(COUNTIF(SG1!$C$2:$C${LAST},A{i})=0,1,0),0)')
wr.freeze_panes = "B2"

# ---------------- aba SG1 ----------------
ws = wb.create_sheet("SG1", 0)
NS = {"G1_FILIAL": "Filial dona da estrutura. Vazio = compartilhada (mesmo critério da SB1): a receita vale para Matriz e Filial.",
      "G1_COD": "Código do produto pai (conjunto): PA ou PI. FK para SB1.", "G1_COMP": "Código do componente: PI, MP ou EM. FK para SB1.",
      "G1_TRT": "Sequência. Só ordena componentes repetidos no mesmo nível (TDN). Vazio em todas as linhas: nenhum componente se repete.",
      "G1_QUANT": "Quantidade do componente para fabricar 1 unidade do pai (TDN). PA→PI: litros por UM (B1_CONV). PA→EM: por caixa, em Premissas. PI→MP: receita por 1.000 L ÷ 1.000. Fórmula.",
      "G1_PERDA": "Índice de perda estrutural do componente (TDN). Necessidade = quantidade ÷ (100 − perda) × 100. Gravado como porcentagem (no Protheus, 2 = 2%). Fórmula, vem de Premissas.",
      "G1_INI": "Início da validade do componente. Maior entre o início do histórico e o lançamento do pai. Fórmula.", "G1_FIM": "Fim da validade do componente. Padrão 31/12/2049 (Premissas). Fórmula.",
      "Pai (descrição)": "Fórmula. Descrição do produto pai, para leitura.", "Componente (descrição)": "Fórmula. Descrição do componente, para leitura.", "UM do componente": "Fórmula. Unidade do componente na SB1.",
      "Papel (apoio)": "Coluna de apoio, não é campo da SG1. Granel (PI no PA), Recipiente, Tampa, Rótulo, Caixa, Filme (embalagem) ou Insumo (MP no PI). Define de onde vêm quantidade e perda.",
      "Ctrl: chave repetida": "Controle. 1 se COD+COMP se repete. Esperado: 0. Alimenta a Checagem 1.",
      "Ctrl: pai inválido": "Controle. 1 se o pai não existe na SB1 ou não é PA/PI. Esperado: 0. Alimenta a Checagem 2.",
      "Ctrl: camada": "Controle. 1 se a camada foge da regra: PA recebe PI ou EM; PI recebe MP. Esperado: 0. Alimenta a Checagem 3.",
      "Ctrl: estilo": "Controle. 1 se um componente com estilo no nome (lata, rótulo, PI) é de outro estilo que o PA. Esperado: 0. Alimenta a Checagem 4.",
      "Ctrl: estabelecimento": "Controle. 1 se o componente não está cadastrado em alguma planta onde o pai é produzido. Esperado: 0. Alimenta a Checagem 5.",
      "Ctrl: vigência": "Controle. 1 se a vigência começa antes do lançamento do pai ou do componente, ou termina antes de começar. Esperado: 0. Alimenta a Checagem 6.",
      "Ctrl: perda": "Controle. 1 se a perda está fora de 0% a 20%. Esperado: 0. Alimenta a Checagem 7.",
      "Ctrl: quantidade": "Controle. 1 se a quantidade não é número maior que zero. Esperado: 0. Alimenta a Checagem 8."}
cols = ["G1_FILIAL", "G1_COD", "G1_COMP", "G1_TRT", "G1_QUANT", "G1_PERDA", "G1_INI", "G1_FIM", "Pai (descrição)", "Componente (descrição)", "UM do componente", "Papel (apoio)",
        "Ctrl: chave repetida", "Ctrl: pai inválido", "Ctrl: camada", "Ctrl: estilo", "Ctrl: estabelecimento", "Ctrl: vigência", "Ctrl: perda", "Ctrl: quantidade"]
cab(ws, 1, cols, [10, 10, 10, 8, 13, 10, 12, 12, 46, 42, 10, 12, 10, 10, 10, 10, 13, 10, 10, 11], NS)
A_ = f"SB1_ref!$A$2:$A${SBLAST}"
def sbx(col, key): return f"INDEX(SB1_ref!${col}$2:${col}${SBLAST},MATCH({key},{A_},0))"
for i, (p, c, papel) in enumerate(ROWS, 2):
    put(ws, i, 1, None); put(ws, i, 2, p, AZUL); put(ws, i, 3, c, AZUL); put(ws, i, 4, None)
    if papel == "Granel":
        q = f"={sbx('F', f'B{i}')}"
        k = sbx("D", f"B{i}")
    elif papel == "Insumo":
        q = f"=INDEX({PR('D', REC_FIRST, REC_LAST)},MATCH(B{i}&\"|\"&C{i},{PR('E', REC_FIRST, REC_LAST)},0))/Premissas!$B$7"
        k = sbx("D", f"C{i}")
    else:
        q = f"=INDEX({PR('C', CONS_FIRST, CONS_LAST)},MATCH({sbx('I', f'B{i}')}&\"|\"&L{i},{PR('D', CONS_FIRST, CONS_LAST)},0))"
        k = f'L{i}'
    put(ws, i, 5, q, VERDE, "#,##0.000000")
    put(ws, i, 6, f"=INDEX({PR('B', PER_FIRST, PER_LAST)},MATCH({k},{PR('A', PER_FIRST, PER_LAST)},0))", VERDE, PCT)
    put(ws, i, 7, f"=MAX(Premissas!$B$5,{sbx('J', f'B{i}')})", VERDE, DT)
    put(ws, i, 8, "=Premissas!$B$6", VERDE, DT)
    put(ws, i, 9, f"={sbx('B', f'B{i}')}", VERDE); put(ws, i, 10, f"={sbx('B', f'C{i}')}", VERDE); put(ws, i, 11, f"={sbx('E', f'C{i}')}", VERDE)
    put(ws, i, 12, papel, AZUL, None, FAMA)
    put(ws, i, 13, f"=IF(COUNTIFS($B$2:$B${LAST},B{i},$C$2:$C${LAST},C{i})=1,0,1)")
    put(ws, i, 14, f'=IFERROR(IF(OR({sbx("C", f"B{i}")}="PA",{sbx("C", f"B{i}")}="PI"),0,1),1)')
    put(ws, i, 15, f'=IFERROR(IF({sbx("C", f"B{i}")}="PA",IF(OR({sbx("C", f"C{i}")}="PI",{sbx("C", f"C{i}")}="EM"),0,1),IF({sbx("C", f"B{i}")}="PI",IF({sbx("C", f"C{i}")}="MP",0,1),1)),1)')
    dc = sbx("B", f"C{i}")
    tem = "OR(" + ",".join(f'ISNUMBER(SEARCH("{e}",{dc}))' for e in ("PILSEN", "PURO MALTE", "IPA", "WEISS")) + ")"
    put(ws, i, 16, f'=IFERROR(IF(AND(OR({sbx("C", f"C{i}")}="EM",{sbx("C", f"C{i}")}="PI"),{tem}),IF(ISNUMBER(SEARCH(UPPER({sbx("H", f"B{i}")}),{dc})),0,1),0),1)')
    pe, ce = sbx("G", f"B{i}"), sbx("G", f"C{i}")
    put(ws, i, 17, f'=IFERROR(IF(AND(OR(ISERROR(SEARCH("0101",{pe})),NOT(ISERROR(SEARCH("0101",{ce})))),OR(ISERROR(SEARCH("0102",{pe})),NOT(ISERROR(SEARCH("0102",{ce}))))),0,1),1)')
    put(ws, i, 18, f'=IFERROR(IF(AND(G{i}>={sbx("J", f"B{i}")},G{i}>={sbx("J", f"C{i}")},H{i}>G{i}),0,1),1)')
    put(ws, i, 19, f'=IF(AND(ISNUMBER(F{i}),F{i}>=0,F{i}<=0.2),0,1)')
    put(ws, i, 20, f'=IF(AND(ISNUMBER(E{i}),E{i}>0),0,1)')
ws.freeze_panes = "D2"; ws.auto_filter.ref = f"A1:{L(len(cols))}{LAST}"

# ---------------- LEIAME ----------------
wl = wb.create_sheet("LEIAME", 0)
linhas = [
 (f"SG1 — Estrutura de produto | Cervejaria fictícia Lupulária | Etapa 2 — {'v1 (aprovada em 11/12/2026)' if REV == 'v1' else 'revisão ' + REV}", TIT),
 ("Receita (BOM) em 2 níveis: PA → PI (cerveja a granel) + embalagens; PI → matérias-primas. Lê a SB1 v1.2 (aba SB1_ref é só cópia para checagem de chave).", PRETO),
 (f"{N} linhas: {sum(1 for r in ROWS if r[0] in PAs)} de PA e {sum(1 for r in ROWS if r[0] in PIs)} de PI. ME (revenda) e barril 50 L de revenda não têm estrutura; casco de barril retornável não entra.", PRETO),
 ("TDN CONFIRMADO (consulta em 11/12/2026): rotinas MATA200 e PCPA200 gravam a SG1. Campos G1_COD, G1_COMP, G1_TRT, G1_QUANT, G1_PERDA, G1_INI, G1_FIM (e G1_FIXVAR) aparecem na rotina automática. Fórmula da perda e significado de quantidade, sequência e vigência: página 'Estrutura - PCPA200'.", PRETO),
 ("NÃO CONFIRMADO: tamanho e tipo dos campos no dicionário; valores de G1_FIXVAR; nomes dos campos de revisão (G1_REVINI/G1_REVFIM) e de nível; quantidade base por B1_QB. Nada disso é usado na v1.", PRETO),
 ("Receitas, consumos de embalagem e perdas são premissas fictícias (aba Premissas, em azul). Quantidade e perda da SG1 são fórmulas que leem Premissas e a SB1_ref.", PRETO),
 ("Cores: azul = entrada; verde = fórmula que lê outra aba; amarelo = coluna de apoio (não é campo da SG1). Todo cabeçalho tem comentário.", PRETO),
]
for i, (t, f) in enumerate(linhas, 1):
    put(wl, i, 1, t, f).alignment = WR
wl.column_dimensions["A"].width = 150

# ---------------- Dicionario ----------------
wd = wb.create_sheet("Dicionario")
ND = {"Campo": "Nome do campo na SG1 ou da coluna de apoio.", "Tipo": "C = caractere; N = numérico; D = data. Não confirmado no TDN.", "Tam.": "Tamanho no dicionário (SX3). Não confirmado no TDN: n/c.",
      "Origem": "Padrão (nome confirmado no TDN) ou Apoio (coluna do modelo, fora da SG1).", "Descrição": "Significado do campo.", "Valores / regra": "Valores permitidos ou regra de preenchimento."}
cab(wd, 1, list(ND), [22, 6, 7, 16, 70, 60], ND)
DIC = [("G1_FILIAL", "C", "n/c", "Padrão", "Filial dona da estrutura.", "Vazio (compartilhada)"),
       ("G1_COD", "C", "n/c", "Padrão", "Produto pai (conjunto).", "FK → SB1; tipo PA ou PI"),
       ("G1_COMP", "C", "n/c", "Padrão", "Componente.", "FK → SB1; PI, MP ou EM"),
       ("G1_TRT", "C", "n/c", "Padrão", "Sequência; ordena componentes repetidos no nível.", "Vazio"),
       ("G1_QUANT", "N", "n/c", "Padrão", "Quantidade do componente por unidade do pai.", "> 0; fórmula"),
       ("G1_PERDA", "N", "n/c", "Padrão", "Índice de perda estrutural em %.", "0% a 20%; fórmula"),
       ("G1_INI", "D", "n/c", "Padrão", "Início de validade.", "≥ lançamento do pai e do componente"),
       ("G1_FIM", "D", "n/c", "Padrão", "Fim de validade.", "> G1_INI"),
       ("Papel (apoio)", "C", "—", "Apoio", "Função do componente; define a origem de quantidade e perda.", "Granel, Recipiente, Tampa, Rótulo, Caixa, Filme, Insumo")]
for i, r in enumerate(DIC, 2):
    for j, v in enumerate(r, 1): put(wd, i, j, v).alignment = WR

# ---------------- Checagens ----------------
wc = wb.create_sheet("Checagens")
NC = {"#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com a aba SG1 ou SB1_ref: quantidade de casos que falham.", "Esperado": "Valor esperado (entrada).",
      "Status": "OK = resultado igual ao esperado; ERRO = diferente.", "Como ler": "Interpretação do resultado e o que corrigir."}
cab(wc, 1, list(NC), [5, 52, 11, 10, 9, 70], NC)
def sg(col): return f"=SUM(SG1!${col}$2:${col}${LAST})"
CH = [("Chave COD+COMP única", sg("M"), "Linha repetida: apague ou diferencie por G1_TRT."),
      ("Pai existe na SB1 e é PA ou PI", sg("N"), "Pai fora da SB1 ou de outro tipo."),
      ("Camadas: PA recebe PI e EM; PI recebe MP", sg("O"), "ME, PA ou MP no lugar errado."),
      ("Estilo coerente: lata, rótulo e PI do mesmo estilo do PA", sg("P"), "Embalagem ou granel de outro estilo."),
      ("Componente cadastrado em toda planta onde o pai é produzido", sg("Q"), "Componente só na 0101 usado em PA/PI feito também na 0102."),
      ("Vigência após o lançamento do pai e do componente", sg("R"), "Corrigir G1_INI/G1_FIM ou o lançamento na SB1."),
      ("Perda entre 0% e 20%", sg("S"), "Perda alta demais ou negativa."),
      ("Quantidade numérica e maior que zero", sg("T"), "Chave de Premissas não encontrada (erro de lookup) ou quantidade zerada."),
      ("Todo PA e PI tem estrutura; MP, EM e ME não são pai", f"=SUM(SB1_ref!$K$2:$K${SBLAST})", "Item sem receita ou componente com filhos."),
      ("Todo PI, MP e EM entra em alguma estrutura", f"=SUM(SB1_ref!$L$2:$L${SBLAST})", "Item órfão na SB1: remover ou incluir em receita.")]
for i, (t, f, lido) in enumerate(CH, 2):
    put(wc, i, 1, i - 1); put(wc, i, 2, t); put(wc, i, 3, f, VERDE); put(wc, i, 4, 0, AZUL)
    put(wc, i, 5, f'=IF(C{i}=D{i},"OK","ERRO")'); put(wc, i, 6, lido)

# ---------------- Decisoes ----------------
wz = wb.create_sheet("Decisoes")
ND2 = {"#": "ID da decisão (sequência do modelo_dados.md).", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
       "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta ou Aprovada (Dennis).", "Comentário do Dennis": "Observação do revisor; entrada livre."}
cab(wz, 1, list(ND2), [7, 60, 40, 60, 14, 30], ND2)
DEC = [
 ("D166", "SG1 compartilhada (G1_FILIAL vazio): uma receita por PA/PI, igual na 0101 e na 0102", "Uma SG1 por empresa", "Mesmo critério da SB1. A diferença de custo entre as plantas vem do CTT, não da receita."),
 ("D167", "Dois níveis: PA → PI (granel) + embalagens; PI → MP. ME fica sem estrutura. Barril 30/50 L leva só o granel (casco retornável fora)", "Casco como EM; terceiro nível (mosto)", "É o que o custeio e o capital de giro usam. Casco retornável é ativo imobilizado, fora da receita."),
 ("D168", "Receita escrita por 1.000 L em Premissas; G1_QUANT = quantidade ÷ 1.000 (para 1 unidade do pai, como no TDN)", "Quantidade base de 1.000 L no cabeçalho", "Mantém a leitura do cervejeiro e a SG1 simples, sem campo de quantidade base (B1_QB não confirmado)."),
 ("D169", "Perdas em G1_PERDA, pela fórmula do TDN (quantidade ÷ (100 − perda) × 100): envase por formato, embalagem por papel, matéria-prima por grupo", "Embutir a perda na quantidade", "Perda fica visível e editável; é o que a Controladoria compara com o real."),
 ("D170", "Fora do escopo: mão de obra e máquina na estrutura (ficam no CTT), fantasma, opcionais, revisões, potência, quantidade fixa (G1_FIXVAR), pré-estrutura", "Modelar tudo da PCPA200", "Régua do projeto: só o que a modelagem usa. Todas as quantidades são variáveis."),
 ("D171", "Vigência: G1_INI = maior entre 01/01/2024 e o lançamento do pai; G1_FIM = 31/12/2049. Sem versões de receita", "Versionar receita por ano", "A IPA lata 473 ml (03/2025) entra com a data certa. Mudança de receita no forecast fica para premissa futura."),
 ("D172", "Coluna 'Papel (apoio)' fora da SG1 para ligar embalagem a consumo e perda. PA → PI usa B1_CONV (litros por UM) da SB1", "Campo Z na SG1", "Nada de campo Z onde existe nativo: a coluna é só de apoio da planilha e some na silver."),
 ("D173", "Puro Malte sem malte caramelo (MP0004 só existe na 0101 e o PM é produzido também na 0102). Caramelo fica na IPA", "Cadastrar MP0004 na 0102 (mudar a SB1)", "Mantém a SB1 v1.2 intacta; a Checagem 5 garante a regra."),
 ("D174", "Receitas, consumos e perdas são premissas fictícias, sem fonte externa", "Buscar receita de mercado", "Dado 100% fictício; os números são plausíveis para cerveja industrial, mas não verificados."),
]
for i, (d, a, b, c) in enumerate(DEC, 2):
    for j, v in enumerate((d, a, b, c, "Aprovada (Dennis 11/12/2026)" if REV == "v1" else "Proposta", None), 1): put(wz, i, j, v).alignment = WR

wb.move_sheet("Premissas", offset=2)
wb.save(OUT)
print("ok", N, "linhas", OUT)
