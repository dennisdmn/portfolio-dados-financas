# Gerador da SE4 (condições de pagamento) — Etapa 2, padrão do gera_zge.py
# uso: python3 gera_se4.py saida.xlsx revisao
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
OUT, REV = sys.argv[1], sys.argv[2]
APROV = "09/12/2026"
F = "Arial"
AZUL = Font(name=F, size=10, color="0000FF"); PRETO = Font(name=F, size=10); NEG = Font(name=F, size=10, bold=True)
TIT = Font(name=F, size=13, bold=True); CAB = Font(name=F, size=10, bold=True, color="FFFFFF")
FCAB = PatternFill("solid", fgColor="1F3864"); FAMA = PatternFill("solid", fgColor="FFF2CC"); FINA = PatternFill("solid", fgColor="F2F2F2")
BORDA = Border(bottom=Side(style="thin", color="BFBFBF"))
wb = Workbook(); wb.calculation.fullCalcOnLoad = True
def cab(ws, row, nomes, larg, notas):
    for i, n in enumerate(nomes, 1):
        c = ws.cell(row=row, column=i, value=n); c.font, c.fill = CAB, FCAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(i)].width = larg[i - 1]
        t = notas.get(n); assert t, (ws.title, n)
        cm = Comment(t, "Modelo"); cm.width, cm.height = 320, 110; c.comment = cm
def wrap(ws, r1, r2, c1, c2):
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1): ws.cell(row=r, column=c).alignment = Alignment(wrap_text=True, vertical="top")

CAN = [("1", "Distribuidores", 56), ("2", "Bares e restaurantes", 28), ("3", "Taproom e e-commerce", 30), ("4", "Exportação", 60)]
MEIOS = ["PIX / dinheiro", "Cartão de crédito", "Boleto", "Câmbio a prazo", "Câmbio antecipado"]
# código, cond, descrição, canal, meio
SE = [("001", "0", "À vista - PIX ou dinheiro", "3", MEIOS[0]),
 ("002", "30", "Cartão de crédito - recebível da adquirente D+30", "3", MEIOS[1]),
 ("003", "14", "Bares - 14 dias", "2", MEIOS[2]), ("004", "21", "Bares - 21 dias", "2", MEIOS[2]),
 ("005", "28", "Bares - 28 dias", "2", MEIOS[2]), ("006", "14,28", "Bares - 14/28 dias (2x)", "2", MEIOS[2]),
 ("007", "28", "Distribuidor - 28 dias", "1", MEIOS[2]), ("008", "28,42", "Distribuidor - 28/42 dias (2x)", "1", MEIOS[2]),
 ("009", "28,42,56", "Distribuidor - 28/42/56 dias (3x)", "1", MEIOS[2]),
 ("010", "0", "Bares - à vista (cliente novo, sem limite de crédito)", "2", MEIOS[0]),
 ("011", "60", "Exportação - 60 dias", "4", MEIOS[3]), ("012", "0", "Exportação - pagamento antecipado", "4", MEIOS[4])]
n = len(SE); last = n + 1

# LEIAME
ws = wb.active; ws.title = "LEIAME"
txt = [(f"SE4 — Condições de pagamento | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV} (aprovada pelo Dennis em 09/12/2026)", TIT),
 ("Dados 100% fictícios. SE4 é tabela padrão do Protheus (campos E4_*); campos E4_Z* são customizados do modelo.", PRETO), ("", PRETO),
 ("Abas", NEG), ("SE4 — cadastro: uma linha por condição. Colunas de cálculo e controle à direita.", PRETO),
 ("Premissas — canais de venda (proposta de ZCN) com prazo máximo permitido (editável).", PRETO),
 ("Reaproveitamento — o que veio do chat 01 (Fluxo de Caixa 13 Semanas) e o que foi refeito.", PRETO),
 ("Dicionario, Dominios, Checagens, Decisoes — como nas demais dimensões (coluna F de Decisoes é para seu comentário).", PRETO), ("", PRETO),
 ("Fonte azul = entrada | fundo amarelo = premissa-chave | fonte preta = fórmula | cinza = controle", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Uso a jusante: A1_COND (SA1), F2_COND (SF2), C5_CONDPAG (pedido) e E1 (parcelas) apontam para E4_CODIGO.", PRETO),
 ("Fórmulas só com MID/SUBSTITUTE/INDEX/CORRESP: calculam no Excel 365 e em versões anteriores.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.column_dimensions["A"].width = 130

# Premissas
wp = wb.create_sheet("Premissas"); wp["A1"] = "Premissas da SE4"; wp["A1"].font = TIT
cab(wp, 3, ["Canal (ZCN_CODIGO)", "Canal", "Prazo máximo (dias)", "Condições cadastradas"], [20, 28, 20, 22], {
 "Canal (ZCN_CODIGO)": "Código proposto para o canal (D03). A tabela ZCN ainda será construída; estes códigos ficam reservados.",
 "Canal": "Nome do canal de venda.",
 "Prazo máximo (dias)": "Maior prazo que o canal pode receber (D29). Editável. Condição acima disso gera erro na Checagem 3.",
 "Condições cadastradas": "Fórmula. Quantas condições da SE4 pertencem ao canal. Checagem 8."})
for r, (c, nm, mx) in enumerate(CAN, 4):
    wp.cell(row=r, column=1, value=c).number_format = "@"; wp.cell(row=r, column=2, value=nm)
    x = wp.cell(row=r, column=3, value=mx); x.font = AZUL; x.fill = FAMA
    wp.cell(row=r, column=4, value=f'=COUNTIFS(SE4!$H$2:$H${last},A{r})')
    for c2 in (1, 2, 4): wp.cell(row=r, column=c2).font = PRETO
PC = lambda c: f"Premissas!${c}$4:${c}$7"

# Dominios
wd = wb.create_sheet("Dominios")
doms = {"E4_TIPO": ["1"], "E4_MSBLQL": ["1", "2"], "E4_ZCANAL": [c[0] for c in CAN], "E4_ZMEIO": MEIOS}
cab(wd, 1, list(doms), [12, 12, 12, 24], {k: f"Valores permitidos para {k} (lista de validação na aba SE4)." for k in doms})
DR = {}
for j, (k, v) in enumerate(doms.items(), 1):
    for i, x in enumerate(v, 2):
        wd.cell(row=i, column=j, value=x).font = AZUL; wd.cell(row=i, column=j).number_format = "@"
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(v) + 1}"

# SE4
wz = wb.create_sheet("SE4")
cols = ["E4_FILIAL", "E4_CODIGO", "E4_TIPO", "E4_COND", "E4_DESCRI", "E4_ACRSFIN", "E4_MSBLQL", "E4_ZCANAL", "E4_ZMEIO",
        "Canal (nome)", "Nº parcelas", "Prazo médio (dias)", "Prazo máximo (dias)", "Modalidade", "Parcela 1", "Parcela 2", "Parcela 3",
        "Ctrl: qtd código", "Ctrl: formato da condição", "Ctrl: prazo acima do canal", "Ctrl: fora do domínio", "Ctrl: atributos vazios",
        "Ctrl: meio × prazo", "Ctrl: condição repetida no canal"]
dic = [("E4_FILIAL", "C", 2, "Filial dona do registro. Vazio = condição compartilhada por todas as filiais (mesmo critério de CT1, CTT e ZGE).", "Vazio", "Padrão"),
 ("E4_CODIGO", "C", 3, "Código da condição (chave primária). 3 dígitos, 001–012 em uso; 013–099 reservados.", "Único", "Padrão"),
 ("E4_TIPO", "C", 1, "Tipo da condição. Modelo usa só o tipo 1 (prazos em dias corridos após a emissão). Tipos 2–9 do Protheus não foram usados.", "Dominios", "Padrão"),
 ("E4_COND", "C", 40, "Prazos em dias, separados por vírgula, um por parcela (ex.: 28,42,56). '0' = à vista. Até 3 parcelas, em ordem crescente, de valores iguais.", "Lista de dias", "Padrão"),
 ("E4_DESCRI", "C", 40, "Descrição da condição, exibida no pedido e na nota.", "Texto", "Padrão"),
 ("E4_ACRSFIN", "N", 5, "Acréscimo financeiro (%) aplicado ao preço. Zero em todas: o juro vem embutido no preço de lista.", "Percentual", "Padrão"),
 ("E4_MSBLQL", "C", 1, "Registro bloqueado: 1 = sim; 2 = não.", "Dominios", "Padrão"),
 ("E4_ZCANAL", "C", 1, "Canal de venda a que a condição se destina (FK para ZCN_CODIGO, D03). Controla o prazo máximo por canal.", "FK → ZCN", "Customizado"),
 ("E4_ZMEIO", "C", 20, "Meio de recebimento: PIX / dinheiro, Cartão de crédito, Boleto, Câmbio a prazo ou Câmbio antecipado. Define o tipo de título e a conta de recebimento na SE1.", "Dominios", "Customizado"),
 ("Canal (nome)", "-", "-", "Fórmula. Nome do canal (Premissas).", "-", "Cálculo"),
 ("Nº parcelas", "-", "-", "Fórmula. Quantidade de parcelas lidas de E4_COND.", "-", "Cálculo"),
 ("Prazo médio (dias)", "-", "-", "Fórmula. Média simples das parcelas (parcelas iguais). Referência de prazo contratado para o PMR (Etapa 3).", "-", "Cálculo"),
 ("Prazo máximo (dias)", "-", "-", "Fórmula. Última parcela.", "-", "Cálculo"),
 ("Modalidade", "-", "-", "Fórmula. À vista se o prazo máximo é zero; senão A prazo (D29).", "-", "Cálculo")]
EX = {
 "Parcela 1": "Fórmula. 1ª parcela (dias), extraída de E4_COND. Vazio se não existe.", "Parcela 2": "Fórmula. 2ª parcela (dias), extraída de E4_COND.", "Parcela 3": "Fórmula. 3ª parcela (dias), extraída de E4_COND.",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: formato da condição": "Controle. 1 se E4_COND tem item não numérico, negativo, fora de ordem crescente ou mais de 3 parcelas. Checagem 2.",
 "Ctrl: prazo acima do canal": "Controle. 1 se o prazo máximo passa do limite do canal (Premissas). Checagem 3.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Checagem 4.",
 "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios. Esperado: 0. Checagem 5.",
 "Ctrl: meio × prazo": "Controle. 1 se PIX/dinheiro ou câmbio antecipado têm prazo, ou se cartão, boleto ou câmbio a prazo não têm. Checagem 6.",
 "Ctrl: condição repetida no canal": "Controle. 1 se a mesma sequência de prazos aparece duas vezes no canal. Checagem 7."}
notas = {d[0]: d[3] for d in dic}; notas.update(EX)
cab(wz, 1, cols, [8, 9, 8, 14, 52, 10, 9, 9, 18, 24, 9, 11, 11, 11, 9, 9, 9] + [12] * 7, notas)
wz.freeze_panes = "C2"
R = lambda c: f"${c}$2:${c}${last}"
for i, (cod, cond, desc, can, meio) in enumerate(SE, 2):
    for col, v in {"B": cod, "C": "1", "D": cond, "E": desc, "G": "2", "H": can, "I": meio}.items():
        c = wz[f"{col}{i}"]; c.value = v; c.font = AZUL; c.number_format = "@"
    wz[f"F{i}"] = 0; wz[f"F{i}"].font = AZUL; wz[f"F{i}"].number_format = "0.00"
    wz[f"J{i}"] = f'=IFERROR(INDEX({PC("B")},MATCH(H{i},{PC("A")},0)),"NÃO ENCONTRADO")'
    for k, col in enumerate("OPQ", 1):
        wz[f"{col}{i}"] = f'=IFERROR(VALUE(TRIM(MID(SUBSTITUTE($D{i},",",REPT(" ",20)),{(k-1)*20+1},20))),"")'
    wz[f"K{i}"] = f"=COUNT(O{i}:Q{i})"; wz[f"L{i}"] = f"=IFERROR(AVERAGE(O{i}:Q{i}),0)"
    wz[f"M{i}"] = f"=IF(K{i}=0,0,MAX(O{i}:Q{i}))"; wz[f"N{i}"] = f'=IF(M{i}=0,"À vista","A prazo")'
    wz[f"R{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wz[f"S{i}"] = (f'=IF(OR(K{i}=0,K{i}<>LEN(D{i})-LEN(SUBSTITUTE(D{i},",",""))+1,K{i}>3,'
                   f'AND(K{i}>1,P{i}<=O{i}),AND(K{i}>2,Q{i}<=P{i}),MIN(O{i}:Q{i})<0),1,0)')
    wz[f"T{i}"] = f'=IFERROR(IF(M{i}>INDEX({PC("C")},MATCH(H{i},{PC("A")},0)),1,0),1)'
    wz[f"U{i}"] = "=" + "+".join(f'IF(COUNTIFS({DR[k]},{c}{i})=0,1,0)' for k, c in [("E4_TIPO", "C"), ("E4_MSBLQL", "G"), ("E4_ZCANAL", "H"), ("E4_ZMEIO", "I")])
    wz[f"V{i}"] = "=" + "+".join(f'({c}{i}="")' for c in "BCDEFGHI")
    wz[f"W{i}"] = f'=IF(OR(I{i}="{MEIOS[0]}",I{i}="{MEIOS[4]}"),IF(M{i}=0,0,1),IF(M{i}>0,0,1))'
    wz[f"X{i}"] = f'=IF(COUNTIFS({R("D")},D{i},{R("H")},H{i})>1,1,0)'
    for c in range(10, 25): wz.cell(row=i, column=c).font = PRETO
    for c in range(18, 25): wz.cell(row=i, column=c).fill = FINA
    for c in range(1, 10): wz.cell(row=i, column=c).border = BORDA
    wz[f"L{i}"].number_format = "0.0"
for k, col in [("E4_TIPO", "C"), ("E4_MSBLQL", "G"), ("E4_ZCANAL", "H"), ("E4_ZMEIO", "I")]:
    dv = DataValidation(type="list", formula1="=" + DR[k], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# Dicionario
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Descrição", "Valores / regra", "Origem"], [16, 6, 6, 110, 16, 14], {
 "Campo": "Nome do campo na SE4.", "Tipo": "C = caractere; N = numérico.", "Tam.": "Tamanho proposto (SX3).", "Descrição": "Significado do campo.",
 "Valores / regra": "Valores permitidos ou regra.", "Origem": "Padrão do Protheus, Customizado (Z) ou Cálculo (fórmula da planilha, não existe no ERP)."})
for r, row in enumerate(dic, 2):
    for c, v in enumerate(row, 1): wdi.cell(row=r, column=c, value=v).font = PRETO
wrap(wdi, 2, len(dic) + 1, 4, 4)

# Checagens
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 60, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com a aba SE4: quantidade de casos que falham.",
 "Esperado": "Valor esperado (entrada).", "Status": "OK = igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.", "Como ler": "O que significa e o que corrigir."})
Z = lambda c: f"SE4!{R(c)}"
chk = [("Código da condição único (PK)", f'=COUNTIFS({Z("R")},">1")', "Códigos repetidos."),
 ("Formato de E4_COND válido (até 3 parcelas, crescentes)", f'=SUM({Z("S")})', "Texto fora do padrão, parcelas fora de ordem ou mais de 3."),
 ("Prazo máximo dentro do limite do canal", f'=SUM({Z("T")})', "Condição com prazo maior que o permitido em Premissas."),
 ("Valores dentro dos domínios", f'=SUM({Z("U")})', "Valores fora das listas da aba Dominios."),
 ("Atributos obrigatórios preenchidos", f'=SUM({Z("V")})', "Campos obrigatórios vazios."),
 ("Meio de recebimento coerente com o prazo", f'=SUM({Z("W")})', "PIX ou câmbio antecipado com prazo; cartão, boleto ou câmbio a prazo à vista."),
 ("Sem condição repetida dentro do canal", f'=SUM({Z("X")})', "Mesma sequência de prazos duas vezes no canal."),
 ("Todo canal tem ao menos uma condição", f'=COUNTIFS(Premissas!$D$4:$D$7,0)', "Canal sem condição: não há como faturar."),
]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1); wk.cell(row=r, column=2, value=t); wk.cell(row=r, column=3, value=f)
    wk.cell(row=r, column=4, value=0).font = AZUL; wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")'); wk.cell(row=r, column=6, value=como)
r0 = len(chk) + 2
for k, (t, como) in enumerate([("Toda A1_COND (SA1) existe na SE4", "Entra com a SA1 (próxima dimensão)."),
                               ("Parcelas do SE1 batem com a condição da SE4", "Entra com a SE1 (Etapa 3).")]):
    wk.cell(row=r0 + k, column=1, value=r0 + k - 1); wk.cell(row=r0 + k, column=2, value=t); wk.cell(row=r0 + k, column=5, value="ALERTA"); wk.cell(row=r0 + k, column=6, value=como)
r = r0 + 3
wk.cell(row=r, column=2, value="Resumo").font = NEG; wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")'); wk.cell(row=r, column=4, value="erros")
for k, (t, f) in enumerate([("Condições (total)", f'=COUNTA({Z("B")})'), ("À vista", f'=COUNTIFS({Z("N")},"À vista")'), ("A prazo", f'=COUNTIFS({Z("N")},"A prazo")')], 1):
    wk.cell(row=r + k, column=2, value=t); wk.cell(row=r + k, column=3, value=f)
for row in wk.iter_rows(min_row=2):
    for c in row:
        if c.value is not None and c.column != 4: c.font = PRETO
wrap(wk, 2, r + 3, 2, 2); wrap(wk, 2, r + 3, 6, 6)

# Decisoes
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 55, 38, 70, 14, 40], {
 "#": "Número da decisão (ID D64+ atribuído na aprovação).", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis); entrada livre."})
dec = [("12 condições (001–012) cobrindo os 4 canais da D03 e os prazos da D29; 013–099 reservados", "Uma condição por cliente", "D29 define prazos por canal; cadastro enxuto, cliente escolhe entre poucas condições."),
 ("Só tipo 1 do Protheus: prazos em dias corridos em E4_COND, lista separada por vírgula, até 3 parcelas iguais", "Tipos 2–9 (dia fixo, fora a dezena etc.)", "Cobre 28/42/56. Tipos 2–9 não foram verificados e não foram usados."),
 ("SE4 compartilhada: E4_FILIAL vazio", "SE4 por filial", "Mesmo critério de CT1, CTT e ZGE; as 3 filiais vendem com as mesmas condições."),
 ("Campo customizado E4_ZCANAL (FK para ZCN) com prazo máximo por canal em Premissas", "Sem canal na SE4", "O Protheus nativo não amarra condição a canal. Permite validar a D29 por checagem."),
 ("Cartão de crédito = 30 dias (recebível da adquirente, conta 110201003); taxa da adquirente fora da SE4", "Taxa no E4_ACRSFIN", "D29 e D31: a taxa é despesa variável de venda, não acréscimo ao cliente."),
 ("E4_ACRSFIN = 0 em todas as condições", "Juro de 1% a.m. no prazo", "Juro embutido no preço de lista; nível fiscal/financeiro enxuto de portfólio."),
 ("Exportação: 60 dias (câmbio a prazo) ou antecipada; moeda e câmbio ficam na SE1/SM2 (Etapa 3)", "Moeda na SE4", "A SE4 define só prazo e meio."),
 ("Prazo médio = média simples das parcelas (parcelas iguais); é o prazo contratado para comparar com o PMR real da SE1/SE5", "Ponderar por valor", "Valores só existem nas facts."),
 ("Códigos de canal 1–4 propostos (1 Distribuidores, 2 Bares e restaurantes, 3 Taproom e e-commerce, 4 Exportação); ZCN ainda não construída", "Siglas alfabéticas", "Mantém E4_ZCANAL de 1 caractere; a ZCN herda os códigos na aprovação.")]
for r, (a, b, c) in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1)
    for col, v in enumerate((a, b, c, f"Aprovada (Dennis, {APROV}; D{63 + r - 1})"), 2): wdc.cell(row=r, column=col, value=v)
    for col in range(1, 6): wdc.cell(row=r, column=col).font = PRETO
    wdc.cell(row=r, column=6).font = AZUL
wrap(wdc, 2, len(dec) + 1, 2, 4)

# Reaproveitamento
wr = wb.create_sheet("Reaproveitamento")
cab(wr, 1, ["Item", "Origem (chat 01 – Fluxo de Caixa 13 Semanas)", "Destino no projeto", "Situação"], [34, 70, 62, 14], {
 "Item": "Elemento avaliado.", "Origem (chat 01 – Fluxo de Caixa 13 Semanas)": "O que o chat original continha. Lido só o texto do chat; o arquivo Fluxo_Caixa_13_Semanas.xlsx não estava acessível.",
 "Destino no projeto": "Onde o elemento é usado na Etapa 2 e seguintes.", "Situação": "Aproveitado, Parcial, Refeito ou Descartado."})
re = [("Campos SE1 / SE2 / SE5", "E1_PREFIXO, E1_NUM, E1_PARCELA, E1_CLIENTE, E1_EMISSAO, E1_VENCREA, E1_SALDO; E2_FORNECE, E2_NATUREZ, E2_VENCREA, E2_MOEDA, E2_SALDO; E5_DATA, E5_VALOR, E5_MOTBX, E5_RECPAG", "Facts SE1/SE2/SE5 (Etapa 3); a SE4 fornece o prazo contratado", "Aproveitado"),
 ("Elo SA1/SA2 → SE4", "A1_COND, A2_COND, C5_CONDPAG, C7_COND apontam para a SE4", "SE4 já usa E4_CODIGO como chave dessas FKs; SA1 usa A1_COND", "Aproveitado"),
 ("Vencimento real (dia útil)", "Usar E1_VENCREA e E2_VENCREA, não VENCTO", "Regra da SE1/SE2 (Etapa 3): vencimento = emissão + prazo da SE4, ajustado a dia útil", "Aproveitado"),
 ("Natureza financeira (SED)", "Classifica o título (folha, impostos, fornecedores) e dá o tipo obrigatório/negociável do AP", "Dimensão SED na Etapa 2/3 (SA2 e SE2)", "Aproveitado"),
 ("Cuidados de extração", "D_E_L_E_T_, filiais, baixas sem caixa, tipos RA/PA/NCC/NDF/PR, valor em moeda original", "Regras da silver (Etapa 5); dimensões do portfólio não levam D_E_L_E_T_", "Parcial"),
 ("Prazo médio real por cliente (PMR)", "Calculado de SE1 e SE5 (emissão × baixa)", "Etapa 3/Python; comparado ao prazo médio contratado da SE4", "Aproveitado"),
 ("Estrutura de abas AR/AP/Extrato", "Abas de dados do fluxo de caixa de 13 semanas", "Refeita no padrão das dimensões (Premissas, Decisões, Checagens)", "Refeito"),
 ("Dados e enredo da Alfa Distribuidora", "Empresa e clientes fictícios do chat 01", "Lupulária tem enredo e clientes próprios", "Descartado")]
for r, row in enumerate(re, 2):
    for c, v in enumerate(row, 1): wr.cell(row=r, column=c, value=v).font = PRETO
wrap(wr, 2, len(re) + 1, 1, 4)
for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("SE4", offset=-3)
wb.save(OUT); print("ok", n, wb.sheetnames)
