# Gerador da SA1 (clientes) — Etapa 2, padrão do gera_sa3.py
# uso: python3 gera_sa1.py SE4_condicoes_pagamento_v1.xlsx SA3_vendedores_v1.xlsx saida.xlsx revisao
import sys, random, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
SE4_IN, SA3_IN, OUT, REV = sys.argv[1:5]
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
def cnpj(base12):
    w1 = [5,4,3,2,9,8,7,6,5,4,3,2]; w2 = [6] + w1
    d1 = (lambda r: 0 if r < 2 else 11 - r)(sum(int(a) * b for a, b in zip(base12, w1)) % 11); b = base12 + str(d1)
    d2 = (lambda r: 0 if r < 2 else 11 - r)(sum(int(a) * c for a, c in zip(b, w2)) % 11); return b + str(d2)
def ie_sp(b8, seq3):
    w = [1,3,4,5,6,7,8,10]; d1 = sum(int(a) * b for a, b in zip(b8, w)) % 11 % 10; s = b8 + str(d1) + seq3
    d2 = sum(int(a) * b for a, b in zip(s, [3,2,10,9,8,7,6,5,4,3,2])) % 11 % 10; return s + str(d2)
random.seed(42)

# ---- referências lidas das dimensões aprovadas ----
SE = []
for r in load_workbook(SE4_IN)["SE4"].iter_rows(min_row=2, values_only=True):
    if r[1]:
        pz = [int(x) for x in str(r[3]).split(",")]; SE.append((r[1], r[4], r[7], "À vista" if max(pz) == 0 else "A prazo", max(pz)))
VE = [(r[1], r[2], r[5]) for r in load_workbook(SA3_IN)["SA3"].iter_rows(min_row=2, values_only=True) if r[1]]
assert len(SE) == 12 and len(VE) == 11
CAN = [("1", "Distribuidores", "S"), ("2", "Bares e restaurantes", "S"), ("3", "Taproom e e-commerce", "N"), ("4", "Exportação", "S")]
SEG = [("01", "Atacadista regional", "1"), ("02", "Distribuidor exclusivo", "1"), ("03", "Bar", "2"), ("04", "Restaurante", "2"),
       ("05", "Casa de eventos", "2"), ("06", "Taproom", "3"), ("07", "E-commerce", "3"), ("08", "Importador", "4")]
REG = [("1", "Grande SP"), ("2", "Interior e litoral de SP"), ("3", "Sudeste (exceto SP)"), ("4", "Sul"), ("5", "Centro-Oeste, Nordeste e Norte"), ("6", "Exterior")]
# UF, código IBGE, nome, região, grupo de carteira
MUN = [("SP","3550308","São Paulo","1","cap"),("SP","3518800","Guarulhos","1","cap"),("SP","3534401","Osasco","1","cap"),("SP","3547809","Santo André","1","cap"),
 ("SP","3548708","São Bernardo do Campo","1","cap"),("SP","3505708","Barueri","1","cap"),("SP","3530607","Mogi das Cruzes","1","cap"),
 ("SP","3509502","Campinas","2","cmp"),("SP","3556206","Valinhos","2","cmp"),("SP","3556701","Vinhedo","2","cmp"),("SP","3536505","Paulínia","2","cmp"),
 ("SP","3552403","Sumaré","2","cmp"),("SP","3501608","Americana","2","cmp"),("SP","3520509","Indaiatuba","2","cmp"),("SP","3519071","Hortolândia","2","cmp"),
 ("SP","3526902","Limeira","2","cmp"),("SP","3525904","Jundiaí","2","cmp"),("SP","3538709","Piracicaba","2","cmp"),("SP","3552205","Sorocaba","2","cmp"),
 ("SP","3549904","São José dos Campos","2","cmp"),("SP","3554102","Taubaté","2","cmp"),
 ("SP","3543402","Ribeirão Preto","2","rib"),("SP","3516200","Franca","2","rib"),("SP","3503307","Araraquara","2","rib"),("SP","3549805","São José do Rio Preto","2","rib"),
 ("SP","3506003","Bauru","2","rib"),("SP","3548500","Santos","2","lit"),("SP","3518701","Guarujá","2","lit"),("SP","3555406","Ubatuba","2","lit"),
 ("RJ","3304557","Rio de Janeiro","3","out"),("MG","3106200","Belo Horizonte","3","out"),("MG","3170206","Uberlândia","3","out"),("ES","3205309","Vitória","3","out"),
 ("PR","4106902","Curitiba","4","out"),("PR","4113700","Londrina","4","out"),("RS","4314902","Porto Alegre","4","out"),("SC","4205407","Florianópolis","4","out"),
 ("DF","5300108","Brasília","5","out"),("GO","5208707","Goiânia","5","out"),("BA","2927408","Salvador","5","out"),("PE","2611606","Recife","5","out"),("CE","2304400","Fortaleza","5","out"),
 ("EX","99999","Exterior","6","ext")]
MD = {m[2]: m for m in MUN}
PAIS = [("105", "Brasil"), ("249", "Estados Unidos"), ("607", "Portugal"), ("087", "Argentina"), ("845", "Uruguai"), ("586", "Paraguai"), ("023", "Alemanha")]
VEND = {"cap": ["000020", "000021"], "cmp": ["000022", "000023"], "rib": ["000024", "000025"], "lit": ["000021"]}
SEGC = {s[0]: s[2] for s in SEG}
# ---- geração dos clientes (semente 42) ----
NOMES = ["Esquina Dourada","Praça Verde","Lúpulo e Malte","Ponto Alto","Vila Nova","Santa Rita","Porto Seco","Três Irmãos","Alto da Serra","Fim de Tarde","Rota 66",
 "Boa Vista","Pedra Branca","Cantinho Azul","Largo do Sol","Mata Atlântica","Rio Claro","Flor de Lis","Jardim Imperial","Bela Vista","Campo Belo","Marco Zero",
 "Ouro Velho","Sete Colinas","Estação Central","Brisa do Mar","Casa Grande","Quinta do Vale","Terra Roxa","Alvorada","Horizonte","Mirante","Ipê Amarelo","Cedro Rosa",
 "Barão","Tamoio","Aroeira","Guaporé","Nova Era","Arco Íris","Vale do Sol","Pico Alto","Cruz de Prata","Forte Real","Sabiá","Serra Azul","Pinheiral","Caminho Novo",
 "Rua Direita","Pátio Velho","Lagoa Dourada","Praia Grande","Monte Claro","Folha Verde","Cabana Real","Trilha Norte","Ancoradouro","Lanterna","Boreal","Entre Rios",
 "Santo Antônio","Moinho Velho","Fazenda Nova","Colina Verde","Reduto","Atalaia","Palmeira Real","Vento Sul","Praça Onze","Beira Rio"]
random.shuffle(NOMES)
cli = []  # (cod, loja, nome, nred, pessoa, tipo, cgc, insc, mun, pais, cond, vend, lc, risco, canal, seg, dtcad, cep)
def cond_for(canal, risco):
    if canal == "2": return {"A": "005", "B": random.choice(["004", "006"]), "C": "003", "D": "003", "E": "010"}[risco]
    if canal == "1": return {"A": "009", "B": "008", "C": "007", "D": "007", "E": "007"}[risco]
def dt(a, b): return a + datetime.timedelta(days=random.randint(0, (b - a).days))
def add(cod, loja, nome, canal, seg, mun, pais="105", risco=None, cond=None, vend=None, lc=None, pessoa="J", cgc=None, dtcad=None):
    m = MD[mun]; uf = m[0]
    if risco is None: risco = random.choices("ABCDE", [30, 40, 20, 7, 3])[0]
    if dtcad is None: dtcad = dt(D(2018, 3, 1), D(2026, 6, 30)) if risco != "E" else dt(D(2026, 9, 1), D(2026, 11, 30))
    if cgc is None and pessoa == "J" and canal != "4": cgc = cnpj(str(random.randint(10**7, 10**8 - 1)) + "0001")
    insc = (ie_sp(str(random.randint(10**7, 10**8 - 1)), "%02d" % random.randint(0, 99)) if (uf == "SP" and pessoa == "J") else ("ISENTO" if pessoa == "J" else None))
    cep = {"SP": "%02d" % random.randint(1, 19), "EX": "00"}.get(uf, "%02d" % random.randint(20, 99)) + "%06d" % random.randint(0, 999999)
    nred = nome.upper().replace(" LTDA", "").replace(" ME", "")[:20]
    cli.append([cod, loja, nome, nred, pessoa, {"3": "F", "4": "X"}.get(canal, "R"), cgc, insc, m, pais, cond, vend, lc, risco, canal, seg, dtcad, cep])
add("000001", "01", "Consumidor final - Taproom Campinas", "3", "06", "Campinas", risco="A", cond="001", vend="000001", lc=0, pessoa="F", dtcad=D(2018, 3, 1))
add("000002", "01", "Consumidor final - E-commerce", "3", "07", "São Paulo", risco="A", cond="002", vend="000002", lc=0, pessoa="F", dtcad=D(2022, 4, 1))
# distribuidores
DN = [("Bandeirantes","São Paulo","01"),("Planalto Paulista","Sorocaba","01"),("Vale do Tietê","Bauru","02"),("Litoral Sul","Santos","01"),("Guanabara","Rio de Janeiro","01"),
 ("Minas Central","Belo Horizonte","02"),("Capixaba","Vitória","01"),("Paraná Sul","Curitiba","02"),("Pampa","Porto Alegre","01"),("Candanga","Brasília","01"),
 ("Recôncavo","Salvador","02"),("Mar do Nordeste","Recife","01")]
ni = 100; tag = 0
for nm, mun, seg in DN:
    risco = random.choices("ABC", [40, 40, 20])[0]; v = "000010" if MD[mun][0] == "SP" else "000011"
    add(f"{ni:06d}", "01", f"Distribuidora {nm} de Bebidas Ltda", "1", seg, mun, risco=risco, cond=cond_for("1", risco), vend=v,
        lc=random.choice([150000, 250000, 400000, 600000]), dtcad=dt(D(2018, 3, 1), D(2023, 12, 31)))
    if nm in ("Bandeirantes", "Guanabara", "Pampa"):  # loja 02 = filial do mesmo grupo (mesma raiz de CNPJ)
        base = cli[-1][6][:8]; mun2 = {"Bandeirantes": "Campinas", "Guanabara": "Vitória", "Pampa": "Florianópolis"}[nm]
        add(f"{ni:06d}", "02", f"Distribuidora {nm} de Bebidas Ltda - Filial", "1", seg, mun2, risco=risco, cond=cli[-1][10], vend="000010" if MD[mun2][0] == "SP" else "000011",
            lc=150000, cgc=cnpj(base + "0002"), dtcad=dt(cli[-1][16], D(2024, 12, 31)))
    ni += 1
# bares, restaurantes e eventos
ci = 200; used = 0
for seg, pref, qtd in [("03", ["Bar", "Boteco", "Choperia", "Pub", "Taberna"], 40), ("04", ["Restaurante", "Cantina", "Pizzaria", "Hamburgueria", "Churrascaria"], 20), ("05", ["Espaço", "Buffet", "Casa de Eventos"], 10)]:
    for k in range(qtd):
        mun = random.choices([m for m in MUN if m[4] in ("cap", "cmp", "rib", "lit")],
                             [3 if m[2] == "São Paulo" else 1 for m in MUN if m[4] in ("cap", "cmp", "rib", "lit")])[0]
        nome = f"{random.choice(pref)} {NOMES[used % len(NOMES)]}" + (" ME" if random.random() < .4 else " Ltda"); used += 1
        risco = random.choices("ABCDE", [30, 40, 20, 7, 3])[0]
        add(f"{ci:06d}", "01", nome, "2", seg, mun[2], risco=risco, cond=cond_for("2", risco), vend=random.choice(VEND[mun[4]]),
            lc=0 if risco == "E" else (random.choice([5000, 8000, 10000, 15000]) if seg == "03" else random.choice([10000, 20000, 30000, 40000])))
        ci += 1
IMP = [("Craft Imports LLC", "249"), ("Cervejas do Atlântico Lda", "607"), ("Sur Bebidas SRL", "087"), ("Rio de la Plata Importadora SA", "845"),
       ("Guaraní Distribuciones SA", "586"), ("Hopfen Handel GmbH", "023")]
for k, (nm, p) in enumerate(IMP):
    risco = ["A", "B", "B", "A", "C", "B"][k]; ant = k in (4, 5)
    add(f"{300 + k:06d}", "01", nm, "4", "08", "Exterior", pais=p, risco=risco, cond="012" if ant else "011", vend="000030", lc=0 if ant else 200000, dtcad=dt(D(2019, 3, 1), D(2025, 12, 31)))
for c in cli:
    nm = c[2].split()[0].lower(); c.append(f"{c[0]}.{c[1]}@cliente.example")
n = len(cli); last = n + 1
rua = ["Rua das Palmeiras", "Avenida Brasil", "Rua XV de Novembro", "Rua da Paz", "Avenida Central", "Rua São José", "Rua Sete de Setembro", "Rua das Flores"]
for c in cli: c.append(f"{random.choice(rua)}, {random.randint(10, 999)}")

# ---- LEIAME ----
ws = wb.active; ws.title = "LEIAME"
txt = [(f"SA1 — Clientes | Cervejaria fictícia Lupulária | Etapa 2 — versão {REV} (aprovada pelo Dennis em 09/12/2026)", TIT),
 ("Dados 100% fictícios (nomes, endereços, CNPJ/CPF com dígito válido, e-mails em domínio reservado). SA1 é tabela padrão do Protheus (A1_*); A1_Z* são campos customizados.", PRETO), ("", PRETO),
 ("Abas", NEG), ("SA1 — cadastro: um cliente (código + loja) por linha. Cálculo e controle à direita.", PRETO),
 ("Premissas — canais (exigência de limite), segmentos (proposta de ZSG), regiões (proposta de ZRG), data-base e domínio de e-mail.", PRETO),
 ("SE4_ref, SA3_ref, CC2_ref, SYA_ref — cópias só para checagem de FK. A relação oficial fica na silver (Etapa 5) e no Power BI (Etapa 6).", PRETO),
 ("Dicionario, Dominios, Checagens, Decisoes — como nas demais dimensões (coluna F de Decisoes é para seu comentário).", PRETO), ("", PRETO),
 ("Fonte azul = entrada | amarelo = premissa-chave | preta = fórmula | verde = cópia de outra tabela | cinza = controle", PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.", PRETO),
 ("Códigos de município (IBGE, 7 dígitos) NÃO foram conferidos contra a tabela oficial (sem acesso ao site no ambiente de construção). Conferir antes de usar fora do portfólio.", PRETO),
 ("Uso a jusante: SF2 (F2_CLIENTE + F2_LOJA), SE1 (E1_CLIENTE + E1_LOJA), SE3 e ZHC apontam para A1_COD + A1_LOJA.", PRETO)]
for i, (t, f) in enumerate(txt, 1): ws.cell(row=i, column=1, value=t).font = f
ws.column_dimensions["A"].width = 150

# ---- Premissas ----
wp = wb.create_sheet("Premissas"); wp["A1"] = "Premissas da SA1"; wp["A1"].font = TIT
cab(wp, 3, ["Canal (ZCN_CODIGO)", "Canal", "Exige limite a prazo", "Clientes"], [20, 34, 20, 14], {
 "Canal (ZCN_CODIGO)": "Código proposto do canal (mesmos da SE4 e da SA3).", "Canal": "Nome do canal.",
 "Exige limite a prazo": "S = cliente do canal com condição a prazo precisa de A1_LC > 0 (editável). Taproom e e-commerce: N (cartão: o risco é da adquirente). Checagem 9.",
 "Clientes": "Fórmula. Quantidade de linhas da SA1 no canal. Checagem 13."})
for r, (c, nm, ex) in enumerate(CAN, 4):
    wp.cell(row=r, column=1, value=c).number_format = "@"; wp.cell(row=r, column=2, value=nm)
    x = wp.cell(row=r, column=3, value=ex); x.font = AZUL; x.fill = FAMA
    wp.cell(row=r, column=4, value=f"=COUNTIFS(SA1!$W$2:$W${last},A{r})")
    for c2 in (1, 2, 4): wp.cell(row=r, column=c2).font = PRETO
wp["A10"] = "Segmentos (proposta de ZSG, D23)"; wp["A10"].font = NEG
cab(wp, 11, ["ZSG_CODIGO", "Segmento", "Canal (ZSG_CANAL)", "Clientes"], [20, 34, 20, 14], {
 "ZSG_CODIGO": "Código proposto do segmento (8 segmentos, D23). A tabela ZSG será construída depois e herda estes códigos.", "Segmento": "Nome do segmento (docs/modelo_dados.md, seção 5.1).",
 "Canal (ZSG_CANAL)": "Canal ao qual o segmento está subordinado (FK para ZCN). Checagem 6.", "Clientes": "Fórmula. Linhas da SA1 no segmento. Checagem 14."})
for r, (c, nm, ca) in enumerate(SEG, 12):
    wp.cell(row=r, column=1, value=c).number_format = "@"; wp.cell(row=r, column=2, value=nm); wp.cell(row=r, column=3, value=ca).number_format = "@"
    wp.cell(row=r, column=4, value=f"=COUNTIFS(SA1!$X$2:$X${last},A{r})")
    for c2 in (1, 2, 3, 4): wp.cell(row=r, column=c2).font = PRETO
wp["A22"] = "Regiões (proposta de ZRG, D23)"; wp["A22"].font = NEG
cab(wp, 23, ["ZRG_CODIGO", "Região", "Clientes"], [20, 34, 20], {
 "ZRG_CODIGO": "Código proposto da região comercial (6 regiões, D23).", "Região": "Nome da região.", "Clientes": "Fórmula. Linhas da SA1 na região (A1_ZREG, derivada do município)."})
for r, (c, nm) in enumerate(REG, 24):
    wp.cell(row=r, column=1, value=c).number_format = "@"; wp.cell(row=r, column=2, value=nm)
    wp.cell(row=r, column=3, value=f"=COUNTIFS(SA1!$Y$2:$Y${last},A{r})")
    for c2 in (1, 2, 3): wp.cell(row=r, column=c2).font = PRETO
wp["A32"] = "Outras premissas"; wp["A32"].font = NEG
cab(wp, 33, ["Premissa", "Valor", "Uso"], [44, 20, 90], {"Premissa": "Nome do parâmetro.", "Valor": "Valor editável.", "Uso": "Onde é usado."})
outras = [("Data-base do cadastro", D(2026, 12, 31), "Nenhum cliente pode ter A1_DTCAD posterior. Checagem 11."),
          ("Início da operação do grupo", D(2018, 3, 1), "Nenhum cliente pode ter A1_DTCAD anterior (início da Matriz, SM0 v1). Checagem 11."),
          ("Domínio dos e-mails fictícios", "@cliente.example", "Sufixo obrigatório do A1_EMAIL (domínio reservado .example). Checagem 12."),
          ("Código do Brasil (A1_PAIS)", "105", "Código Bacen do Brasil. País diferente exige estado EX e canal Exportação. Checagem 5.")]
for r, (a, b, c) in enumerate(outras, 34):
    wp.cell(row=r, column=1, value=a).font = PRETO
    x = wp.cell(row=r, column=2, value=b); x.font = AZUL; x.fill = FAMA; x.number_format = "dd/mm/yyyy" if isinstance(b, D) else "@"
    wp.cell(row=r, column=3, value=c).font = PRETO
PDB, PINI, PDOM, PBR = "Premissas!$B$34", "Premissas!$B$35", "Premissas!$B$36", "Premissas!$B$37"
PCAN = lambda c: f"Premissas!${c}$4:${c}$7"; PSEG = lambda c: f"Premissas!${c}$12:${c}$19"

# ---- Dominios ----
wd = wb.create_sheet("Dominios")
doms = {"A1_PESSOA": ["F", "J"], "A1_TIPO": ["F", "R", "X"], "A1_RISCO": list("ABCDE"), "A1_MSBLQL": ["1", "2"],
        "A1_ZCANAL": [c[0] for c in CAN], "A1_ZSEG": [s[0] for s in SEG]}
cab(wd, 1, list(doms), [12] * 6, {k: f"Valores permitidos para {k} (lista de validação na aba SA1)." for k in doms})
DR = {}
for j, (k, v) in enumerate(doms.items(), 1):
    for i, x in enumerate(v, 2): wd.cell(row=i, column=j, value=x).font = AZUL; wd.cell(row=i, column=j).number_format = "@"
    DR[k] = f"Dominios!${L(j)}$2:${L(j)}${len(v) + 1}"

# ---- abas _ref ----
def ref(nome, cols, rows, notas, larg):
    w = wb.create_sheet(nome); cab(w, 1, cols, larg, notas)
    for i, row in enumerate(rows, 2):
        for c, v in enumerate(row, 1): x = w.cell(row=i, column=c, value=v); x.font = VERDE; x.number_format = "@"
    return w
ref("SE4_ref", ["E4_CODIGO", "E4_DESCRI", "E4_ZCANAL", "Modalidade", "Prazo máximo (dias)"], [(s[0], s[1], s[2], s[3], s[4]) for s in SE], {
 "E4_CODIGO": "Código da condição, cópia da SE4 v1 (aprovada em 09/12/2026). Aba só para checagem de FK.", "E4_DESCRI": "Descrição, cópia da SE4 v1.",
 "E4_ZCANAL": "Canal da condição, cópia da SE4 v1.", "Modalidade": "À vista ou A prazo, calculada na SE4 v1 (prazo máximo zero = à vista).", "Prazo máximo (dias)": "Última parcela, calculada na SE4 v1."}, [12, 52, 10, 12, 12])
for r in range(2, len(SE) + 2): wb["SE4_ref"].cell(row=r, column=5).number_format = "0"
ref("SA3_ref", ["A3_COD", "A3_NOME", "A3_ZCANAL"], VE, {"A3_COD": "Código do vendedor, cópia da SA3 v1 (aprovada em 09/12/2026). Aba só para checagem de FK.",
 "A3_NOME": "Nome do vendedor, cópia da SA3 v1.", "A3_ZCANAL": "Canal do vendedor, cópia da SA3 v1."}, [10, 34, 10])
w = ref("CC2_ref", ["CC2_EST", "CC2_CODMUN", "CC2_MUN", "CC2_ZREGIAO", "Chave UF + município"], [(m[0], m[1], m[2], m[3], None) for m in MUN], {
 "CC2_EST": "UF do município. EX = exterior (convenção do Protheus).", "CC2_CODMUN": "Código IBGE do município (7 dígitos), NÃO conferido contra a tabela oficial. EX usa 99999.",
 "CC2_MUN": "Nome do município.", "CC2_ZREGIAO": "Região comercial (FK para ZRG, proposta em Premissas). Campo customizado da CC2 (modelo v0.2).",
 "Chave UF + município": "Fórmula. UF + código, usada para localizar o município pela chave composta."}, [10, 14, 28, 12, 16])
for r in range(2, len(MUN) + 2): w.cell(row=r, column=5, value=f"=A{r}&B{r}").font = PRETO
ref("SYA_ref", ["YA_CODGI", "YA_DESCR"], PAIS, {"YA_CODGI": "Código do país (Bacen, 3 dígitos). Só os países usados; os códigos de exportação não foram conferidos contra a tabela oficial.", "YA_DESCR": "Nome do país."}, [10, 24])
RM = len(MUN) + 1; RE = len(SE) + 1; RV = len(VE) + 1; RP = len(PAIS) + 1

# ---- SA1 ----
wz = wb.create_sheet("SA1")
cols = ["A1_FILIAL", "A1_COD", "A1_LOJA", "A1_NOME", "A1_NREDUZ", "A1_PESSOA", "A1_TIPO", "A1_CGC", "A1_INSCR", "A1_END", "A1_EST", "A1_COD_MUN", "A1_MUN",
        "A1_CEP", "A1_PAIS", "A1_COND", "A1_VEND", "A1_LC", "A1_RISCO", "A1_EMAIL", "A1_DTCAD", "A1_MSBLQL", "A1_ZCANAL", "A1_ZSEG", "A1_ZREG",
        "Canal (nome)", "Segmento (nome)", "Região (nome)", "Condição (descrição)", "Vendedor (nome)", "Modalidade",
        "Ctrl: qtd código + loja", "Ctrl: CNPJ/CPF", "Ctrl: município e país", "Ctrl: condição × canal", "Ctrl: vendedor × canal", "Ctrl: segmento × canal",
        "Ctrl: fora do domínio", "Ctrl: atributos vazios", "Ctrl: tipo × canal", "Ctrl: risco × condição", "Ctrl: limite de crédito", "Ctrl: data de cadastro", "Ctrl: e-mail"]
dic = [("A1_FILIAL", "C", 2, "Filial dona do registro. Vazio = cliente compartilhado por todas as empresas e filiais (padrão do Protheus; decisão 1 da aba Decisoes).", "Vazio", "Padrão"),
 ("A1_COD", "C", 6, "Código do cliente. Faixas: 0000xx consumidor final, 0001xx distribuidores, 0002xx bares, restaurantes e eventos, 0003xx exportação. Chave com A1_LOJA.", "Único com a loja", "Padrão"),
 ("A1_LOJA", "C", 2, "Loja (unidade) do cliente. 01 = principal; 02 = filial do mesmo grupo (mesma raiz de CNPJ). Chave com A1_COD.", "01, 02", "Padrão"),
 ("A1_NOME", "C", 60, "Razão social (fictícia).", "Texto", "Padrão"), ("A1_NREDUZ", "C", 20, "Nome reduzido, em maiúsculas.", "Texto", "Padrão"),
 ("A1_PESSOA", "C", 1, "F = pessoa física (consumidor final); J = pessoa jurídica.", "Dominios", "Padrão"),
 ("A1_TIPO", "C", 1, "Tipo do cliente: F = consumidor final (canal 3); R = revendedor (canais 1 e 2); X = exportação (canal 4). S (solidário) não usado: substituição tributária fica fora do portfólio.", "Dominios", "Padrão"),
 ("A1_CGC", "C", 14, "CNPJ (14) ou CPF (11), só números, fictício com dígito verificador válido (testado no gerador). Vazio no consumidor final e na exportação.", "Único", "Padrão"),
 ("A1_INSCR", "C", 18, "Inscrição estadual fictícia com dígito válido em SP; ISENTO nos demais estados. Vazio no consumidor final.", "Texto", "Padrão"),
 ("A1_END", "C", 60, "Endereço fictício. CEP e endereço não são validados.", "Texto", "Padrão"),
 ("A1_EST", "C", 2, "UF do cliente. EX = exterior. Forma a chave com A1_COD_MUN (FK para CC2).", "FK → CC2", "Padrão"),
 ("A1_COD_MUN", "C", 7, "Código IBGE do município (99999 para exterior). Código NÃO conferido contra a tabela oficial.", "FK → CC2", "Padrão"),
 ("A1_MUN", "C", 40, "Nome do município. Deve coincidir com a CC2.", "FK → CC2", "Padrão"), ("A1_CEP", "C", 8, "CEP fictício (sem validação).", "Texto", "Padrão"),
 ("A1_PAIS", "C", 3, "Código do país (Bacen). 105 = Brasil. Outros só na exportação (FK para SYA).", "FK → SYA", "Padrão"),
 ("A1_COND", "C", 3, "Condição de pagamento padrão do cliente (FK para SE4). Precisa ser do mesmo canal do cliente.", "FK → SE4", "Padrão"),
 ("A1_VEND", "C", 6, "Vendedor do cliente (FK para SA3). Precisa ser do mesmo canal do cliente.", "FK → SA3", "Padrão"),
 ("A1_LC", "N", 14, "Limite de crédito em R$. Obrigatório (> 0) nos canais que exigem limite quando a condição é a prazo (Premissas). Zero nas vendas à vista e no cartão.", "R$", "Padrão"),
 ("A1_RISCO", "C", 1, "Classe de risco A (melhor) a E (pior). E = cliente novo ou sem histórico: só vende à vista.", "Dominios", "Padrão"),
 ("A1_EMAIL", "C", 60, "E-mail fictício no domínio reservado .example (Premissas).", "Único", "Padrão"),
 ("A1_DTCAD", "D", 8, "Data de cadastro. Nenhuma NF pode ser anterior (checagem entra com a SF2, Etapa 3).", "Data", "Padrão"),
 ("A1_MSBLQL", "C", 1, "Registro bloqueado: 1 = sim; 2 = não. Todos ativos na v1.", "Dominios", "Padrão"),
 ("A1_ZCANAL", "C", 1, "Canal de venda (FK para ZCN). Um canal por cliente. Valor atual; o histórico fica na ZHC (D24).", "FK → ZCN", "Customizado"),
 ("A1_ZSEG", "C", 2, "Segmento do cliente (FK para ZSG), subordinado ao canal. Valor atual; o histórico fica na ZHC.", "FK → ZSG", "Customizado"),
 ("A1_ZREG", "C", 1, "Fórmula. Região comercial (FK para ZRG), derivada do município na CC2.", "FK → ZRG", "Customizado")]
EX = {"Canal (nome)": "Fórmula. Nome do canal (Premissas).", "Segmento (nome)": "Fórmula. Nome do segmento (Premissas).", "Região (nome)": "Fórmula. Nome da região (Premissas).",
 "Condição (descrição)": "Fórmula. Descrição da condição de pagamento (SE4_ref).", "Vendedor (nome)": "Fórmula. Nome do vendedor (SA3_ref).",
 "Modalidade": "Fórmula. À vista ou A prazo, pela condição (SE4_ref).",
 "Ctrl: qtd código + loja": "Controle. Quantas vezes a combinação código + loja aparece. Esperado: 1. Checagem 1.",
 "Ctrl: CNPJ/CPF": "Controle. 1 se o documento se repete, tem tamanho errado para o tipo de pessoa, ou falta fora do consumidor final e da exportação. Checagem 2.",
 "Ctrl: município e país": "Controle. 1 se UF + município não existe na CC2, o nome difere, o país não existe na SYA ou exterior e Brasil estão misturados. Checagens 3 a 5.",
 "Ctrl: condição × canal": "Controle. 1 se a condição não existe na SE4 ou é de outro canal. Checagem 7.",
 "Ctrl: vendedor × canal": "Controle. 1 se o vendedor não existe na SA3 ou é de outro canal. Checagem 8.",
 "Ctrl: segmento × canal": "Controle. 1 se o segmento não existe ou é de outro canal. Checagem 6.",
 "Ctrl: fora do domínio": "Controle. Campos fora da aba Dominios. Checagem 10.", "Ctrl: atributos vazios": "Controle. Obrigatórios vazios. Checagem 11.",
 "Ctrl: tipo × canal": "Controle. 1 se A1_TIPO não bate com o canal (3 = F, 4 = X, demais = R). Checagem 12.",
 "Ctrl: risco × condição": "Controle. 1 se cliente de risco E tem condição a prazo. Checagem 9.",
 "Ctrl: limite de crédito": "Controle. 1 se o canal exige limite, a condição é a prazo e A1_LC é zero. Checagem 9.",
 "Ctrl: data de cadastro": "Controle. 1 se A1_DTCAD está vazia, depois da data-base ou antes do início da operação. Checagem 13.",
 "Ctrl: e-mail": "Controle. 1 se o e-mail se repete ou está fora do domínio fictício. Checagem 14."}
notas = {d[0]: d[3] for d in dic}; notas.update(EX)
cab(wz, 1, cols, [8, 9, 6, 44, 22, 8, 8, 16, 16, 28, 6, 11, 24, 10, 7, 8, 9, 12, 7, 34, 11, 9, 8, 8, 8, 24, 22, 24, 40, 26, 11] + [12] * 13, notas)
wz.freeze_panes = "E2"
R = lambda c: f"${c}$2:${c}${last}"
for i, c in enumerate(cli, 2):
    cod, loja, nome, nred, pes, tipo, cgc, insc, m, pais, cond, vend, lc, risco, canal, seg, dtcad, cep, email, end = c
    vals = {"B": cod, "C": loja, "D": nome, "E": nred, "F": pes, "G": tipo, "H": cgc, "I": insc, "J": end, "K": m[0], "L": m[1], "M": m[2], "N": cep, "O": pais,
            "P": cond, "Q": vend, "R": lc, "S": risco, "T": email, "U": dtcad, "V": "2", "W": canal, "X": seg}
    for col, v in vals.items():
        x = wz[f"{col}{i}"]; x.value = v; x.font = AZUL
        x.number_format = "dd/mm/yyyy" if col == "U" else ("#,##0" if col == "R" else "@")
    wz[f"Y{i}"] = f'=IFERROR(INDEX(CC2_ref!$D$2:$D${RM},MATCH(K{i}&L{i},CC2_ref!$E$2:$E${RM},0)),"NÃO ENCONTRADO")'
    wz[f"Z{i}"] = f'=IFERROR(INDEX({PCAN("B")},MATCH(W{i},{PCAN("A")},0)),"NÃO ENCONTRADO")'
    wz[f"AA{i}"] = f'=IFERROR(INDEX({PSEG("B")},MATCH(X{i},{PSEG("A")},0)),"NÃO ENCONTRADO")'
    wz[f"AB{i}"] = f'=IFERROR(INDEX(Premissas!$B$24:$B$29,MATCH(Y{i},Premissas!$A$24:$A$29,0)),"NÃO ENCONTRADO")'
    wz[f"AC{i}"] = f'=IFERROR(INDEX(SE4_ref!$B$2:$B${RE},MATCH(P{i},SE4_ref!$A$2:$A${RE},0)),"NÃO ENCONTRADO")'
    wz[f"AD{i}"] = f'=IFERROR(INDEX(SA3_ref!$B$2:$B${RV},MATCH(Q{i},SA3_ref!$A$2:$A${RV},0)),"NÃO ENCONTRADO")'
    wz[f"AE{i}"] = f'=IFERROR(INDEX(SE4_ref!$D$2:$D${RE},MATCH(P{i},SE4_ref!$A$2:$A${RE},0)),"NÃO ENCONTRADO")'
    wz[f"AF{i}"] = f'=COUNTIFS({R("B")},B{i},{R("C")},C{i})'
    wz[f"AG{i}"] = (f'=IF(H{i}="",IF(OR(F{i}="F",W{i}="4"),0,1),IF(OR(COUNTIFS({R("H")},H{i})>1,LEN(H{i})<>IF(F{i}="J",14,11),NOT(ISNUMBER(--H{i}))),1,0))')
    wz[f"AH{i}"] = (f'=IF(COUNTIFS(CC2_ref!$A$2:$A${RM},K{i},CC2_ref!$B$2:$B${RM},L{i})<>1,1,IF(IFERROR(INDEX(CC2_ref!$C$2:$C${RM},MATCH(K{i}&L{i},CC2_ref!$E$2:$E${RM},0)),"")<>M{i},1,'
                    f'IF(COUNTIFS(SYA_ref!$A$2:$A${RP},O{i})<>1,1,IF((O{i}={PBR})=(K{i}<>"EX"),0,1))))')
    wz[f"AI{i}"] = f'=IFERROR(IF(INDEX(SE4_ref!$C$2:$C${RE},MATCH(P{i},SE4_ref!$A$2:$A${RE},0))=W{i},0,1),1)'
    wz[f"AJ{i}"] = f'=IFERROR(IF(INDEX(SA3_ref!$C$2:$C${RV},MATCH(Q{i},SA3_ref!$A$2:$A${RV},0))=W{i},0,1),1)'
    wz[f"AK{i}"] = f'=IFERROR(IF(INDEX({PSEG("C")},MATCH(X{i},{PSEG("A")},0))=W{i},0,1),1)'
    wz[f"AL{i}"] = "=" + "+".join(f'IF(COUNTIFS({DR[k]},{c2}{i})=0,1,0)' for k, c2 in [("A1_PESSOA", "F"), ("A1_TIPO", "G"), ("A1_RISCO", "S"), ("A1_MSBLQL", "V"), ("A1_ZCANAL", "W"), ("A1_ZSEG", "X")])
    wz[f"AM{i}"] = "=" + "+".join(f'({c2}{i}="")' for c2 in ["B","C","D","E","F","G","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X"])
    wz[f"AN{i}"] = f'=IF(G{i}=IF(W{i}="3","F",IF(W{i}="4","X","R")),0,1)'
    wz[f"AO{i}"] = f'=IF(AND(S{i}="E",AE{i}<>"À vista"),1,0)'
    wz[f"AP{i}"] = f'=IF(AND(IFERROR(INDEX({PCAN("C")},MATCH(W{i},{PCAN("A")},0)),"N")="S",AE{i}="A prazo"),IF(R{i}>0,0,1),0)'
    wz[f"AQ{i}"] = f'=IF(OR(U{i}="",U{i}>{PDB},U{i}<{PINI}),1,0)'
    wz[f"AR{i}"] = f'=IF(COUNTIFS({R("T")},T{i})>1,1,IF(RIGHT(T{i},LEN({PDOM}))={PDOM},0,1))'
    for col in range(25, 45): wz.cell(row=i, column=col).font = PRETO
    for col in range(32, 45): wz.cell(row=i, column=col).fill = FINA
    for col in range(1, 25): wz.cell(row=i, column=col).border = BORDA
for k, col in [("A1_PESSOA", "F"), ("A1_TIPO", "G"), ("A1_RISCO", "S"), ("A1_MSBLQL", "V"), ("A1_ZCANAL", "W"), ("A1_ZSEG", "X")]:
    dv = DataValidation(type="list", formula1="=" + DR[k], allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref = f"A1:{L(len(cols))}{last}"

# ---- Dicionario, Checagens, Decisoes ----
wdi = wb.create_sheet("Dicionario")
cab(wdi, 1, ["Campo", "Tipo", "Tam.", "Descrição", "Valores / regra", "Origem"], [14, 6, 6, 110, 18, 14], {
 "Campo": "Nome do campo na SA1.", "Tipo": "C = caractere; N = numérico; D = data.", "Tam.": "Tamanho proposto (SX3), não conferido no dicionário real.",
 "Descrição": "Significado do campo.", "Valores / regra": "Valores permitidos ou regra.", "Origem": "Padrão do Protheus ou Customizado (Z)."})
for r, row in enumerate(dic, 2):
    for c2, v in enumerate(row, 1): wdi.cell(row=r, column=c2, value=v).font = PRETO
wrap(wdi, 2, len(dic) + 1, 4, 4)
wk = wb.create_sheet("Checagens")
cab(wk, 1, ["#", "Teste", "Resultado", "Esperado", "Status", "Como ler"], [4, 62, 11, 10, 12, 80], {
 "#": "Número da checagem.", "Teste": "O que é verificado.", "Resultado": "Vínculo com as abas SA1 e Premissas: casos que falham.", "Esperado": "Valor esperado (entrada).",
 "Status": "OK = igual ao esperado; ERRO = diferente; ALERTA = teste ainda não aplicável.", "Como ler": "O que significa e o que corrigir."})
Z = lambda c: f"SA1!{R(c)}"
chk = [("Código + loja único (PK)", f'=COUNTIFS({Z("AF")},">1")', "Combinações repetidas."),
 ("CNPJ/CPF único e com o tamanho do tipo de pessoa", f'=SUM({Z("AG")})', "Repetido, tamanho errado ou ausente fora do consumidor final e da exportação."),
 ("Município (UF + código) existe na CC2, com o mesmo nome; país existe na SYA; exterior só com país estrangeiro", f'=SUM({Z("AH")})', "FK de localização quebrada."),
 ("Região derivada do município existe na ZRG", f'=COUNTIFS({Z("Y")},"NÃO ENCONTRADO")', "Município sem região."),
 ("Condição de pagamento existe na SE4 e é do canal do cliente", f'=SUM({Z("AI")})', "A1_COND inexistente ou de outro canal."),
 ("Vendedor existe na SA3 e é do canal do cliente", f'=SUM({Z("AJ")})', "A1_VEND inexistente ou de outro canal."),
 ("Segmento existe e pertence ao canal do cliente", f'=SUM({Z("AK")})', "A1_ZSEG inexistente ou de outro canal."),
 ("Valores dentro dos domínios", f'=SUM({Z("AL")})', "Valores fora das listas da aba Dominios."),
 ("Risco E só com condição à vista; limite > 0 nos canais que exigem, a prazo", f'=SUM({Z("AO")})+SUM({Z("AP")})', "Cliente novo vendendo a prazo ou a prazo sem limite."),
 ("Atributos obrigatórios preenchidos", f'=SUM({Z("AM")})', "Campos obrigatórios vazios."),
 ("Tipo do cliente coerente com o canal (3 = F, 4 = X, demais = R)", f'=SUM({Z("AN")})', "A1_TIPO incoerente."),
 ("Data de cadastro entre o início da operação e a data-base", f'=SUM({Z("AQ")})', "Cadastro futuro ou anterior à operação."),
 ("E-mail único e no domínio fictício", f'=SUM({Z("AR")})', "E-mail repetido ou fora de .example."),
 ("Todo canal e todo segmento tem ao menos um cliente", "=COUNTIFS(Premissas!$D$4:$D$7,0)+COUNTIFS(Premissas!$D$12:$D$19,0)", "Canal ou segmento sem cliente."),
]
for r, (t, f, como) in enumerate(chk, 2):
    wk.cell(row=r, column=1, value=r - 1); wk.cell(row=r, column=2, value=t); wk.cell(row=r, column=3, value=f)
    wk.cell(row=r, column=4, value=0).font = AZUL; wk.cell(row=r, column=5, value=f'=IF(C{r}=D{r},"OK","ERRO")'); wk.cell(row=r, column=6, value=como)
r0 = len(chk) + 2
for k, (t, como) in enumerate([("Toda NF (SF2) e título (SE1) tem cliente na SA1, emitidos depois de A1_DTCAD", "Entra com as fatos (Etapa 3)."),
                               ("Dígito verificador do CNPJ, CPF e IE testado fora da planilha", "Testado no gerador (Python): todos válidos. Não há fórmula na planilha.")]):
    wk.cell(row=r0 + k, column=1, value=r0 + k - 1); wk.cell(row=r0 + k, column=2, value=t); wk.cell(row=r0 + k, column=5, value="ALERTA"); wk.cell(row=r0 + k, column=6, value=como)
r = r0 + 3
wk.cell(row=r, column=2, value="Resumo").font = NEG; wk.cell(row=r, column=3, value=f'=COUNTIFS(E2:E{r - 2},"ERRO")'); wk.cell(row=r, column=4, value="erros")
for k, (t, f) in enumerate([("Clientes (linhas)", f'=COUNTA({Z("B")})'), ("Clientes distintos (código)", f'=SUMPRODUCT(1/COUNTIFS({Z("B")},{Z("B")}))'),
                            ("Lojas 02", f'=COUNTIFS({Z("C")},"02")'), ("Risco E", f'=COUNTIFS({Z("S")},"E")')], 1):
    wk.cell(row=r + k, column=2, value=t); wk.cell(row=r + k, column=3, value=f)
for row in wk.iter_rows(min_row=2):
    for c2 in row:
        if c2.value is not None and c2.column != 4: c2.font = PRETO
wrap(wk, 2, r + 5, 2, 2); wrap(wk, 2, r + 5, 6, 6)
wdc = wb.create_sheet("Decisoes")
cab(wdc, 1, ["#", "Decisão", "Alternativa descartada", "Justificativa", "Status", "Comentário do Dennis"], [4, 55, 38, 70, 14, 40], {
 "#": "Número da decisão (ID D82+ atribuído na aprovação).", "Decisão": "O que foi decidido.", "Alternativa descartada": "Opção avaliada e não adotada.",
 "Justificativa": "Por que a decisão foi tomada.", "Status": "Proposta, Aprovada (com ID do memory.md ou Dennis), Aprovada com ajuste ou Pendente.",
 "Comentário do Dennis": "Observação do revisor (Dennis); entrada livre."})
dec = [("SA1 compartilhada entre empresas e filiais: A1_FILIAL vazio. Quem fatura vem da nota (F2_FILIAL), não do cadastro", "SA1 separada por empresa (01 e 02)", "Padrão do Protheus para cliente e fornecedor; evita o mesmo bar cadastrado duas vezes (Matriz e subsidiária) e facilita consolidação. A silver separa por EMPFIL pela nota."),
 ("Chave A1_COD + A1_LOJA; faixas de código por canal; loja 02 = filial do mesmo grupo (3 distribuidores, mesma raiz de CNPJ)", "Código sequencial único", "Reproduz a chave real do Protheus e exercita a chave composta na silver."),
 ("93 linhas (90 clientes): 2 consumidores finais padrão (taproom e e-commerce, sem CPF), 12 distribuidores (+3 lojas), 70 entre bares, restaurantes e eventos, 6 importadores", "Um cliente por consumidor do e-commerce", "Venda a consumidor final entra pelo cliente padrão, como no Protheus (balcão). O volume de pessoas físicas não agrega ao modelo."),
 ("Segmentos (ZSG, 8) e regiões (ZRG, 6) como no modelo de dados 5.1, com códigos propostos 01–08 e 1–6; A1_ZREG derivada do município", "Região digitada no cliente", "Evita divergência entre município e região. As tabelas ZSG e ZRG herdam os códigos quando forem construídas."),
 ("38 municípios + exterior (CC2_ref parcial); códigos IBGE de 7 dígitos NÃO conferidos contra a tabela oficial; países por código Bacen também não conferidos", "Tabela completa de municípios", "Sem acesso ao site do IBGE no ambiente de construção. A CC2 completa fica para depois; conferir antes de uso fora do portfólio."),
 ("A1_COND e A1_VEND do mesmo canal do cliente; risco E só à vista; limite de crédito obrigatório a prazo nos canais 1, 2 e 4", "Condição livre", "Torna a D29 verificável por checagem. Taproom e e-commerce: cartão, risco da adquirente, sem limite."),
 ("Dados fictícios: CNPJ/CPF e IE de SP com dígito válido (testado no Python), ISENTO fora de SP, e-mail @cliente.example, endereços e CEP inventados", "CNPJ aleatório sem dígito", "Mesmo critério de D52 (dados pessoais fictícios)."),
 ("SA1 guarda só o estado atual de segmento, município e canal; o histórico vai para a ZHC (D14/D24), que nasce com uma linha por cliente em A1_DTCAD", "Histórico na SA1", "Já aprovado no modelo de dados. Sem troca de segmento na v1."),
 ("Exportação: A1_EST = EX, A1_COD_MUN = 99999, A1_PAIS pelo código Bacen, sem CGC", "Município fictício no exterior", "Convenção do Protheus. Região 6 (Exterior) deriva da CC2."),
 ("Empresas do grupo (intercompany Matriz → subsidiária) não são clientes da SA1 na v1; ficam na ZIC", "Cadastrar a 0201 como cliente da 0101", "ZIC já trata intercompany e eliminações. Se quiser a NF intercompany na SF2, a SA1 ganha uma linha. Aprovada: intercompany fora da SA1 na v1."),
 ("A1_NATUREZ (→ SED) fora da v1; entra com a SED", "Natureza fixa digitada", "A SED não existe ainda.")]
for r, (a, b, c) in enumerate(dec, 2):
    wdc.cell(row=r, column=1, value=r - 1)
    for col, v in enumerate((a, b, c, f"Aprovada (Dennis, 09/12/2026; D{80 + r})"), 2): wdc.cell(row=r, column=col, value=v)
    for col in range(1, 6): wdc.cell(row=r, column=col).font = PRETO
    wdc.cell(row=r, column=6).font = AZUL
wrap(wdc, 2, len(dec) + 1, 2, 4)
for w in wb.worksheets: w.sheet_view.showGridLines = False
wb.move_sheet("SA1", offset=-7)
wb.save(OUT); print("ok", n, "linhas;", wb.sheetnames)
