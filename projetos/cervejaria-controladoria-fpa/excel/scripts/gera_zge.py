# Gerador da ZGE (gestores) — Etapa 2, padrão do gera_ctt.py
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
# código, nome, cargo, nível, superior, centro de lotação, início, revisor ZJD, papel
GE = [
 ("G014", "Helena Vasconcelos Prado", "Diretora geral", DG, "", "401101", D(2018, 3, 1), "N", "Topo da hierarquia. Aprova ajustes acima da alçada dos diretores e o orçamento consolidado."),
 ("G001", "Ricardo Tavares Lemos", "Diretor industrial", DIR, "G014", "205101", D(2018, 3, 1), "N", "Responde pelas áreas 1 (Produção) e 2 (Apoio). Lotado em serviços gerais de Campinas: o custo da diretoria industrial vai ao CPV pelo rateio."),
 ("G002", "Mariana Coutinho Reis", "Diretora comercial", DIR, "G014", "302101", D(2018, 3, 1), "N", "Responde pela área 3 (Comercial). Lotada no marketing corporativo, rateado aos centros de lucro."),
 ("G003", "Fernando Albuquerque Sá", "Diretor administrativo-financeiro", DIR, "G014", "402101", D(2018, 3, 1), "S", "Responde pela área 4. Revisor final das justificativas de desvio (ZJD) e dono do processo de orçamento."),
 ("G004", "Paulo Henrique Moraes", "Gerente da fábrica Campinas", GER, "G001", "101101", D(2018, 3, 1), "N", "Brassagem, envase, embarrilamento e serviços gerais de Campinas."),
 ("G005", "Juliana Ferraz Quintela", "Gerente da fábrica Ribeirão Preto", GER, "G001", "101201", D(2021, 8, 1), "N", "Brassagem, envase, PCP e serviços gerais de Ribeirão Preto."),
 ("G006", "Anderson Lima Bastos", "Coordenador de manutenção e utilidades", COO, "G001", "201101", D(2019, 2, 1), "N", "Manutenção e utilidades nas duas fábricas (gestão corporativa)."),
 ("G007", "Camila Rezende Toledo", "Coordenadora de qualidade", COO, "G001", "202101", D(2018, 3, 1), "N", "Laboratórios de Campinas e Ribeirão Preto."),
 ("G008", "Rogério Nunes Valadares", "Coordenador de PCP e suprimentos", COO, "G001", "203101", D(2018, 3, 1), "N", "PCP e almoxarifado de Campinas e compras corporativas (405101). Reporta ao diretor industrial."),
 ("G009", "Beatriz Campos Siqueira", "Gerente de vendas Campinas", GER, "G002", "301101", D(2018, 3, 1), "N", "Centro de lucro da Matriz."),
 ("G010", "Thiago Furtado Andrade", "Gerente de vendas interior", GER, "G002", "301201", D(2021, 8, 1), "N", "Centro de lucro da Filial Ribeirão Preto."),
 ("G011", "Larissa Monteiro Guedes", "Gerente comercial Grande São Paulo", GER, "G002", "301301", D(2022, 4, 1), "N", "Centro de lucro e CD da subsidiária (empresa 02)."),
 ("G012", "Gustavo Peixoto Arantes", "Gerente de marketing e trade", GER, "G002", "302101", D(2020, 5, 4), "N", "Marketing corporativo."),
 ("G013", "Vinícius Cardoso Rocha", "Coordenador de logística", COO, "G002", "303101", D(2019, 9, 2), "N", "Expedição de Campinas e Ribeirão Preto."),
 ("G015", "Patrícia Domingues Leal", "Gerente administrativo-financeira da subsidiária", GER, "G003", "402301", D(2022, 4, 1), "N", "Backoffice da empresa 02 (financeiro e IR da subsidiária)."),
 ("G016", "Renata Figueiredo Barros", "Gerente de recursos humanos", GER, "G003", "403101", D(2018, 3, 1), "N", "RH corporativo (atende as duas empresas)."),
 ("G017", "Eduardo Sampaio Neves", "Gerente de tecnologia da informação", GER, "G003", "404101", D(2019, 1, 7), "N", "Protheus, infraestrutura e suporte."),
 ("G018", "Aline Moura Castilho", "Coordenadora de FP&A", COO, "G003", "402101", D(2020, 2, 3), "S", "Não é responsável por centro. Revisora das justificativas de desvio (ZJD_REVISOR) e dona das versões do orçamento (ZVR)."),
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
txt = [(f"ZGE — Gestores | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV} (aprovada pelo Dennis em 07/12/2026)", TIT),
 ("Dados 100% fictícios (nomes, e-mails e usuários inventados). ZGE é tabela customizada do Protheus (Z*): todos os campos são do modelo.", PRETO),
 ("", PRETO), ("Abas", NEG),
 ("ZGE — cadastro: uma linha por gestor. Colunas de controle à direita alimentam a aba Checagens.", PRETO),
 ("Premissas — alçada por nível (editável), datas e estabelecimentos (cópia da SM0 v1).", PRETO),
 ("CTT_ref — cópia da CTT v1 só para checagem (código, descrição, classe, CTT_RESP, lotação). Não é modelagem: a relação oficial CTT × ZGE fica na silver (Etapa 5) e no Power BI (Etapa 6). Testa se todo CTT_RESP existe na ZGE (fecha a Checagem 16 da CTT).", PRETO),
 ("Dicionario — campos, tipo e uso.", PRETO), ("Dominios — valores permitidos (listas de validação).", PRETO),
 ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO), ("Decisoes — decisões propostas (coluna F para o seu comentário).", PRETO),
 ("", PRETO), ("Legenda de cores", NEG),
 ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
 ("Fonte preta = fórmula | linhas com fundo azul-claro = diretoria", PRETO), ("Fonte verde = vínculo com outra aba", VERDE), ("", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Hierarquia: Diretoria geral (G014) › 3 diretores (G001 industrial, G002 comercial, G003 administrativo-financeiro) › gerentes e coordenadores.", PRETO),
 ("Uso a jusante: CTT_RESP → ZGE; ZAJ (ajustes) usa a alçada; ZJD_GESTOR e ZJD_REVISOR → ZGE; ZPA e ZSV (metas e savings) por gestor.", PRETO),
 ("Fórmulas em INDEX/CORRESP (sem PROCX): calculam no Excel 365 e em versões anteriores.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=14, column=1).fill = FAMA; ws.column_dimensions["A"].width = 150

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas da ZGE"; wp["A1"].font = TIT
cab(wp, 3, ["Nível (ZGE_NIVEL)", "Ordem", "Alçada por ajuste (R$)", "Uso"], [26, 10, 22, 90], {
 "Nível (ZGE_NIVEL)": "Nível hierárquico do gestor. Mesma lista da aba Dominios.",
 "Ordem": "Posição na hierarquia (1 = topo). O superior precisa ter ordem menor. Checagem 4.",
 "Alçada por ajuste (R$)": "Valor máximo de um ajuste (ZAJ: remanejamento, pedido de verba, saving) que o gestor aprova sozinho. Acima disso sobe ao superior. Editável.",
 "Uso": "Papel do nível."})
niv = [(DG, 1, 5000000, "Aprova o orçamento consolidado e ajustes acima da alçada dos diretores."),
       (DIR, 2, 1000000, "Aprova ajustes da sua área até a alçada; acima, sobe à diretoria geral."),
       (GER, 3, 200000, "Aprova ajustes dos seus centros até a alçada."),
       (COO, 4, 50000, "Aprova ajustes pequenos dos seus centros.")]
for r, (a, b, c, d) in enumerate(niv, 4):
    wp.cell(row=r, column=1, value=a).font = PRETO; wp.cell(row=r, column=2, value=b).font = PRETO
    x = wp.cell(row=r, column=3, value=c); x.font = AZUL; x.fill = FAMA; x.number_format = "#,##0"
    wp.cell(row=r, column=4, value=d).font = PRETO
NV = lambda c: f"Premissas!${c}$4:${c}$7"
wp["A9"] = "Outras premissas"; wp["A9"].font = NEG
cab(wp, 10, ["Premissa", "Valor", "Uso"], None, {
 "Premissa": "Nome do parâmetro.", "Valor": "Valor editável (fonte azul). Usado nas fórmulas das abas ZGE e Checagens.",
 "Uso": "Onde e como o parâmetro é usado."})
outras = [("Início dos dados do modelo", D(2024, 1, 1), "Todo gestor da v1 já está no cargo antes desta data (histórico 2024–2026 sem troca de gestor). Checagem 9."),
          ("Recuo do organograma (texto repetido por nível)", "    ", "Usado na coluna Organograma."),
          ("Domínio dos e-mails fictícios", "@lupularia.example", "Sufixo obrigatório do ZGE_EMAIL (domínio reservado .example, não existe). Checagem 7.")]
for r, (a, b, c) in enumerate(outras, 11):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    x.number_format = "dd/mm/yyyy" if isinstance(b, datetime.date) else "@"
    wp.cell(row=r, column=3, value=c).font = PRETO
PINI, PREC, PDOM = "Premissas!$B$11", "Premissas!$B$12", "Premissas!$B$13"
wp["A16"] = "Estabelecimentos (referência: SM0 v1, aprovada em 07/12/2026)"; wp["A16"].font = NEG
cab(wp, 17, ["EMPFIL", "Estabelecimento", "Início da operação"], None, {
 "EMPFIL": "Chave do estabelecimento (M0_CODIGO + M0_CODFIL), cópia da SM0 v1 (D36).",
 "Estabelecimento": "Nome curto (M0_FILIAL), cópia da SM0 v1.",
 "Início da operação": "M0_ZINIOPE da SM0. ZGE_DTINI não pode ser anterior à operação do estabelecimento de lotação. Checagem 9."})
ref = [("0101", "Matriz Campinas", D(2018, 3, 1)), ("0102", "Filial Ribeirão Preto", D(2021, 8, 1)), ("0201", "Subsidiária São Paulo", D(2022, 4, 1))]
for r, row in enumerate(ref, 18):
    for c, v in enumerate(row, 1):
        x = wp.cell(row=r, column=c, value=v); x.font = VERDE
        x.number_format = "dd/mm/yyyy" if isinstance(v, datetime.date) else "@"
REF = lambda c: f"Premissas!${c}$18:${c}$20"

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
doms = {"ZGE_NIVEL": [DG, DIR, GER, COO], "ZGE_BLOQ": ["1", "2"], "ZGE_REVISO": ["S", "N"]}
cab(wd, 1, list(doms), [18, 10, 12], {k: f"Valores permitidos para {k} (lista de validação na aba ZGE)." for k in doms})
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
 "CTT_CUSTO": "Código do centro, cópia da CTT v1 (aprovada em 07/12/2026). Aba só para checagem de FK (D08): a relação oficial CTT × ZGE fica na silver e no Power BI.",
 "CTT_DESC01": "Descrição do centro, cópia da CTT v1.",
 "CTT_CLASSE": "1 = sintético; 2 = analítico (recebe lançamento). Cópia da CTT v1.",
 "CTT_RESP": "Gestor responsável pelo centro (FK para ZGE_CODIGO). Cópia da CTT v1.",
 "CTT_ZEMPFI": "Estabelecimento de lotação do centro analítico (EMPFIL). Cópia da CTT v1.",
 "Ctrl: RESP na ZGE": "Controle. 1 se CTT_RESP não existe na ZGE ou se repete. Checagem 13 (substitui a Checagem 16 da CTT, que estava em ALERTA).",
 "Ctrl: RESP ativo": "Controle. 1 se o gestor responsável está bloqueado (ZGE_BLOQ = 1) ou tem data de saída. Checagem 14."})
for i, (cod, desc, cl, resp, emp) in enumerate(CTTR, 2):
    for c, v in enumerate((cod, desc, cl, resp, emp), 1):
        x = wr.cell(row=i, column=c, value=v or None); x.font = VERDE; x.number_format = "@"
        if cl == "1": x.fill = FSIN
    wr[f"F{i}"] = f'=IF(COUNTIFS(ZGE!$B$2:$B$200,D{i})=1,0,1)'
    wr[f"G{i}"] = f'=IFERROR(IF(OR(INDEX(ZGE!$M$2:$M$200,MATCH(D{i},ZGE!$B$2:$B$200,0))="1",INDEX(ZGE!$L$2:$L$200,MATCH(D{i},ZGE!$B$2:$B$200,0))<>""),1,0),1)'
    for c in "FG": wr[f"{c}{i}"].font = PRETO; wr[f"{c}{i}"].fill = FINA
wr.freeze_panes = "B2"; wr.auto_filter.ref = f"A1:G{lr}"

# ---------------- ZGE ----------------
wz = wb.create_sheet("ZGE")
cols = ["ZGE_FILIAL", "ZGE_CODIGO", "ZGE_NOME", "ZGE_CARGO", "ZGE_NIVEL", "ZGE_SUPER", "ZGE_CUSTO", "ZGE_EMPFI",
        "ZGE_EMAIL", "ZGE_USRPRO", "ZGE_DTINI", "ZGE_DTFIM", "ZGE_BLOQ", "ZGE_REVISO", "ZGE_ALCADA",
        "Superior (nome)", "Centro de lotação", "Estabelecimento", "Organograma", "Centros sob gestão", "Analíticos sob gestão", "Papel",
        "Ctrl: qtd código", "Ctrl: superior", "Ctrl: nível do superior", "Ctrl: centro de lotação", "Ctrl: fora do domínio",
        "Ctrl: e-mail", "Ctrl: usuário", "Ctrl: alçada", "Ctrl: data de início", "Ctrl: atributos vazios",
        "Ctrl: sem papel", "Ctrl: empresa dos centros"]
larg = [8, 9, 28, 40, 15, 9, 9, 9, 34, 10, 11, 11, 7, 8, 14, 26, 36, 20, 48, 10, 10, 80] + [11] * 12
dic = [
 ("ZGE_FILIAL", "C", 2, "Filial dona do registro. Vazio = ZGE compartilhada (mesmo critério de CT1 e CTT).", "Vazio"),
 ("ZGE_CODIGO", "C", 6, "Código do gestor (chave primária). G + 3 dígitos. É o valor gravado em CTT_RESP, ZAJ, ZJD, ZPA e ZSV.", "Único"),
 ("ZGE_NOME", "C", 40, "Nome do gestor (fictício).", "Texto"),
 ("ZGE_CARGO", "C", 50, "Cargo.", "Texto"),
 ("ZGE_NIVEL", "C", 15, "Nível hierárquico: Diretoria geral, Diretoria, Gerência ou Coordenação. Define a ordem e a alçada (Premissas).", "Dominios"),
 ("ZGE_SUPER", "C", 6, "Superior imediato (FK para ZGE_CODIGO). Vazio só na diretoria geral. Destino do ajuste que passa da alçada.", "FK → ZGE"),
 ("ZGE_CUSTO", "C", 9, "Centro de custo de lotação do gestor (FK para CTT_CUSTO, só analítico). Recebe o custo de pessoal do gestor. Não confundir com os centros sob gestão (CTT_RESP).", "FK → CTT"),
 ("ZGE_EMPFI", "C", 4, "Fórmula. Estabelecimento de lotação (EMPFIL, D36), lido do centro de lotação na CTT.", "0101, 0102, 0201"),
 ("ZGE_EMAIL", "C", 60, "E-mail fictício para workflow de aprovação (ZAJ) e cobrança de justificativas (ZJD). Domínio em Premissas.", "Único"),
 ("ZGE_USRPRO", "C", 6, "Código do usuário no Protheus (SYS_USR). Liga o login à ZGE para filtros e aprovações.", "Único"),
 ("ZGE_DTINI", "D", 8, "Início no cargo. Não pode ser anterior à operação do estabelecimento nem posterior ao início dos dados.", "Data"),
 ("ZGE_DTFIM", "D", 8, "Saída do cargo. Vazio = ativo. Na v1 todos ativos.", "Data ou vazio"),
 ("ZGE_BLOQ", "C", 1, "Registro bloqueado: 1 = sim; 2 = não.", "Dominios"),
 ("ZGE_REVISO", "C", 1, "S = pode revisar justificativas de desvio (ZJD_REVISOR) e aceitar ou contestar; N = não.", "Dominios"),
 ("ZGE_ALCADA", "N", 14, "Fórmula. Alçada por ajuste em R$, pelo nível (Premissas). Usada para rotear aprovações da ZAJ.", "R$"),
]
DD = {d[0]: d[3] for d in dic}
EXTRA = {
 "Superior (nome)": "Fórmula (INDEX/CORRESP). Nome do superior imediato.",
 "Centro de lotação": "Fórmula (INDEX/CORRESP). Descrição do centro de lotação (CTT_ref).",
 "Estabelecimento": "Fórmula (INDEX/CORRESP). Nome do estabelecimento de lotação (Premissas, cópia da SM0).",
 "Organograma": "Fórmula. Código, nome e cargo recuados pela ordem do nível, para ler a ZGE como organograma.",
 "Centros sob gestão": "Fórmula. Quantos centros (sintéticos e analíticos) têm este gestor em CTT_RESP.",
 "Analíticos sob gestão": "Fórmula. Quantos centros analíticos (que recebem lançamento) têm este gestor em CTT_RESP. Base do orçamento e das justificativas por gestor.",
 "Papel": "Escopo do gestor e uso no modelo.",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: superior": "Controle. 1 se o superior não existe, aponta para si mesmo, ou falta fora da diretoria geral. Checagem 2.",
 "Ctrl: nível do superior": "Controle. 1 se o superior não está num nível acima (ordem menor). Impede ciclos. Checagem 3.",
 "Ctrl: centro de lotação": "Controle. 1 se ZGE_CUSTO não existe na CTT ou é sintético. Checagem 4.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Checagem 5.",
 "Ctrl: e-mail": "Controle. 1 se o e-mail se repete ou não termina com o domínio fictício. Checagem 6.",
 "Ctrl: usuário": "Controle. 1 se o usuário Protheus se repete ou não tem 6 dígitos. Checagem 7.",
 "Ctrl: alçada": "Controle. 1 se a alçada não é menor que a do superior. Checagem 8.",
 "Ctrl: data de início": "Controle. 1 se ZGE_DTINI vazia, posterior ao início dos dados ou anterior à operação do estabelecimento; ou ZGE_DTFIM anterior a ZGE_DTINI. Checagem 9.",
 "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios (código, nome, cargo, nível, centro, e-mail, usuário, bloqueio, revisor). Esperado: 0. Checagem 10.",
 "Ctrl: sem papel": "Controle. 1 se gestor ativo não responde por nenhum centro e não é revisor. Checagem 11.",
 "Ctrl: empresa dos centros": "Controle. Analíticos sob gestão em empresa diferente da lotação do gestor (exceto diretoria). Checagem 12.",
}
cab(wz, 1, cols, larg, {**DD, **EXTRA})
wz.freeze_panes = "D2"
n = len(GE); last = n + 1
R = lambda c: f"${c}$2:${c}${last}"
for i, (cod, nome, cargo, nivel, sup, cc, ini, rev, papel) in enumerate(GE, 2):
    k = i - 1
    email = nome.split()[0].lower().translate(str.maketrans("áéíóúâêôãõç", "aeiouaeoaoc")) + "." + \
            nome.split()[-1].lower().translate(str.maketrans("áéíóúâêôãõç", "aeiouaeoaoc")) + "@lupularia.example"
    vals = {"B": cod, "C": nome, "D": cargo, "E": nivel, "F": sup, "G": cc, "I": email, "J": f"{100 + k:06d}",
            "K": ini, "M": "2", "N": rev}
    for col, v in vals.items():
        c = wz[f"{col}{i}"]; c.value = v if v != "" else None; c.font = AZUL
        c.number_format = "dd/mm/yyyy" if col == "K" else "@"
    wz[f"L{i}"].number_format = "dd/mm/yyyy"; wz[f"L{i}"].font = AZUL
    wz[f"H{i}"] = f'=IFERROR(INDEX({RR("E")},MATCH(G{i},{RR("A")},0)),"")'
    wz[f"O{i}"] = f'=IFERROR(INDEX({NV("C")},MATCH(E{i},{NV("A")},0)),0)'
    wz[f"P{i}"] = f'=IF(F{i}="","",IFERROR(INDEX({R("C")},MATCH(F{i},{R("B")},0)),"NÃO ENCONTRADO"))'
    wz[f"Q{i}"] = f'=IFERROR(INDEX({RR("B")},MATCH(G{i},{RR("A")},0)),"NÃO ENCONTRADO")'
    wz[f"R{i}"] = f'=IFERROR(INDEX({REF("B")},MATCH(H{i},{REF("A")},0)),"NÃO ENCONTRADO")'
    wz[f"S{i}"] = f'=REPT({PREC},IFERROR(MATCH(E{i},{NV("A")},0),1)-1)&B{i}&" - "&C{i}&" ("&D{i}&")"'
    wz[f"T{i}"] = f'=COUNTIFS({RR("D")},B{i})'
    wz[f"U{i}"] = f'=COUNTIFS({RR("D")},B{i},{RR("C")},"2")'
    wz[f"V{i}"] = papel
    wz[f"W{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wz[f"X{i}"] = f'=IF(F{i}="",IF(E{i}="{DG}",0,1),IF(F{i}=B{i},1,IF(COUNTIFS({R("B")},F{i})=1,0,1)))'
    wz[f"Y{i}"] = (f'=IF(F{i}="",0,IFERROR(IF(INDEX({NV("B")},MATCH(INDEX({R("E")},MATCH(F{i},{R("B")},0)),{NV("A")},0))'
                   f'<INDEX({NV("B")},MATCH(E{i},{NV("A")},0)),0,1),1))')
    wz[f"Z{i}"] = f'=IF(COUNTIFS({RR("A")},G{i},{RR("C")},"2")=1,0,1)'
    wz[f"AA{i}"] = "+".join(f'IF(COUNTIFS({DR[k2]},{c}{i})=0,1,0)' for k2, c in [("ZGE_NIVEL", "E"), ("ZGE_BLOQ", "M"), ("ZGE_REVISO", "N")])
    wz[f"AA{i}"] = "=" + wz[f"AA{i}"].value
    wz[f"AB{i}"] = f'=IF(COUNTIFS({R("I")},I{i})>1,1,IF(RIGHT(I{i},LEN({PDOM}))={PDOM},0,1))'
    wz[f"AC{i}"] = f'=IF(COUNTIFS({R("J")},J{i})>1,1,IF(AND(LEN(J{i})=6,ISNUMBER(--J{i})),0,1))'
    wz[f"AD{i}"] = f'=IF(F{i}="",0,IFERROR(IF(O{i}<INDEX({R("O")},MATCH(F{i},{R("B")},0)),0,1),1))'
    wz[f"AE{i}"] = (f'=IF(K{i}="",1,IF(K{i}>={PINI},1,IF(AND(L{i}<>"",L{i}<K{i}),1,'
                    f'IFERROR(IF(K{i}<INDEX({REF("C")},MATCH(H{i},{REF("A")},0)),1,0),1))))')
    wz[f"AF{i}"] = f'=(B{i}="")+(C{i}="")+(D{i}="")+(E{i}="")+(G{i}="")+(I{i}="")+(J{i}="")+(M{i}="")+(N{i}="")'
    wz[f"AG{i}"] = f'=IF(OR(M{i}="1",L{i}<>""),0,IF(OR(T{i}>0,N{i}="S"),0,1))'
    wz[f"AH{i}"] = (f'=IF(OR(E{i}="{DG}",E{i}="{DIR}"),0,'
                    f'U{i}-COUNTIFS({RR("D")},B{i},{RR("C")},"2",{RR("E")},LEFT(H{i},2)&"*"))')
    for c in range(8, len(cols) + 1):
        cell = wz.cell(row=i, column=c)
        if c in (8, 15) or c >= 16: cell.font = PRETO
        if c >= 23: cell.fill = FINA
    wz[f"O{i}"].number_format = "#,##0"
    wz[f"V{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    for c in range(1, 23):
        cell = wz.cell(row=i, column=c); cell.border = BORDA
        if nivel in (DG, DIR): cell.fill = FSIN
for k2, col in [("ZGE_NIVEL", "E"), ("ZGE_BLOQ", "M"), ("ZGE_REVISO", "N")]:
    dv = DataValidation(type="list", formula1="=" + DR[k2], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
dv = DataValidation(type="list", formula1=f"={R('B')}", allow_blank=True); wz.add_data_validation(dv); dv.add(f"F2:F{last}")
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
chk = [("Código do gestor único (PK)", f'=COUNTIFS({Z("W")},">1")', "Gestores com código repetido."),
 ("Superior existe (só a diretoria geral sem superior)", f'=SUM({Z("X")})', "ZGE_SUPER inexistente, igual ao próprio código ou vazio fora do topo."),
 ("Superior em nível acima (sem ciclos)", f'=SUM({Z("Y")})', "Ex.: coordenador acima de gerente. Ordem dos níveis em Premissas."),
 ("Centro de lotação existe na CTT e é analítico", f'=SUM({Z("Z")})', "ZGE_CUSTO inexistente ou sintético."),
 ("Valores dentro dos domínios", f'=SUM({Z("AA")})', "Valores fora das listas da aba Dominios."),
 ("E-mail único e com o domínio fictício", f'=SUM({Z("AB")})', "E-mail repetido ou fora do domínio de Premissas."),
 ("Usuário Protheus único com 6 dígitos", f'=SUM({Z("AC")})', "ZGE_USRPRO repetido ou mal formatado."),
 ("Alçada menor que a do superior", f'=SUM({Z("AD")})', "Alçadas em Premissas fora de ordem."),
 ("Data de início entre a operação do estabelecimento e o início dos dados", f'=SUM({Z("AE")})', "Gestor que entra depois de 01/2024 ou antes do estabelecimento existir."),
 ("Atributos obrigatórios preenchidos", f'=SUM({Z("AF")})', "Campos obrigatórios vazios."),
 ("Todo gestor ativo responde por centro ou é revisor", f'=SUM({Z("AG")})', "Gestor sem papel no modelo: excluir ou atribuir centro."),
 ("Analíticos sob gestão na mesma empresa da lotação (gerência e coordenação)", f'=SUM({Z("AH")})', "Gerente da empresa 01 respondendo por centro da empresa 02 (ou o contrário)."),
 ("Todo CTT_RESP existe na ZGE (fecha a Checagem 16 da CTT)", f'=SUM(CTT_ref!{"$F$2:$F$" + str(lr)})', "Centro da CTT com gestor inexistente na ZGE."),
 ("Responsável de centro está ativo", f'=SUM(CTT_ref!{"$G$2:$G$" + str(lr)})', "Centro sob gestor bloqueado ou com data de saída: trocar CTT_RESP."),
]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=3, value=f).font = VERDE; wk.cell(row=r, column=4, value=0).font = AZUL
    wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")').font = PRETO
    wk.cell(row=r, column=6, value=como).font = PRETO
extra = [("Gestores usados em ZAJ, ZJD, ZPA e ZSV existem e estão ativos na data do fato", "ALERTA", "Entra quando houver fatos (Etapa 3)."),
         ("Ajuste (ZAJ) acima da alçada aprovado pelo superior", "ALERTA", "Entra com a ZAJ (Etapa 3).")]
r0 = len(chk) + 2
for k, (t, s, como) in enumerate(extra):
    r = r0 + k
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=5, value=s).font = PRETO; wk.cell(row=r, column=6, value=como).font = PRETO
r = r0 + len(extra) + 1
wk.cell(row=r, column=2, value="Resumo").font = NEG
wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")').font = PRETO; wk.cell(row=r, column=4, value="erros").font = PRETO
lin = [("Gestores (total)", f'=COUNTA({Z("B")})')] + [(nv, f'=COUNTIFS({Z("E")},"{nv}")') for nv in (DG, DIR, GER, COO)] + \
      [("Revisores de justificativas (ZGE_REVISO = S)", f'=COUNTIFS({Z("N")},"S")'),
       ("Centros da CTT com responsável", f'=COUNTA(CTT_ref!$D$2:$D${lr})')]
for k, (t, f) in enumerate(lin, 1):
    wk.cell(row=r + k, column=2, value=t).font = PRETO; wk.cell(row=r + k, column=3, value=f).font = VERDE

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 52, 40, 72, 14, 46], {
 "#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."})
dec = [
 ("17 gestores G001–G017 exatamente como reservados na CTT v1, mais G018 (coordenadora de FP&A) como revisora das justificativas", "Só os 17 da CTT; revisor da ZJD fora da ZGE", "ZJD_REVISOR é FK para ZGE (modelo v0.1). A Controladoria precisa de alguém que revise sem ser dona de centro. Não muda a CTT v1.", "Aprovada (Dennis), D46"),
 ("Dois vínculos distintos com a CTT: ZGE_CUSTO = onde o gestor está lotado (custo de pessoal); CTT_RESP = centros sob gestão", "Um só campo (lotação = responsabilidade)", "Um gerente responde por vários centros (ex.: G004 por 4 centros), mas o salário cai em um só. Diretores não têm centro próprio na CTT v1.", "Aprovada (Dennis), D47"),
 ("Diretores lotados em centros existentes: industrial em 205101 (vai ao CPV pelo rateio), comercial em 302101, adm-fin em 402101, geral em 401101", "Criar centros de diretoria por área (muda a CTT v1)", "Evita reabrir a CTT aprovada. O diretor industrial em centro de apoio da fábrica mantém o custo dele no CPV por absorção.", "Aprovada (Dennis), D48"),
 ("Hierarquia em 4 níveis (Diretoria geral, Diretoria, Gerência, Coordenação) com ZGE_SUPER; alçada por nível em Premissas (5 mi, 1 mi, 200 mil, 50 mil por ajuste)", "Alçada individual digitada por gestor", "Uma premissa por nível é mais fácil de simular e testar. Fluxo de aprovação como no Protheus (aprovador é a pessoa, não a árvore de centros): o 1º aprovador é o CTT_RESP do centro; acima da alçada, sobe pelo ZGE_SUPER (organograma).", "Aprovada (Dennis), D49"),
 ("G008 (PCP Campinas e suprimentos 405101) reporta ao diretor industrial, embora 405101 esteja na área 4", "Reportar ao diretor adm-fin", "Reflete a CTT v1 (G008 nos dois centros). A Checagem 12 só olha empresa, não área: a mistura é intencional e documentada.", "Aprovada (Dennis), D50"),
 ("ZGE sem histórico na v1: todos os gestores no cargo antes de 01/2024 e ativos até hoje (ZGE_DTFIM vazio)", "Simular troca de gestor em 2024–2026", "CTT_RESP não tem vigência; uma troca exigiria histórico na CTT. Pode entrar depois como evento de cenário.", "Aprovada (Dennis), D51"),
 ("Dados pessoais fictícios: e-mail no domínio reservado lupularia.example e usuário Protheus 000101–000118", "E-mails em domínio .com.br", "O domínio .example não existe (RFC 2606): nenhum e-mail real é gerado no portfólio público.", "Aprovada (Dennis), D52"),
 ("Aba CTT_ref = cópia da CTT v1 só para as checagens de FK (D08), sem colunas de análise; a relação oficial CTT × ZGE fica na silver (Etapa 5) e no Power BI (Etapa 6)", "Remover a aba e testar a FK só no Python", "Mantém a checagem visível no Excel, como o bloco da SM0 em Premissas da CTT. Quem abre o arquivo vê o teste sem rodar script.", "Aprovada (Dennis), D45"),
]
for r, row in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1).font = PRETO
    for c, val in enumerate(row, 2):
        cell = wdc.cell(row=r, column=c, value=val); cell.font = PRETO; cell.alignment = Alignment(wrap_text=True, vertical="top")
    wdc.cell(row=r, column=6).font = AZUL

for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("ZGE", offset=-4)
wb.save(OUT); print("ok", n, "gestores;", len(CTTR), "centros na CTT_ref; abas:", wb.sheetnames)
