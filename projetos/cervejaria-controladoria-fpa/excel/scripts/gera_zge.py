# Gerador da ZGE v2 (gestores, cadastro mínimo sem alçada) — Etapa 2, padrão do gera_ctt.py
# v1 (com alçada e hierarquia) fica em gera_zge_v1.py como histórico (release etapa-2-zge-v1)
# uso: python3 gera_zge.py CTT_centros_custo_v1.xlsx saida.xlsx revisao
import sys, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

CTT_IN, OUT, REV = sys.argv[1], sys.argv[2], sys.argv[3]
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10, color="000000")
VERDE = Font(name=F, size=10, color="008000"); NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC")
FINA = PatternFill("solid", fgColor="F2F2F2"); FSIN = PatternFill("solid", fgColor="DDEBF7")
BORDA = Border(bottom=Side(style="thin", color="BFBFBF"))
wb = Workbook(); wb.calculation.fullCalcOnLoad = True

def cab(ws, row, nomes, larg=None, notas=None):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if larg: ws.column_dimensions[L(i)].width = larg[i - 1]
        txt = (notas or {}).get(n); assert txt, (ws.title, n)
        cm = Comment(txt, "Modelo"); cm.width, cm.height = 320, 110; c.comment = cm

D = datetime.date
DG, DIR, GER, COO = "Diretoria geral", "Diretoria", "Gerência", "Coordenação"
# ---------------- dados (entrada) ----------------
# código, nome, cargo, centro de lotação, início, revisor ZJD, papel
GE = [
 ("G014", "Helena Vasconcelos Prado", "Diretora geral", "401101", D(2018, 3, 1), "N", "Responsável pela diretoria geral. Não responde por centro operacional na CTT v1 além de 401101."),
 ("G001", "Ricardo Tavares Lemos", "Diretor industrial", "205101", D(2018, 3, 1), "N", "Responde pelas áreas 1 (Produção) e 2 (Apoio). Lotado em serviços gerais de Campinas: o custo da diretoria industrial vai ao CPV pelo rateio."),
 ("G002", "Mariana Coutinho Reis", "Diretora comercial", "302101", D(2018, 3, 1), "N", "Responde pela área 3 (Comercial). Lotada no marketing corporativo, rateado aos centros de lucro."),
 ("G003", "Fernando Albuquerque Sá", "Diretor administrativo-financeiro", "402101", D(2018, 3, 1), "S", "Responde pela área 4. Revisor final das justificativas de desvio (ZJD) e dono do processo de orçamento."),
 ("G004", "Paulo Henrique Moraes", "Gerente da fábrica Campinas", "101101", D(2018, 3, 1), "N", "Brassagem, envase, embarrilamento e serviços gerais de Campinas."),
 ("G005", "Juliana Ferraz Quintela", "Gerente da fábrica Ribeirão Preto", "101201", D(2021, 8, 1), "N", "Brassagem, envase, PCP e serviços gerais de Ribeirão Preto."),
 ("G006", "Anderson Lima Bastos", "Coordenador de manutenção e utilidades", "201101", D(2019, 2, 1), "N", "Manutenção e utilidades nas duas fábricas (gestão corporativa)."),
 ("G007", "Camila Rezende Toledo", "Coordenadora de qualidade", "202101", D(2018, 3, 1), "N", "Laboratórios de Campinas e Ribeirão Preto."),
 ("G008", "Rogério Nunes Valadares", "Coordenador de PCP e suprimentos", "203101", D(2018, 3, 1), "N", "PCP e almoxarifado de Campinas e compras corporativas (405101, área 4)."),
 ("G009", "Beatriz Campos Siqueira", "Gerente de vendas Campinas", "301101", D(2018, 3, 1), "N", "Centro de lucro da Matriz."),
 ("G010", "Thiago Furtado Andrade", "Gerente de vendas interior", "301201", D(2021, 8, 1), "N", "Centro de lucro da Filial Ribeirão Preto."),
 ("G011", "Larissa Monteiro Guedes", "Gerente comercial Grande São Paulo", "301301", D(2022, 4, 1), "N", "Centro de lucro e CD da subsidiária (empresa 02)."),
 ("G012", "Gustavo Peixoto Arantes", "Gerente de marketing e trade", "302101", D(2020, 5, 4), "N", "Marketing corporativo."),
 ("G013", "Vinícius Cardoso Rocha", "Coordenador de logística", "303101", D(2019, 9, 2), "N", "Expedição de Campinas e Ribeirão Preto."),
 ("G015", "Patrícia Domingues Leal", "Gerente administrativo-financeira da subsidiária", "402301", D(2022, 4, 1), "N", "Backoffice da empresa 02 (financeiro e IR da subsidiária)."),
 ("G016", "Renata Figueiredo Barros", "Gerente de recursos humanos", "403101", D(2018, 3, 1), "N", "RH corporativo (atende as duas empresas)."),
 ("G017", "Eduardo Sampaio Neves", "Gerente de tecnologia da informação", "404101", D(2019, 1, 7), "N", "Protheus, infraestrutura e suporte."),
 ("G018", "Aline Moura Castilho", "Coordenadora de FP&A", "402101", D(2020, 2, 3), "S", "Não é responsável por centro. Revisora das justificativas de desvio (ZJD_REVISOR) e dona das versões do orçamento (ZVR)."),
]

# ---------------- CTT de referência (cópia da CTT v1) ----------------
src = load_workbook(CTT_IN)["CTT"]
CTTR = []
for row in src.iter_rows(min_row=2, values_only=True):
    if not row[1]: continue
    cod = str(row[1]); CTTR.append((cod, row[2], "2" if len(cod) == 6 else "1", row[8], row[10] or ""))
assert len(CTTR) == 48, len(CTTR)

# ---------------- LEIAME ----------------
ws = wb.active; ws.title = "LEIAME"
txt = [(f"ZGE — Responsáveis (gestores) | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV}", TIT),
 ("Dados 100% fictícios (nomes, e-mails e usuários inventados). ZGE é tabela customizada (Z*): todos os campos são do modelo.", PRETO),
 ("v2 (10/12/2026): cadastro mínimo de responsável. Saíram níveis de alçada, limites em R$ e ZGE_SUPER (D125): a alçada de aprovação ficou fora do escopo, porque o orçado × realizado não precisa dela.", PRETO),
 ("", PRETO), ("Abas", NEG),
 ("ZGE — cadastro: uma linha por gestor. Colunas de controle à direita alimentam a aba Checagens.", PRETO),
 ("Premissas — início dos dados, domínio dos e-mails e estabelecimentos (cópia da SM0 v1).", PRETO),
 ("CTT_ref — cópia da CTT v1 só para checagem (código, descrição, classe, CTT_RESP, lotação). Não é modelagem: a relação oficial CTT × ZGE fica na silver (Etapa 5) e no Power BI (Etapa 6).", PRETO),
 ("Dicionario — campos, tipo e uso.", PRETO), ("Dominios — valores permitidos (listas de validação).", PRETO),
 ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO), ("Decisoes — decisões (coluna F para o seu comentário).", PRETO),
 ("", PRETO), ("Legenda de cores", NEG),
 ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
 ("Fonte preta = fórmula | Fonte verde = vínculo com outra aba | cinza = controle", PRETO), ("", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("CTT_RESP não tem equivalente nativo confirmado no TDN (campo customizado, D126). O orçado × realizado usa AK5/AK6, AK1/AK2/AK3 e AKD, com CTT e CT1; o responsável vem da CTT.", PRETO),
 ("Uso a jusante: CTT_RESP → ZGE; ZJD_GESTOR e ZJD_REVISOR → ZGE; ZPA e ZSV (metas e savings) por gestor; SA3 (A3_ZGESTOR).", PRETO),
 ("Fórmulas em INDEX/CORRESP (sem PROCX): calculam no Excel 365 e em versões anteriores.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=3, column=1).fill = FAMA; ws.column_dimensions["A"].width = 150

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas da ZGE"; wp["A1"].font = TIT
cab(wp, 3, ["Premissa", "Valor", "Uso"], [46, 22, 90], {
 "Premissa": "Nome do parâmetro.", "Valor": "Valor editável (fonte azul). Usado nas fórmulas das abas ZGE e Checagens.",
 "Uso": "Onde e como o parâmetro é usado."})
outras = [("Início dos dados do modelo", D(2024, 1, 1), "Todo gestor já está no cargo antes desta data (histórico 2024–2026 sem troca de gestor). Checagem 6."),
          ("Domínio dos e-mails fictícios", "@lupularia.example", "Sufixo obrigatório do ZGE_EMAIL (domínio reservado .example, não existe). Checagem 4.")]
for r, (a, b, c) in enumerate(outras, 4):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    x.number_format = "dd/mm/yyyy" if isinstance(b, datetime.date) else "@"
    wp.cell(row=r, column=3, value=c).font = PRETO
PINI, PDOM = "Premissas!$B$4", "Premissas!$B$5"
wp["A8"] = "Estabelecimentos (referência: SM0 v1, aprovada em 07/12/2026)"; wp["A8"].font = NEG
cab(wp, 9, ["EMPFIL", "Estabelecimento", "Início da operação"], None, {
 "EMPFIL": "Chave do estabelecimento (M0_CODIGO + M0_CODFIL), cópia da SM0 v1 (D36).",
 "Estabelecimento": "Nome curto (M0_FILIAL), cópia da SM0 v1.",
 "Início da operação": "M0_ZINIOPE da SM0. ZGE_DTINI não pode ser anterior à operação do estabelecimento de lotação. Checagem 6."})
ref = [("0101", "Matriz Campinas", D(2018, 3, 1)), ("0102", "Filial Ribeirão Preto", D(2021, 8, 1)), ("0201", "Subsidiária São Paulo", D(2022, 4, 1))]
for r, row in enumerate(ref, 10):
    for c, v in enumerate(row, 1):
        x = wp.cell(row=r, column=c, value=v); x.font = VERDE
        x.number_format = "dd/mm/yyyy" if isinstance(v, datetime.date) else "@"
REF = lambda c: f"Premissas!${c}$10:${c}$12"

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
doms = {"ZGE_BLOQ": ["1", "2"], "ZGE_REVISO": ["S", "N"]}
cab(wd, 1, list(doms), [12, 12], {k: f"Valores permitidos para {k} (lista de validação na aba ZGE). " + ("1 = bloqueado; 2 = ativo." if k == "ZGE_BLOQ" else "S = revisa justificativas; N = não.") for k in doms})
DR = {}
for j, (k, vals) in enumerate(doms.items(), 1):
    for i, v in enumerate(vals, 2):
        x = wd.cell(row=i, column=j, value=v); x.font = AZUL; x.number_format = "@"
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(vals) + 1}"

# ---------------- CTT_ref ----------------
wr = wb.create_sheet("CTT_ref")
nr = len(CTTR); lr = nr + 1
RR = lambda c: f"CTT_ref!${c}$2:${c}${lr}"
cab(wr, 1, ["CTT_CUSTO", "CTT_DESC01", "CTT_CLASSE", "CTT_RESP", "CTT_ZEMPFI", "Ctrl: RESP na ZGE", "Ctrl: RESP ativo"],
    [10, 42, 9, 9, 10, 12, 12], {
 "CTT_CUSTO": "Código do centro, cópia da CTT v1 (aprovada em 07/12/2026). Aba só para checagem de FK (D45): a relação oficial CTT × ZGE fica na silver e no Power BI.",
 "CTT_DESC01": "Descrição do centro, cópia da CTT v1.",
 "CTT_CLASSE": "1 = sintético; 2 = analítico (recebe lançamento). Cópia da CTT v1.",
 "CTT_RESP": "Gestor responsável pelo centro (FK para ZGE_CODIGO). Campo customizado, sem equivalente nativo confirmado (D126). Cópia da CTT v1.",
 "CTT_ZEMPFI": "Estabelecimento de lotação do centro analítico (EMPFIL). Cópia da CTT v1.",
 "Ctrl: RESP na ZGE": "Controle. 1 se CTT_RESP não existe na ZGE ou se repete. Checagem 9 (substitui a Checagem 16 da CTT, que estava em ALERTA).",
 "Ctrl: RESP ativo": "Controle. 1 se o gestor responsável está bloqueado (ZGE_BLOQ = 1) ou tem data de saída. Checagem 10."})
for i, (cod, desc, cl, resp, emp) in enumerate(CTTR, 2):
    for c, v in enumerate((cod, desc, cl, resp, emp), 1):
        x = wr.cell(row=i, column=c, value=v or None); x.font = VERDE; x.number_format = "@"
        if cl == "1": x.fill = FSIN
    wr[f"F{i}"] = f'=IF(COUNTIFS(ZGE!$B$2:$B$200,D{i})=1,0,1)'
    wr[f"G{i}"] = f'=IFERROR(IF(OR(INDEX(ZGE!$K$2:$K$200,MATCH(D{i},ZGE!$B$2:$B$200,0))="1",INDEX(ZGE!$J$2:$J$200,MATCH(D{i},ZGE!$B$2:$B$200,0))<>""),1,0),1)'
    for c in "FG": wr[f"{c}{i}"].font = PRETO; wr[f"{c}{i}"].fill = FINA
wr.freeze_panes = "B2"; wr.auto_filter.ref = f"A1:G{lr}"

# ---------------- ZGE ----------------
wz = wb.create_sheet("ZGE")
cols = ["ZGE_FILIAL", "ZGE_CODIGO", "ZGE_NOME", "ZGE_CARGO", "ZGE_CUSTO", "ZGE_EMPFI",
        "ZGE_EMAIL", "ZGE_USRPRO", "ZGE_DTINI", "ZGE_DTFIM", "ZGE_BLOQ", "ZGE_REVISO",
        "Centro de lotação", "Estabelecimento", "Centros sob gestão", "Analíticos sob gestão", "Papel",
        "Ctrl: qtd código", "Ctrl: centro de lotação", "Ctrl: fora do domínio", "Ctrl: e-mail", "Ctrl: usuário",
        "Ctrl: data de início", "Ctrl: atributos vazios", "Ctrl: sem papel"]
larg = [8, 9, 28, 40, 9, 9, 34, 10, 11, 11, 7, 8, 36, 20, 10, 10, 80] + [11] * 8
dic = [
 ("ZGE_FILIAL", "C", 2, "Filial dona do registro. Vazio = ZGE compartilhada (mesmo critério de CT1 e CTT).", "Vazio"),
 ("ZGE_CODIGO", "C", 6, "Código do gestor (chave primária). G + 3 dígitos. É o valor gravado em CTT_RESP, ZJD, ZPA e ZSV.", "Único"),
 ("ZGE_NOME", "C", 40, "Nome do gestor (fictício).", "Texto"),
 ("ZGE_CARGO", "C", 50, "Cargo.", "Texto"),
 ("ZGE_CUSTO", "C", 9, "Centro de custo de lotação do gestor (FK para CTT_CUSTO, só analítico). Recebe o custo de pessoal do gestor. Não confundir com os centros sob gestão (CTT_RESP).", "FK → CTT"),
 ("ZGE_EMPFI", "C", 4, "Fórmula. Estabelecimento de lotação (EMPFIL, D36), lido do centro de lotação na CTT.", "0101, 0102, 0201"),
 ("ZGE_EMAIL", "C", 60, "E-mail fictício para cobrança de justificativas (ZJD). Domínio em Premissas.", "Único"),
 ("ZGE_USRPRO", "C", 6, "Código do usuário no Protheus. Liga o login à ZGE para filtros por responsável.", "Único"),
 ("ZGE_DTINI", "D", 8, "Início no cargo. Não pode ser anterior à operação do estabelecimento nem posterior ao início dos dados.", "Data"),
 ("ZGE_DTFIM", "D", 8, "Saída do cargo. Vazio = ativo. Na v2 todos ativos.", "Data ou vazio"),
 ("ZGE_BLOQ", "C", 1, "Registro bloqueado: 1 = sim; 2 = não.", "Dominios"),
 ("ZGE_REVISO", "C", 1, "S = pode revisar justificativas de desvio (ZJD_REVISOR) e aceitar ou contestar; N = não.", "Dominios"),
]
DD = {d[0]: d[3] for d in dic}
EXTRA = {
 "Centro de lotação": "Fórmula (INDEX/CORRESP). Descrição do centro de lotação (CTT_ref).",
 "Estabelecimento": "Fórmula (INDEX/CORRESP). Nome do estabelecimento de lotação (Premissas, cópia da SM0).",
 "Centros sob gestão": "Fórmula. Quantos centros (sintéticos e analíticos) têm este gestor em CTT_RESP.",
 "Analíticos sob gestão": "Fórmula. Quantos centros analíticos (que recebem lançamento) têm este gestor em CTT_RESP. Base do orçado × realizado e das justificativas por gestor.",
 "Papel": "Escopo do gestor e uso no modelo.",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: centro de lotação": "Controle. 1 se ZGE_CUSTO não existe na CTT ou é sintético. Checagem 2.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Checagem 3.",
 "Ctrl: e-mail": "Controle. 1 se o e-mail se repete ou não termina com o domínio fictício. Checagem 4.",
 "Ctrl: usuário": "Controle. 1 se o usuário Protheus se repete ou não tem 6 dígitos. Checagem 5.",
 "Ctrl: data de início": "Controle. 1 se ZGE_DTINI vazia, posterior ao início dos dados ou anterior à operação do estabelecimento; ou ZGE_DTFIM anterior a ZGE_DTINI. Checagem 6.",
 "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios (código, nome, cargo, centro, e-mail, usuário, bloqueio, revisor). Esperado: 0. Checagem 7.",
 "Ctrl: sem papel": "Controle. 1 se gestor ativo não responde por nenhum centro e não é revisor. Checagem 8.",
}
cab(wz, 1, cols, larg, {**DD, **EXTRA})
wz.freeze_panes = "D2"
n = len(GE); last = n + 1
R = lambda c: f"${c}$2:${c}${last}"
tr = str.maketrans("áéíóúâêôãõç", "aeiouaeoaoc")
for i, (cod, nome, cargo, cc, ini, rev, papel) in enumerate(GE, 2):
    k = i - 1
    email = nome.split()[0].lower().translate(tr) + "." + nome.split()[-1].lower().translate(tr) + "@lupularia.example"
    vals = {"B": cod, "C": nome, "D": cargo, "E": cc, "G": email, "H": f"{100 + k:06d}", "I": ini, "K": "2", "L": rev}
    for col, v in vals.items():
        c = wz[f"{col}{i}"]; c.value = v; c.font = AZUL
        c.number_format = "dd/mm/yyyy" if col == "I" else "@"
    wz[f"J{i}"].number_format = "dd/mm/yyyy"; wz[f"J{i}"].font = AZUL
    wz[f"F{i}"] = f'=IFERROR(INDEX({RR("E")},MATCH(E{i},{RR("A")},0)),"")'
    wz[f"M{i}"] = f'=IFERROR(INDEX({RR("B")},MATCH(E{i},{RR("A")},0)),"NÃO ENCONTRADO")'
    wz[f"N{i}"] = f'=IFERROR(INDEX({REF("B")},MATCH(F{i},{REF("A")},0)),"NÃO ENCONTRADO")'
    wz[f"O{i}"] = f'=COUNTIFS({RR("D")},B{i})'
    wz[f"P{i}"] = f'=COUNTIFS({RR("D")},B{i},{RR("C")},"2")'
    wz[f"Q{i}"] = papel
    wz[f"R{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wz[f"S{i}"] = f'=IF(COUNTIFS({RR("A")},E{i},{RR("C")},"2")=1,0,1)'
    wz[f"T{i}"] = "=" + "+".join(f'IF(COUNTIFS({DR[k2]},{c}{i})=0,1,0)' for k2, c in [("ZGE_BLOQ", "K"), ("ZGE_REVISO", "L")])
    wz[f"U{i}"] = f'=IF(COUNTIFS({R("G")},G{i})>1,1,IF(RIGHT(G{i},LEN({PDOM}))={PDOM},0,1))'
    wz[f"V{i}"] = f'=IF(COUNTIFS({R("H")},H{i})>1,1,IF(AND(LEN(H{i})=6,ISNUMBER(--H{i})),0,1))'
    wz[f"W{i}"] = (f'=IF(I{i}="",1,IF(I{i}>={PINI},1,IF(AND(J{i}<>"",J{i}<I{i}),1,'
                   f'IFERROR(IF(I{i}<INDEX({REF("C")},MATCH(F{i},{REF("A")},0)),1,0),1))))')
    wz[f"X{i}"] = f'=(B{i}="")+(C{i}="")+(D{i}="")+(E{i}="")+(G{i}="")+(H{i}="")+(K{i}="")+(L{i}="")'
    wz[f"Y{i}"] = f'=IF(OR(K{i}="1",J{i}<>""),0,IF(OR(O{i}>0,L{i}="S"),0,1))'
    for c in range(6, len(cols) + 1):
        if c in (6, 13, 14, 15, 16) or c >= 18: wz.cell(row=i, column=c).font = PRETO
        if c >= 18: wz.cell(row=i, column=c).fill = FINA
    wz[f"Q{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    for c in range(1, 18): wz.cell(row=i, column=c).border = BORDA
for k2, col in [("ZGE_BLOQ", "K"), ("ZGE_REVISO", "L")]:
    dv = DataValidation(type="list", formula1="=" + DR[k2], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---------------- Dicionario ----------------
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Descrição", "Valores / regra"], [14, 6, 6, 110, 20], {
 "Campo": "Nome técnico do campo na ZGE (tabela customizada: todos os campos são do modelo).",
 "Tipo": "C = caractere; N = numérico; D = data.", "Tam.": "Tamanho proposto no dicionário (SX3).",
 "Descrição": "Significado do campo.", "Valores / regra": "Valores permitidos ou regra de preenchimento."})
for r, row in enumerate(dic, 2):
    for c, val in enumerate(row, 1):
        x = wdi.cell(row=r, column=c, value=val); x.font = PRETO; x.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Checagens ----------------
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 62, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com as abas ZGE e CTT_ref: quantidade de casos que falham.",
 "Esperado": "Valor esperado do resultado (entrada).",
 "Status": "OK = resultado igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.",
 "Como ler": "Interpretação do resultado e o que corrigir."})
Z = lambda c: f"ZGE!{R(c)}"
chk = [("Código do gestor único (PK)", f'=COUNTIFS({Z("R")},">1")', "Gestores com código repetido."),
 ("Centro de lotação existe na CTT e é analítico", f'=SUM({Z("S")})', "ZGE_CUSTO inexistente ou sintético."),
 ("Valores dentro dos domínios", f'=SUM({Z("T")})', "Valores fora das listas da aba Dominios."),
 ("E-mail único e com o domínio fictício", f'=SUM({Z("U")})', "E-mail repetido ou fora do domínio de Premissas."),
 ("Usuário Protheus único com 6 dígitos", f'=SUM({Z("V")})', "ZGE_USRPRO repetido ou mal formatado."),
 ("Data de início entre a operação do estabelecimento e o início dos dados", f'=SUM({Z("W")})', "Gestor que entra depois de 01/2024 ou antes do estabelecimento existir."),
 ("Atributos obrigatórios preenchidos", f'=SUM({Z("X")})', "Campos obrigatórios vazios."),
 ("Todo gestor ativo responde por centro ou é revisor", f'=SUM({Z("Y")})', "Gestor sem papel no modelo: excluir ou atribuir centro."),
 ("Todo CTT_RESP existe na ZGE (fecha a Checagem 16 da CTT)", f'=SUM(CTT_ref!{"$F$2:$F$" + str(lr)})', "Centro da CTT com gestor inexistente na ZGE."),
 ("Responsável de centro está ativo", f'=SUM(CTT_ref!{"$G$2:$G$" + str(lr)})', "Centro sob gestor bloqueado ou com data de saída: trocar CTT_RESP."),
]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=3, value=f).font = VERDE; wk.cell(row=r, column=4, value=0).font = AZUL
    wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")').font = PRETO
    wk.cell(row=r, column=6, value=como).font = PRETO
r0 = len(chk) + 2
wk.cell(row=r0, column=1, value=r0 - 1).font = PRETO
wk.cell(row=r0, column=2, value="Gestores usados em ZJD, ZPA e ZSV existem e estão ativos na data do fato").font = PRETO
wk.cell(row=r0, column=5, value="ALERTA").font = PRETO
wk.cell(row=r0, column=6, value="Entra quando houver fatos (Etapa 3).").font = PRETO
r = r0 + 2
wk.cell(row=r, column=2, value="Resumo").font = NEG
wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r0 - 1},"ERRO")').font = PRETO; wk.cell(row=r, column=4, value="erros").font = PRETO
lin = [("Gestores (total)", f'=COUNTA({Z("B")})'),
       ("Revisores de justificativas (ZGE_REVISO = S)", f'=COUNTIFS({Z("L")},"S")'),
       ("Centros da CTT com responsável", f'=COUNTA(CTT_ref!$D$2:$D${lr})')]
for k, (t, f) in enumerate(lin, 1):
    wk.cell(row=r + k, column=2, value=t).font = PRETO; wk.cell(row=r + k, column=3, value=f).font = VERDE

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 52, 40, 72, 22, 46], {
 "#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Aprovada (com ID do memory.md), Substituída ou Proposta.",
 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."})
dec = [
 ("ZGE reduzida a cadastro mínimo de responsável: saem ZGE_NIVEL, ZGE_SUPER, ZGE_ALCADA, a aba de alçada por nível (5 mi / 1 mi / 200 mil / 50 mil) e o organograma. Os 18 gestores continuam", "Manter alçada e hierarquia (v1); extinguir a ZGE", "Alçada de aprovação fora do escopo: orçado × realizado precisa de um responsável por centro, não de fluxo de aprovação. Extinguir quebraria SA3 (A3_ZGESTOR), ZJD, ZPA e ZSV e perderia nome e e-mail. A release etapa-2-zge-v1 continua como histórico (mudança de rumo, não apagamento).", "Aprovada (Dennis), D125"),
 ("CTT_RESP é campo customizado, sem equivalente nativo confirmado no TDN; o orçado × realizado usa AK5/AK6, AK1/AK2/AK3 e AKD com CTT e CT1 e liga ao responsável pela CTT", "Usar AKX/AKG (acesso por usuário) ou ALK/ALL/ALM (alçada do PCO)", "TDN (pageId 271667086) lista AKX e AKG como vínculo de usuário do sistema, sem nome nem lotação de pessoa; ALK/ALL/ALM são alçada, fora do escopo. Campos dessas tabelas NÃO CONFIRMADOS (só os nomes foram lidos).", "Aprovada (Dennis), D126"),
 ("18 gestores: G001–G017 reservados na CTT v1 + G018 (coordenadora de FP&A), revisora das justificativas", "Só os 17 da CTT", "ZJD_REVISOR é FK para ZGE. Não muda a CTT v1.", "Aprovada (Dennis), D46"),
 ("Dois vínculos com a CTT: ZGE_CUSTO = lotação (custo de pessoal); CTT_RESP = centros sob gestão", "Um só campo", "Um gerente responde por vários centros, mas o salário cai em um só. Diretores não têm centro próprio na CTT v1.", "Aprovada (Dennis), D47"),
 ("Diretores lotados em centros existentes: industrial 205101, comercial 302101, adm-fin 402101, geral 401101", "Criar centros de diretoria (muda a CTT v1)", "Evita reabrir a CTT aprovada. O custo do diretor industrial vai ao CPV pelo rateio.", "Aprovada (Dennis), D48"),
 ("G008 responde por 203101 (área 2) e 405101 (área 4); mistura de áreas mantida", "Dividir em dois gestores", "Reflete a CTT v1. Sem hierarquia na v2, o texto da D50 deixa de citar o superior.", "Aprovada (Dennis), D50; ajustada pela D125"),
 ("ZGE sem histórico: gestores no cargo antes de 01/2024 e ativos (ZGE_DTFIM vazio)", "Simular troca de gestor", "CTT_RESP não tem vigência; troca exigiria histórico na CTT.", "Aprovada (Dennis), D51"),
 ("E-mail em lupularia.example e usuário Protheus 000101–000118 (fictícios)", "E-mails em domínio .com.br", "O domínio .example não existe (RFC 2606).", "Aprovada (Dennis), D52"),
 ("Aba CTT_ref só para checagem de FK; relação oficial CTT × ZGE na silver (Etapa 5) e no Power BI (Etapa 6)", "Remover a aba", "Mantém o teste visível no Excel.", "Aprovada (Dennis), D45"),
 ("Hierarquia em 4 níveis com alçada por nível e ZGE_SUPER (D49 da v1)", "—", "Substituída pela D125.", "Substituída (D125)"),
]
for r, row in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1).font = PRETO
    for c, val in enumerate(row, 2):
        cell = wdc.cell(row=r, column=c, value=val); cell.font = PRETO; cell.alignment = Alignment(wrap_text=True, vertical="top")
    wdc.cell(row=r, column=6).font = AZUL

for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("ZGE", offset=-4)
wb.save(OUT); print("ok", n, "gestores;", len(CTTR), "centros na CTT_ref; abas:", wb.sheetnames)
