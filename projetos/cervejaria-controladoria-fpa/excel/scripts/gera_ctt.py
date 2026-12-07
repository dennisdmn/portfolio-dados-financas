# Gerador da CTT (centros de custo e de lucro) — Etapa 2, padrão do gera_sm0.py
import sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

OUT = sys.argv[1]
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

D18, D21, D22 = datetime.date(2018, 3, 1), datetime.date(2021, 8, 1), datetime.date(2022, 4, 1)
INI = {"0101": D18, "0102": D21, "0201": D22}
# ---------------- dados (entrada) ----------------
# código, descrição, superior, gestor, lotação, tipo, custo/lucro, DRE, grupos CT1, rateio, base, lógica
PROD, APO, COM, ADM = "Produtivo", "Apoio à produção", "Comercial", "Administrativo"
CPV, DV, DA = "Custo dos produtos vendidos", "Despesas com vendas", "Despesas administrativas"
CC = [
 ("1", "PRODUÇÃO", "", "G001", "", PROD, "", CPV, "", "", "", "Área de transformação direta: centros que fabricam o produto e cujo custo vai ao produto (custeio por absorção, CPC 16)."),
 ("101", "BRASSAGEM E FERMENTAÇÃO", "1", "G001", "", PROD, "", CPV, "", "", "", "Mosturação, fervura, fermentação e maturação."),
 ("101101", "Brassagem e fermentação - Campinas", "101", "G004", "0101", PROD, "Custo", CPV, "41", "Para produtos", "Hectolitros produzidos", "Fábrica principal. Pessoal, energia variável e depreciação das tinas e fermentadores. Absorvido pelo produto por hL produzido."),
 ("101201", "Brassagem e fermentação - Ribeirão Preto", "101", "G005", "0102", PROD, "Custo", CPV, "41", "Para produtos", "Hectolitros produzidos", "Segunda fábrica. Mesma lógica de Campinas."),
 ("102", "ENVASE (GARRAFAS E LATAS)", "1", "G001", "", PROD, "", CPV, "", "", "", "Linhas de envase: enchedora, pasteurizador, rotuladora e paletização."),
 ("102101", "Envase - Campinas", "102", "G004", "0101", PROD, "Custo", CPV, "41", "Para produtos", "Horas-máquina", "Linha de garrafas e latas. Absorvido pelo produto por horas-máquina da linha."),
 ("102201", "Envase - Ribeirão Preto", "102", "G005", "0102", PROD, "Custo", CPV, "41", "Para produtos", "Horas-máquina", "Linha de latas. Absorvido por horas-máquina."),
 ("103", "EMBARRILAMENTO (CHOPE)", "1", "G001", "", PROD, "", CPV, "", "", "", "Envase de chope em barris retornáveis."),
 ("103101", "Embarrilamento - Campinas", "103", "G004", "0101", PROD, "Custo", CPV, "41", "Para produtos", "Hectolitros envasados", "Só Campinas tem linha de barril. Absorvido pelo chope por hL envasado."),
 ("2", "APOIO À PRODUÇÃO", "", "G001", "", APO, "", CPV, "", "", "", "Centros indiretos da fábrica: custo rateado aos centros produtivos antes de ir ao produto."),
 ("201", "MANUTENÇÃO INDUSTRIAL", "2", "G001", "", APO, "", CPV, "", "", "", "Manutenção mecânica, elétrica e de automação."),
 ("201101", "Manutenção industrial - Campinas", "201", "G006", "0101", APO, "Custo", CPV, "41", "Para produtivos", "Horas de manutenção", "Rateado aos produtivos pelas horas de manutenção apontadas por centro."),
 ("201201", "Manutenção industrial - Ribeirão Preto", "201", "G006", "0102", APO, "Custo", CPV, "41", "Para produtivos", "Horas de manutenção", "Mesmo coordenador de Campinas (gestão corporativa da manutenção)."),
 ("202", "QUALIDADE E LABORATÓRIO", "2", "G001", "", APO, "", CPV, "", "", "", "Controle de qualidade, análises de processo e produto."),
 ("202101", "Qualidade e laboratório - Campinas", "202", "G007", "0101", APO, "Custo", CPV, "41", "Para produtivos", "Número de análises", "Laboratório central. Rateado pelo número de análises por centro."),
 ("202201", "Qualidade e laboratório - Ribeirão Preto", "202", "G007", "0102", APO, "Custo", CPV, "41", "Para produtivos", "Número de análises", "Laboratório local, mesma gestão."),
 ("203", "PCP E ALMOXARIFADO", "2", "G001", "", APO, "", CPV, "", "", "", "Planejamento e controle da produção, recebimento e guarda de materiais."),
 ("203101", "PCP e almoxarifado - Campinas", "203", "G008", "0101", APO, "Custo", CPV, "41", "Para produtivos", "Número de requisições", "Rateado pelo número de requisições de material por centro."),
 ("203201", "PCP e almoxarifado - Ribeirão Preto", "203", "G005", "0102", APO, "Custo", CPV, "41", "Para produtivos", "Número de requisições", "Gestão do gerente da fábrica de Ribeirão Preto."),
 ("204", "UTILIDADES (VAPOR, FRIO, ÁGUA E ETE)", "2", "G001", "", APO, "", CPV, "", "", "", "Caldeira, refrigeração, ar comprimido, captação de água e tratamento de efluentes."),
 ("204101", "Utilidades - Campinas", "204", "G006", "0101", APO, "Custo", CPV, "41", "Para produtivos", "Consumo medido (kWh, m³)", "Rateado pelo consumo medido de energia, vapor e água por centro."),
 ("204201", "Utilidades - Ribeirão Preto", "204", "G006", "0102", APO, "Custo", CPV, "41", "Para produtivos", "Consumo medido (kWh, m³)", "Mesma lógica de Campinas."),
 ("205", "SERVIÇOS GERAIS DA FÁBRICA", "2", "G001", "", APO, "", CPV, "", "", "", "Portaria, segurança, limpeza e refeitório da planta."),
 ("205101", "Serviços gerais - Campinas", "205", "G004", "0101", APO, "Custo", CPV, "41", "Para produtivos", "Headcount", "Rateado pelo número de pessoas por centro."),
 ("205201", "Serviços gerais - Ribeirão Preto", "205", "G005", "0102", APO, "Custo", CPV, "41", "Para produtivos", "Headcount", "Mesma lógica de Campinas."),
 ("3", "COMERCIAL", "", "G002", "", COM, "", DV, "", "", "", "Vendas, marketing e distribuição. Contém os centros de lucro (receita e margem por unidade de venda)."),
 ("301", "VENDAS (CENTROS DE LUCRO)", "3", "G002", "", COM, "", DV, "", "", "", "Unidades de venda: recebem receita, deduções, CPV da venda e despesas variáveis de venda."),
 ("301101", "Vendas Campinas e região", "301", "G009", "0101", COM, "Lucro", DV, "3;41;51", "Não", "", "Centro de lucro da Matriz. Receita e CPV da venda recebem este centro (margem por unidade)."),
 ("301201", "Vendas interior (Ribeirão Preto)", "301", "G010", "0102", COM, "Lucro", DV, "3;41;51", "Não", "", "Centro de lucro da Filial: vendas diretas a clientes do interior."),
 ("301301", "Vendas Grande São Paulo", "301", "G011", "0201", COM, "Lucro", DV, "3;4105;51", "Não", "", "Centro de lucro da subsidiária (comercial, não fabrica). Custo da venda é CMV (4105, mercadorias compradas da Matriz e da Filial), eliminado na consolidação (ZIC). Não aceita contas de CPV de produção."),
 ("302", "MARKETING E TRADE", "3", "G002", "", COM, "", DV, "", "", "", "Marca, mídia, eventos, material de ponto de venda."),
 ("302101", "Marketing e trade - corporativo", "302", "G012", "0101", COM, "Custo", DV, "51", "Para centros de lucro", "Receita líquida", "Marketing central na Matriz. Rateado gerencialmente aos centros de lucro pela receita líquida."),
 ("303", "LOGÍSTICA DE DISTRIBUIÇÃO", "3", "G002", "", COM, "", DV, "", "", "", "Expedição, armazenagem de produto acabado e fretes de venda."),
 ("303101", "Logística de distribuição - Campinas", "303", "G013", "0101", COM, "Custo", DV, "51", "Para centros de lucro", "Hectolitros vendidos", "CD da Matriz. Rateado pelos hL vendidos por centro de lucro."),
 ("303201", "Logística de distribuição - Ribeirão Preto", "303", "G013", "0102", COM, "Custo", DV, "51", "Para centros de lucro", "Hectolitros vendidos", "Expedição da Filial."),
 ("303301", "Logística de distribuição - Grande São Paulo", "303", "G011", "0201", COM, "Custo", DV, "51", "Para centros de lucro", "Hectolitros vendidos", "CD da subsidiária (Vila Leopoldina)."),
 ("4", "ADMINISTRATIVO", "", "G003", "", ADM, "", DA, "", "", "", "Áreas corporativas. Despesa do período; rateio aos centros de lucro só na visão gerencial."),
 ("401", "DIRETORIA GERAL", "4", "G014", "", ADM, "", DA, "", "", "", "Presidência e conselho."),
 ("401101", "Diretoria geral", "401", "G014", "0101", ADM, "Custo", DA, "52;53", "Para centros de lucro", "Receita líquida", "Rateio gerencial pela receita líquida."),
 ("402", "CONTROLADORIA E FINANÇAS", "4", "G003", "", ADM, "", DA, "", "", "", "Contabilidade, fiscal, FP&A, tesouraria e crédito."),
 ("402101", "Controladoria e finanças - corporativo", "402", "G003", "0101", ADM, "Custo", DA, "52;53;6", "Para centros de lucro", "Receita líquida", "Único centro da empresa 01 que aceita grupo 6 (financeiro e IR), centralizado na tesouraria."),
 ("402301", "Administrativo-financeiro - subsidiária", "402", "G015", "0201", ADM, "Custo", DA, "52;53;6", "Para centros de lucro", "Receita líquida", "Backoffice da subsidiária (empresa 02). Recebe o financeiro e IR da empresa 02."),
 ("403", "RECURSOS HUMANOS", "4", "G003", "", ADM, "", DA, "", "", "", "Folha, recrutamento, treinamento e SESMT."),
 ("403101", "Recursos humanos - corporativo", "403", "G016", "0101", ADM, "Custo", DA, "52;53", "Para centros de lucro", "Headcount", "Atende as duas empresas; rateio gerencial pelo headcount."),
 ("404", "TECNOLOGIA DA INFORMAÇÃO", "4", "G003", "", ADM, "", DA, "", "", "", "Protheus, infraestrutura e suporte."),
 ("404101", "Tecnologia da informação - corporativo", "404", "G017", "0101", ADM, "Custo", DA, "52;53", "Para centros de lucro", "Número de usuários", "Rateio gerencial pelo número de usuários do ERP."),
 ("405", "SUPRIMENTOS", "4", "G003", "", ADM, "", DA, "", "", "", "Compras e cadastro de fornecedores."),
 ("405101", "Suprimentos - corporativo", "405", "G008", "0101", ADM, "Custo", DA, "52;53", "Para centros de lucro", "Valor comprado", "Compras centralizadas na Matriz; rateio gerencial pelo valor comprado."),
]

# ---------------- LEIAME ----------------
ws = wb.active; ws.title = "LEIAME"
txt = [("CTT — Centros de custo e de lucro | Cervejaria fictícia Lupulária | Etapa 2 — versão v1 (aprovada pelo Dennis em 07/12/2026)", TIT),
 ("Dados 100% fictícios. Campos no padrão TOTVS Protheus (SIGACTB, tabela CTT); campos CTT_Z* são customizados.", PRETO),
 ("", PRETO), ("Abas", NEG),
 ("Premissas — máscara do código (editável), datas e tabela de referência da SM0 v1 (estabelecimentos).", PRETO),
 ("CTT — cadastro: uma linha por centro (sintético ou analítico). Colunas de controle à direita alimentam a aba Checagens.", PRETO),
 ("Dicionario — campos, tipo, origem (padrão ou customizado) e uso.", PRETO),
 ("Dominios — valores permitidos (listas de validação).", PRETO),
 ("Checagens — testes OK/ERRO/ALERTA do cadastro.", PRETO),
 ("Decisoes — decisões propostas (coluna F para o seu comentário).", PRETO),
 ("", PRETO), ("Legenda de cores", NEG),
 ("Fonte azul = entrada (editável) | fundo amarelo = premissa-chave", AZUL),
 ("Fonte preta = fórmula | linhas com fundo azul-claro = centros sintéticos", PRETO), ("Fonte verde = vínculo com outra aba", VERDE), ("", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Estrutura do código (máscara 1-2-3, 6 dígitos): A = área | AA = departamento | E = estabelecimento (1 = 0101 Campinas, 2 = 0102 Ribeirão Preto, 3 = 0201 subsidiária) | SS = sequência.", PRETO),
 ("Exemplo: 101201 = área 1 (Produção) › 01 Brassagem e fermentação › estabelecimento 2 (Ribeirão Preto) › sequência 01.", PRETO),
 ("Fórmulas em INDEX/CORRESP (sem PROCX): calculam no Excel 365 e em versões anteriores.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.cell(row=13, column=1).fill = FAMA; ws.column_dimensions["A"].width = 150

# ---------------- Premissas ----------------
wp = wb.create_sheet("Premissas")
wp["A1"] = "Premissas da CTT"; wp["A1"].font = TIT
cab(wp, 3, ["Nível", "Tamanho do código", "Exemplo", "Uso"], [26, 18, 22, 80], {
 "Nível": "Nível da hierarquia (1 = área ... 3 = centro analítico).",
 "Tamanho do código": "Quantidade de dígitos do código nesse nível. Editável: muda a máscara e as checagens.",
 "Exemplo": "Código de exemplo nesse nível.", "Uso": "Papel do nível na árvore."})
niv = [(1, 1, "1", "Área: Produção, Apoio à produção, Comercial, Administrativo. Define o tipo herdado pelos filhos."),
       (2, 3, "101", "Departamento (área + 2 dígitos). Consolida o mesmo departamento nos estabelecimentos."),
       (3, 6, "101201", "Centro analítico (departamento + estabelecimento + sequência). Único nível que recebe lançamento.")]
for r, (a, b, c, d) in enumerate(niv, 4):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    y = wp.cell(row=r, column=3, value=c); y.font = PRETO; y.number_format = "@"
    wp.cell(row=r, column=4, value=d).font = PRETO
SIZES = "Premissas!$B$4:$B$6"; S1, S2, SMAX = "Premissas!$B$4", "Premissas!$B$5", "MAX(Premissas!$B$4:$B$6)"
wp["A8"] = "Outras premissas"; wp["A8"].font = NEG
cab(wp, 9, ["Premissa", "Valor", "Uso"], None, {
 "Premissa": "Nome do parâmetro.", "Valor": "Valor editável (fonte azul). Usado nas fórmulas das abas CTT e Checagens.",
 "Uso": "Onde e como o parâmetro é usado."})
outras = [("Início dos dados do modelo", datetime.date(2024, 1, 1), "Todo centro deve existir antes desta data (histórico 2024–2026, D05). Checagem 13."),
          ("Recuo da árvore (texto repetido por nível)", "    ", "Usado na coluna Visão (árvore)."),
          ("Bloqueio padrão (CTT_BLOQ)", "2", "2 = não bloqueado. Valor inicial dos centros novos.")]
for r, (a, b, c) in enumerate(outras, 10):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA
    x.number_format = "dd/mm/yyyy" if isinstance(b, datetime.date) else "@"
    wp.cell(row=r, column=3, value=c).font = PRETO
PINI, PREC = "Premissas!$B$10", "Premissas!$B$11"
wp["A15"] = "Estabelecimentos (referência: SM0 v1, aprovada em 07/12/2026)"; wp["A15"].font = NEG
cab(wp, 16, ["EMPFIL", "Estabelecimento", "Função (M0_ZFUNC)", "Início da operação", "Dígito no código"], None, {
 "EMPFIL": "Chave do estabelecimento (M0_CODIGO + M0_CODFIL), cópia da SM0 v1. Liga CTT_ZEMPFI à SM0 (D36).",
 "Estabelecimento": "Nome curto (M0_FILIAL), cópia da SM0 v1.",
 "Função (M0_ZFUNC)": "Função do estabelecimento na SM0. Centros de produção e apoio só onde há 'Produção'. Checagem 10.",
 "Início da operação": "M0_ZINIOPE da SM0. CTT_DTEXIS do centro analítico não pode ser anterior. Checagem 13.",
 "Dígito no código": "Dígito do estabelecimento na 4ª posição do código analítico (editável). Checagem 9."})
ref = [("0101", "Matriz Campinas", "Administrativo e produção", D18, "1"),
       ("0102", "Filial Ribeirão Preto", "Produção", D21, "2"),
       ("0201", "Subsidiária São Paulo", "Comercial", D22, "3")]
for r, row in enumerate(ref, 17):
    for c, v in enumerate(row, 1):
        x = wp.cell(row=r, column=c, value=v); x.font = AZUL if c == 5 else VERDE
        x.number_format = "dd/mm/yyyy" if isinstance(v, datetime.date) else "@"
    wp.cell(row=r, column=5).fill = FAMA
REF = lambda c: f"Premissas!${c}$17:${c}$19"
for c, w in zip("ABCDE", [44, 22, 26, 18, 16]): wp.column_dimensions[c].width = max(wp.column_dimensions[c].width or 0, w)
wp.column_dimensions["D"].width = 80

# ---------------- Dominios ----------------
wd = wb.create_sheet("Dominios")
doms = {"CTT_BLOQ": ["1", "2"],
        "CTT_ZTIPO": [PROD, APO, COM, ADM],
        "CTT_ZTPCR": ["Custo", "Lucro"],
        "CTT_ZDRE": [CPV, DV, DA],
        "CTT_ZRATEI": ["Não", "Para produtos", "Para produtivos", "Para centros de lucro"],
        "CTT_ZBASRT": ["Hectolitros produzidos", "Hectolitros envasados", "Horas-máquina", "Horas de manutenção", "Número de análises",
                       "Número de requisições", "Consumo medido (kWh, m³)", "Headcount", "Hectolitros vendidos", "Receita líquida",
                       "Número de usuários", "Valor comprado"]}
cab(wd, 1, list(doms), [10, 18, 10, 28, 22, 26], {k: f"Valores permitidos para {k} (lista de validação na aba CTT)." for k in doms})
DR = {}
for j, (k, vals) in enumerate(doms.items(), 1):
    for i, v in enumerate(vals, 2):
        x = wd.cell(row=i, column=j, value=v); x.font = AZUL; x.number_format = "@"
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(vals) + 1}"

# ---------------- CTT ----------------
wc = wb.create_sheet("CTT")
cols = ["CTT_FILIAL", "CTT_CUSTO", "CTT_DESC01", "CTT_CLASSE", "CTT_CCSUP", "CTT_RES", "CTT_BLOQ", "CTT_DTEXIS", "CTT_RESP",
        "CTT_ZNIVEL", "CTT_ZEMPFI", "CTT_ZTIPO", "CTT_ZTPCR", "CTT_ZDRE", "CTT_ZGRCTA", "CTT_ZRATEI", "CTT_ZBASRT",
        "Centro superior", "Visão (árvore)", "Estabelecimento", "Lógica",
        "Ctrl: qtd código", "Ctrl: superior", "Ctrl: prefixo superior", "Ctrl: sintético com filho", "Ctrl: tamanho na máscara",
        "Ctrl: reduzido", "Ctrl: fora do domínio", "Ctrl: lotação", "Ctrl: dígito do estab.", "Ctrl: produção em fábrica",
        "Ctrl: tipo da área", "Ctrl: centro de lucro", "Ctrl: data de existência", "Ctrl: atributos vazios", "Ctrl: base de rateio"]
larg = [8, 9, 40, 8, 9, 8, 7, 11, 8, 7, 9, 17, 8, 26, 10, 20, 24, 30, 46, 20, 80] + [11] * 15
dic = [
 ("CTT_FILIAL", "C", 2, "Padrão", "Filial dona do centro. Vazio = CTT compartilhada entre as filiais da empresa (decisão 2). O estabelecimento de lotação fica em CTT_ZEMPFI.", "Vazio"),
 ("CTT_CUSTO", "C", 9, "Padrão", "Código do centro de custo (chave primária). Máscara 1-2-3 em Premissas; nível 3 (6 dígitos) é analítico e recebe lançamento.", "Único"),
 ("CTT_DESC01", "C", 40, "Padrão", "Descrição do centro. Sintéticos em MAIÚSCULAS; analíticos terminam com o estabelecimento.", "Texto"),
 ("CTT_CLASSE", "C", 1, "Padrão", "Fórmula. 1 = sintético (agrupa); 2 = analítico (recebe lançamento). Definida pelo tamanho do código.", "1 ou 2"),
 ("CTT_CCSUP", "C", 9, "Padrão", "Centro superior na hierarquia (FK para CTT_CUSTO). Vazio só no nível 1.", "FK → CTT"),
 ("CTT_RES", "C", 10, "Padrão", "Código reduzido: atalho numérico único para digitar lançamentos. Só nos analíticos.", "Único"),
 ("CTT_BLOQ", "C", 1, "Padrão", "Centro bloqueado para lançamento: 1 = sim; 2 = não.", "Dominios"),
 ("CTT_DTEXIS", "D", 8, "Padrão", "Data a partir da qual o centro pode receber lançamento. Não pode ser anterior ao início da operação do estabelecimento.", "Data"),
 ("CTT_RESP", "C", 6, "Definido no modelo v0.1", "Gestor responsável pelo centro (FK para ZGE_CODIGO). Base do orçamento por gestor e das justificativas (ZAJ, ZJD). Conferir no ambiente se o campo é padrão ou customizado.", "FK → ZGE (a construir)"),
 ("CTT_ZNIVEL", "N", 1, "Customizado", "Fórmula. Nível do centro na hierarquia (1 a 3), pela máscara em Premissas.", "1 a 3"),
 ("CTT_ZEMPFI", "C", 4, "Customizado", "Estabelecimento de lotação (EMPFIL = M0_CODIGO + M0_CODFIL, D36). Só nos analíticos. Liga a CTT à SM0.", "0101, 0102, 0201"),
 ("CTT_ZTIPO", "C", 20, "Customizado", "Tipo do centro: Produtivo, Apoio à produção, Comercial ou Administrativo. Herdado da área (nível 1).", "Dominios"),
 ("CTT_ZTPCR", "C", 5, "Customizado", "Custo = acumula gastos; Lucro = unidade de venda que recebe receita e CPV (margem por unidade). Só nos analíticos.", "Dominios"),
 ("CTT_ZDRE", "C", 30, "Customizado", "Função na DRE societária (CPC 26): para onde vai o gasto do centro na DRE por função.", "Dominios"),
 ("CTT_ZGRCTA", "C", 20, "Customizado", "Prefixos de conta do CT1 aceitos pelo centro, separados por ';' (ex.: 41 = CPV; 3;41;51 = receita, CPV e despesas com vendas; 4105 = CMV da subsidiária). Usado para testar CT2/ZOR na Etapa 3.", "Prefixos do CT1"),
 ("CTT_ZRATEI", "C", 25, "Customizado", "Destino do rateio: Não; Para produtos (absorção); Para produtivos (apoio → produção); Para centros de lucro (visão gerencial).", "Dominios"),
 ("CTT_ZBASRT", "C", 30, "Customizado", "Base (driver) do rateio. Obrigatória quando CTT_ZRATEI ≠ Não; vazia quando Não.", "Dominios"),
]
DD = {d[0]: d[4] for d in dic}
EXTRA = {
 "Centro superior": "Fórmula (INDEX/CORRESP). Descrição do centro superior, para leitura.",
 "Visão (árvore)": "Fórmula. Código e descrição recuados pelo nível, para ler a CTT como árvore.",
 "Estabelecimento": "Fórmula (INDEX/CORRESP). Nome do estabelecimento de lotação (Premissas, cópia da SM0).",
 "Lógica": "O que o centro acumula e como o custo segue (produto, produtivos ou centros de lucro).",
 "Ctrl: qtd código": "Controle. Quantas vezes o código aparece. Esperado: 1. Checagem 1.",
 "Ctrl: superior": "Controle. 1 se o superior não existe (ou falta fora do nível 1). Checagem 2.",
 "Ctrl: prefixo superior": "Controle. 1 se o código não começa pelo superior ou o superior não está no nível imediatamente acima. Checagem 3.",
 "Ctrl: sintético com filho": "Controle. 1 se o sintético não tem filhos. Checagem 4.",
 "Ctrl: tamanho na máscara": "Controle. 1 se o tamanho do código não está na máscara. Checagem 5.",
 "Ctrl: reduzido": "Controle. 1 se o reduzido se repete ou falta no analítico. Checagem 6.",
 "Ctrl: fora do domínio": "Controle. Campos com valor fora da aba Dominios. Esperado: 0. Checagem 7.",
 "Ctrl: lotação": "Controle. 1 se o analítico não tem EMPFIL existente na SM0, ou o sintético tem lotação. Checagem 8.",
 "Ctrl: dígito do estab.": "Controle. 1 se o dígito na 4ª posição do código não é o do estabelecimento de lotação. Checagem 9.",
 "Ctrl: produção em fábrica": "Controle. 1 se centro Produtivo/Apoio está em estabelecimento sem 'Produção' na função. Checagem 10.",
 "Ctrl: tipo da área": "Controle. 1 se o tipo difere do tipo da área (nível 1). Checagem 11.",
 "Ctrl: centro de lucro": "Controle. 1 se centro de lucro não é Comercial, tem rateio ou não aceita receita (grupo 3). Checagem 12.",
 "Ctrl: data de existência": "Controle. 1 se CTT_DTEXIS vazia, posterior ao início dos dados ou anterior à operação do estabelecimento. Checagem 13.",
 "Ctrl: atributos vazios": "Controle. Campos obrigatórios vazios (analítico: 8; sintético: 3). Esperado: 0. Checagem 14.",
 "Ctrl: base de rateio": "Controle. 1 se há rateio sem base ou base sem rateio. Checagem 15.",
}
cab(wc, 1, cols, larg, {**DD, **EXTRA})
wc.freeze_panes = "D2"
n = len(CC); last = n + 1
R = lambda c: f"${c}$2:${c}${last}"
res = 0
for i, (cod, desc, sup, ger, emp, tipo, tpcr, dre, grc, rat, bas, log) in enumerate(CC, 2):
    anal = len(cod) == 6
    if anal: res += 1
    vals = {"A": "", "B": cod, "C": desc, "E": sup, "F": f"{res:05d}" if anal else "", "G": "2",
            "H": INI[emp] if anal else D18, "I": ger, "K": emp, "L": tipo, "M": tpcr, "N": dre, "O": grc, "P": rat, "Q": bas}
    for col, v in vals.items():
        c = wc[f"{col}{i}"]; c.value = v if v != "" else None; c.font = AZUL
        c.number_format = "dd/mm/yyyy" if col == "H" else "@"
    wc[f"D{i}"] = f'=IF(LEN(B{i})={SMAX},"2","1")'
    wc[f"J{i}"] = f"=IFERROR(MATCH(LEN(B{i}),{SIZES},0),0)"
    wc[f"R{i}"] = f'=IF(E{i}="","",IFERROR(INDEX({R("C")},MATCH(E{i},{R("B")},0)),"NÃO ENCONTRADO"))'
    wc[f"S{i}"] = f'=REPT({PREC},J{i}-1)&B{i}&" - "&C{i}'
    wc[f"T{i}"] = f'=IF(K{i}="","",IFERROR(INDEX({REF("B")},MATCH(K{i},{REF("A")},0)),"NÃO ENCONTRADO"))'
    wc[f"U{i}"] = log
    wc[f"V{i}"] = f'=COUNTIFS({R("B")},B{i})'
    wc[f"W{i}"] = f'=IF(E{i}="",IF(J{i}=1,0,1),IF(COUNTIFS({R("B")},E{i})=1,0,1))'
    wc[f"X{i}"] = (f'=IF(E{i}="",0,IF(J{i}<=1,1,IF(AND(LEFT(B{i},LEN(E{i}))=E{i},'
                   f'LEN(E{i})=INDEX({SIZES},J{i}-1)),0,1)))')
    wc[f"Y{i}"] = f'=IF(D{i}="1",IF(COUNTIFS({R("E")},B{i})=0,1,0),0)'
    wc[f"Z{i}"] = f"=IF(ISNUMBER(MATCH(LEN(B{i}),{SIZES},0)),0,1)"
    wc[f"AA{i}"] = f'=IF(F{i}="",IF(D{i}="2",1,0),IF(COUNTIFS({R("F")},F{i})>1,1,0))'
    wc[f"AB{i}"] = "=" + "+".join(
        (f'IF(COUNTIFS({DR[k]},{c}{i})=0,1,0)' if k == "CTT_BLOQ" else f'IF({c}{i}="",0,IF(COUNTIFS({DR[k]},{c}{i})=0,1,0))')
        for k, c in [("CTT_BLOQ", "G"), ("CTT_ZTIPO", "L"), ("CTT_ZTPCR", "M"), ("CTT_ZDRE", "N"), ("CTT_ZRATEI", "P"), ("CTT_ZBASRT", "Q")])
    wc[f"AC{i}"] = f'=IF(D{i}="2",IF(COUNTIFS({REF("A")},K{i})=1,0,1),IF(K{i}="",0,1))'
    wc[f"AD{i}"] = (f'=IF(D{i}="2",IFERROR(IF(MID(B{i},{S2}+1,1)=INDEX({REF("E")},MATCH(K{i},{REF("A")},0)),0,1),1),0)')
    wc[f"AE{i}"] = (f'=IF(AND(D{i}="2",OR(L{i}="{PROD}",L{i}="{APO}")),'
                    f'IFERROR(IF(ISNUMBER(SEARCH("Produção",INDEX({REF("C")},MATCH(K{i},{REF("A")},0)))),0,1),1),0)')
    wc[f"AF{i}"] = f'=IFERROR(IF(L{i}=INDEX({R("L")},MATCH(LEFT(B{i},{S1}),{R("B")},0)),0,1),1)'
    wc[f"AG{i}"] = f'=IF(M{i}="Lucro",IF(AND(L{i}="{COM}",P{i}="Não",LEFT(O{i},1)="3"),0,1),0)'
    wc[f"AH{i}"] = (f'=IF(H{i}="",1,IF(H{i}>={PINI},1,IF(D{i}="2",'
                    f'IFERROR(IF(H{i}<INDEX({REF("D")},MATCH(K{i},{REF("A")},0)),1,0),1),0)))')
    wc[f"AI{i}"] = (f'=IF(D{i}="2",(F{i}="")+(I{i}="")+(K{i}="")+(L{i}="")+(M{i}="")+(N{i}="")+(O{i}="")+(P{i}=""),'
                    f'(I{i}="")+(L{i}="")+(N{i}=""))')
    wc[f"AJ{i}"] = f'=IF(D{i}="2",IF((P{i}="Não")=(Q{i}=""),0,1),0)'
    for c in range(4, 37):
        cell = wc.cell(row=i, column=c)
        if c in (4, 10) or c >= 18: cell.font = PRETO
        if c >= 22: cell.fill = FINA
    wc[f"U{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    for c in range(1, 22):
        cell = wc.cell(row=i, column=c); cell.border = BORDA
        if not anal and c < 22: cell.fill = FSIN
        if not anal and c in (2, 3): cell.font = Font(name=F, size=10, color="0000FF", bold=True)
for k, col in [("CTT_BLOQ", "G"), ("CTT_ZTIPO", "L"), ("CTT_ZTPCR", "M"), ("CTT_ZDRE", "N"), ("CTT_ZRATEI", "P"), ("CTT_ZBASRT", "Q")]:
    dv = DataValidation(type="list", formula1="=" + DR[k], allow_blank=True); wc.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
dv = DataValidation(type="list", formula1=f"={REF('A')}", allow_blank=True); wc.add_data_validation(dv); dv.add(f"K2:K{last}")
wc.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---------------- Dicionario ----------------
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Origem", "Descrição", "Valores / regra"], [14, 6, 6, 22, 100, 26], {
 "Campo": "Nome técnico do campo na CTT.", "Tipo": "C = caractere; N = numérico; D = data.",
 "Tam.": "Tamanho usual no dicionário (pode variar por release; conferir no SX3 do ambiente).",
 "Origem": "Padrão do Protheus, customizado (CTT_Z*) ou definido no modelo v0.1.", "Descrição": "Significado do campo.",
 "Valores / regra": "Valores permitidos ou regra de preenchimento."})
for r, row in enumerate(dic, 2):
    for c, val in enumerate(row, 1):
        x = wdi.cell(row=r, column=c, value=val); x.font = PRETO; x.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Checagens ----------------
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 62, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com a aba CTT: quantidade de casos que falham.",
 "Esperado": "Valor esperado do resultado (entrada).",
 "Status": "OK = resultado igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.",
 "Como ler": "Interpretação do resultado e o que corrigir."})
chk = [("Código do centro único (PK)", f'=COUNTIFS(CTT!{R("V")},">1")', "Centros com código repetido."),
 ("Centro superior existe (nível 1 sem superior)", f'=SUM(CTT!{R("W")})', "CTT_CCSUP aponta para centro inexistente ou falta fora do nível 1."),
 ("Código começa pelo superior, um nível acima", f'=SUM(CTT!{R("X")})', "Centro pendurado no ramo errado da árvore."),
 ("Todo sintético tem filho", f'=SUM(CTT!{R("Y")})', "Sintético sem analíticos: excluir ou criar o filho."),
 ("Tamanho do código dentro da máscara", f'=SUM(CTT!{R("Z")})', "Código com quantidade de dígitos fora de Premissas."),
 ("Reduzido único e presente nos analíticos", f'=SUM(CTT!{R("AA")})', "CTT_RES repetido ou faltando."),
 ("Valores dentro dos domínios", f'=SUM(CTT!{R("AB")})', "Valores fora das listas da aba Dominios."),
 ("Analítico lotado em estabelecimento da SM0; sintético sem lotação", f'=SUM(CTT!{R("AC")})', "CTT_ZEMPFI vazio, inexistente na SM0 ou preenchido em sintético."),
 ("Dígito do estabelecimento no código confere com a lotação", f'=SUM(CTT!{R("AD")})', "4ª posição do código diferente do dígito do estabelecimento (Premissas)."),
 ("Centros de produção e apoio só em estabelecimento com produção", f'=SUM(CTT!{R("AE")})', "Ex.: centro produtivo na subsidiária 0201 (comercial)."),
 ("Tipo do centro igual ao tipo da área (nível 1)", f'=SUM(CTT!{R("AF")})', "Departamento ou centro com tipo diferente da área."),
 ("Centro de lucro: comercial, sem rateio e aceita receita (grupo 3)", f'=SUM(CTT!{R("AG")})', "Centro de lucro mal configurado."),
 ("Data de existência entre o início da operação e o início dos dados", f'=SUM(CTT!{R("AH")})', "Centro criado depois de 01/2024 ou antes do estabelecimento existir."),
 ("Atributos obrigatórios preenchidos", f'=SUM(CTT!{R("AI")})', "Campos obrigatórios vazios."),
 ("Rateio e base de rateio coerentes", f'=SUM(CTT!{R("AJ")})', "Rateio sem base ou base sem rateio.")]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=3, value=f).font = VERDE; wk.cell(row=r, column=4, value=0).font = AZUL
    wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")').font = PRETO
    wk.cell(row=r, column=6, value=como).font = PRETO
extra = [("CTT_RESP existe na ZGE (gestores)", "ALERTA", "ZGE ainda não construída; códigos G001–G017 reservados. Teste entra quando a ZGE existir."),
         ("Prefixos de CTT_ZGRCTA existem no CT1 v1.1", "OK (Python)", "Testado no script em 07/12/2026: 3, 41, 4105, 51, 52, 53 e 6 são contas sintéticas do CT1 v1.1."),
         ("Lançamentos (CT2, ZOR) usam conta aceita pelo centro (CTT_ZGRCTA)", "ALERTA", "Entra quando houver fatos (Etapa 3)."),
         ("Toda empresa tem ao menos um centro de lucro e um centro que aceita o grupo 6", "OK (Python)", "0101: 301101; 0102: 301201; 0201: 301301. Grupo 6: 402101 (empresa 01) e 402301 (empresa 02).")]
r0 = len(chk) + 2
for k, (t, s, como) in enumerate(extra):
    r = r0 + k
    wk.cell(row=r, column=1, value=r - 1).font = PRETO; wk.cell(row=r, column=2, value=t).font = PRETO
    wk.cell(row=r, column=5, value=s).font = PRETO; wk.cell(row=r, column=6, value=como).font = PRETO
r = r0 + len(extra) + 1
wk.cell(row=r, column=2, value="Resumo").font = NEG
wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")').font = PRETO; wk.cell(row=r, column=4, value="erros").font = PRETO
lin = [("Centros (total)", f'=COUNTA(CTT!{R("B")})'), ("Sintéticos", f'=COUNTIFS(CTT!{R("D")},"1")'),
       ("Analíticos", f'=COUNTIFS(CTT!{R("D")},"2")'), ("Centros de lucro", f'=COUNTIFS(CTT!{R("M")},"Lucro")')]
for k, (t, f) in enumerate(lin, 1):
    wk.cell(row=r + k, column=2, value=t).font = PRETO; wk.cell(row=r + k, column=3, value=f).font = VERDE
wk.cell(row=r + 6, column=2, value="Analíticos por estabelecimento").font = NEG
for k, (e, nome, *_r) in enumerate(ref, 7):
    wk.cell(row=r + k, column=2, value=f"{e} {nome}").font = PRETO
    wk.cell(row=r + k, column=3, value=f'=COUNTIFS(CTT!{R("K")},"{e}")').font = VERDE

# ---------------- Decisoes ----------------
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 52, 40, 72, 14, 46], {
 "#": "Número da decisão.", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis) sobre a decisão; entrada livre."})
dec = [
 ("Máscara 1-2-3 (6 dígitos): área › departamento › centro analítico (estabelecimento + sequência)", "Máscara longa como o CT1 (9 dígitos); ou código sem significado", "Árvore curta (48 centros) não precisa de 5 níveis. O código mostra área, departamento e estabelecimento à primeira vista. Tamanhos editáveis em Premissas.", "Aprovada (Dennis)"),
 ("CTT compartilhada (CTT_FILIAL vazio) e lotação no campo CTT_ZEMPFI (EMPFIL da SM0, D36)", "CTT exclusiva por filial (árvore duplicada em 0101 e 0102)", "Mesmo critério do CT1 (CT1_FILIAL vazio). Uma árvore só para o grupo; a filial do lançamento continua em CT2_FILIAL. Na empresa 02 os sintéticos usados são replicados na CTT020 (tabela própria por empresa).", "Aprovada (Dennis)"),
 ("Código único no grupo: o 4º dígito identifica o estabelecimento (1 = 0101, 2 = 0102, 3 = 0201)", "Mesmo código em cada empresa (ex.: 301101 em 01 e em 02)", "Na silver e no Power BI o centro dispensa a empresa na chave; evita misturar centros das duas empresas.", "Aprovada (Dennis)"),
 ("4 áreas: Produção, Apoio à produção, Comercial, Administrativo. Produção e apoio só nas fábricas (0101 e 0102); a subsidiária 0201 tem só comercial e administrativo-financeiro", "Centro de custo por filial sem área funcional", "Separa custo de produção (CPV por absorção) de despesas com vendas e administrativas (DRE por função, CPC 26). Restrição testada na Checagem 10.", "Aprovada (Dennis)"),
 ("Centros de lucro = unidades de venda (301101 Campinas, 301201 interior, 301301 Grande SP), marcados em CTT_ZTPCR", "Centros de lucro por canal ou por produto", "Canal e produto já ficam em CTH (classe de valor) e CTD (item), D25/D31. O centro de lucro dá a margem por unidade de venda/estabelecimento.", "Aprovada (Dennis)"),
 ("Rateio documentado no cadastro: apoio → produtivos (base própria); produtivos → produtos; comercial e administrativo → centros de lucro só na visão gerencial", "Rateios fora do cadastro (só no orçamento)", "Base para o custo por absorção (ZCU) e para a DRE por unidade. Bases editáveis na aba Dominios; percentuais virão de premissas (ZPR).", "Aprovada (Dennis)"),
 ("Grupo 6 (financeiro e IR) só em 402101 (empresa 01) e 402301 (empresa 02); CMV (4105) no centro de lucro da subsidiária, que não aceita CPV de produção", "Grupo 6 sem centro de custo", "CT1 v1 marca resultado com CT1_ACCUST = 1; cada empresa precisa de um centro que receba juros e IR.", "Aprovada (Dennis)"),
 ("Gestores G001–G017 reservados para a ZGE (3 diretores, gerentes de fábrica e coordenadores)", "Gestor como texto livre", "CTT_RESP é FK para ZGE (modelo v0.1). A ZGE trará nomes fictícios e alçadas.", "Aprovada (Dennis)"),
]
for r, row in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1).font = PRETO
    for c, val in enumerate(row, 2):
        cell = wdc.cell(row=r, column=c, value=val); cell.font = PRETO; cell.alignment = Alignment(wrap_text=True, vertical="top")
    wdc.cell(row=r, column=6).font = AZUL

for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("CTT", offset=-3)
wb.save(OUT); print("ok", n, "centros,", res, "analíticos")
