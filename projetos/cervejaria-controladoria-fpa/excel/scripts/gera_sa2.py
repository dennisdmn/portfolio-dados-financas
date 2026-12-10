import sys, random, datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
D=datetime.date; OUT=sys.argv[1]; DIR=sys.argv[2] if len(sys.argv)>2 else "/mnt/project-files/etapa2/"  # DIR = pasta com SA1_clientes_v1.1, SA3_vendedores_v1.1 e sm0_docs.py
sys.path.insert(0, DIR); from sm0_docs import cnpj_dv, ie_sp
F="Arial"
AZUL=Font(name=F,size=10,color="0000FF"); PRETO=Font(name=F,size=10); VERDE=Font(name=F,size=10,color="008000")
NEG=Font(name=F,size=10,bold=True); TIT=Font(name=F,size=13,bold=True); CAB=Font(name=F,size=10,bold=True,color="FFFFFF")
FCAB=PatternFill("solid",fgColor="1F3864"); FAMA=PatternFill("solid",fgColor="FFF2CC"); FINA=PatternFill("solid",fgColor="F2F2F2")
BORDA=Border(bottom=Side(style="thin",color="BFBFBF"))
random.seed(42)
wb=Workbook(); wb.calculation.fullCalcOnLoad=True
def cab(ws,row,nomes,larg,notas):
    for i,n in enumerate(nomes,1):
        c=ws.cell(row=row,column=i,value=n); c.font,c.fill=CAB,FCAB
        c.alignment=Alignment(wrap_text=True,vertical="center"); ws.column_dimensions[L(i)].width=larg[i-1]
        t=notas.get(n); assert t,(ws.title,n); cm=Comment(t,"Modelo"); cm.width,cm.height=320,110; c.comment=cm
def wrap(ws,r1,r2,c1,c2):
    for r in range(r1,r2+1):
        for c in range(c1,c2+1): ws.cell(row=r,column=c).alignment=Alignment(wrap_text=True,vertical="top")
# ---- referências
cc2=[r[:4] for r in load_workbook(DIR+"SA1_clientes_v1.1.xlsx")["CC2_ref"].iter_rows(min_row=2,values_only=True)]
MD={m[2]:m for m in cc2}
sa3=[r for r in load_workbook(DIR+"SA3_vendedores_v1.1.xlsx")["SA3"].iter_rows(min_row=2,values_only=True) if r[1]]
ext={r[13]:r for r in sa3 if r[13]}   # A3_FORNECE -> linha SA3
assert sorted(ext)==["000001","000002","000003","000004"],ext.keys()
# ---- categorias
CAT=[("MP","Matéria-prima (malte, lúpulo, levedura, adjuntos, químicos)","2.01.01","013"),
     ("EMB","Embalagens (latas, garrafas, barris, rótulos, caixas, tampas)","2.01.02","015"),
     ("UTIL","Utilidades (energia, gás, água, gases industriais)","2.02.01","016"),
     ("SERV","Serviços (transporte, manutenção, limpeza, consultorias)","2.03.01","016"),
     ("IND","Indiretos (escritório, TI, EPI, marketing)","2.04.01","014"),
     ("REP","Representantes comerciais (comissão, via SA3)","2.05.01","016")]
CONDS=[("013","Compra - à vista","0"),("014","Compra - 15 dias","15"),("015","Compra - 28 dias","28"),
       ("016","Compra - 30 dias","30"),("017","Compra - 30/60 dias (2x)","30,60"),("018","Compra - 60 dias","60")]
# cod,nome,nred,cat,pessoa,município,país,cond,bairro,início
S=[("Malteria Campo Dourado Ltda","MALTERIA CAMPO D","MP","J","Piracicaba","105","015","Distrito Industrial",D(2018,2,1)),
 ("Cereais Serra Verde S.A.","CEREAIS SERRA V","MP","J","Jundiaí","105","015","Distrito Industrial",D(2018,2,1)),
 ("Bavaria Malz Import GmbH","BAVARIA MALZ","MP","X","Exterior","023","018","",D(2019,5,6)),
 ("Hopfen do Vale Comércio de Lúpulo Ltda","HOPFEN DO VALE","MP","J","Campinas","105","016","Jardim Eulina",D(2018,2,1)),
 ("Yakima Pacific Hops LLC","YAKIMA HOPS","MP","X","Exterior","249","018","",D(2019,8,12)),
 ("Biofermentos Nacional Ltda","BIOFERMENTOS","MP","J","Sumaré","105","016","Parque Industrial",D(2018,3,1)),
 ("Brasilquim Insumos Químicos Ltda","BRASILQUIM","MP","J","Paulínia","105","016","Distrito Industrial",D(2018,4,1)),
 ("Doce Grão Açúcar e Adjuntos Ltda","DOCE GRAO","MP","J","Limeira","105","015","Centro",D(2021,9,1)),
 ("Latas do Brasil Embalagens S.A.","LATAS DO BRASIL","EMB","J","Jacareí" if False else "São José dos Campos","105","015","Distrito Industrial",D(2018,6,1)),
 ("Metalpack Latas Ltda","METALPACK","EMB","J","Guarulhos","105","015","Cumbica",D(2022,3,1)),
 ("Vidraria Paulista Ltda","VIDRARIA PAULISTA","EMB","J","Osasco","105","017","Industrial",D(2018,6,1)),
 ("Barris Inox Aço Ltda","BARRIS INOX","EMB","J","Sorocaba","105","018","Éden",D(2018,7,1)),
 ("Gráfica Rótulo Fino Ltda","ROTULO FINO","EMB","J","Campinas","105","016","Jardim do Lago",D(2018,5,1)),
 ("Etiquetas Premium Adesivos Ltda","ETIQ PREMIUM","EMB","J","Santo André","105","016","Vila Pires",D(2023,1,2)),
 ("Papelão Ondulado Bandeirantes Ltda","PAPELAO BANDEIR","EMB","J","Mogi das Cruzes","105","016","Distrito Industrial",D(2018,6,1)),
 ("Tampas e Lacres Cruzeiro Ltda","TAMPAS CRUZEIRO","EMB","J","Barueri","105","016","Alphaville Industrial",D(2020,2,3)),
 ("Paletes e Filmes Plásticos Ltda","PALETES FILMES","EMB","J","Hortolândia","105","014","Jardim Amanda",D(2018,8,1)),
 ("Companhia de Energia Elétrica Regional S.A.","CIA ENERGIA REG","UTIL","J","Campinas","105","016","Centro",D(2018,3,1)),
 ("Gás Natural Distribuição Paulista S.A.","GAS NAT PAULISTA","UTIL","J","São Paulo","105","016","Brooklin",D(2018,3,1)),
 ("Saneamento Municipal de Campinas","SANEAMENTO CAMP","UTIL","J","Campinas","105","016","Centro",D(2018,3,1)),
 ("Gases Industriais CO2 Puro Ltda","CO2 PURO","UTIL","J","Paulínia","105","016","Distrito Industrial",D(2018,4,1)),
 ("Transportadora Rota Fria Ltda","ROTA FRIA","SERV","J","Guarulhos","105","016","Cumbica",D(2018,9,1)),
 ("Logística Expresso Paulista Ltda","EXPRESSO PAULISTA","SERV","J","Campinas","105","016","Jardim Chapadão",D(2021,8,2)),
 ("Frete Rápido Ribeirão Ltda","FRETE RAPIDO RP","SERV","J","Ribeirão Preto","105","016","Ribeirânia",D(2021,8,2)),
 ("Manutenção Industrial Cervejeira Ltda","MANUT CERVEJEIRA","SERV","J","Campinas","105","016","Jardim do Trabalhador",D(2018,5,1)),
 ("Refrigeração Frio Total Ltda","FRIO TOTAL","SERV","J","Valinhos","105","016","Vila Bissoto",D(2019,1,2)),
 ("Limpeza e Controle de Pragas Ltda","LIMPEZA PRAGAS","SERV","J","Campinas","105","016","Taquaral",D(2018,3,1)),
 ("Contabilidade e Consultoria Fiscal Ltda","CONTAB CONSULT","SERV","J","Campinas","105","016","Cambuí",D(2018,3,1)),
 ("Assessoria Jurídica Empresarial S/S","ASSESSORIA JUR","SERV","J","São Paulo","105","016","Itaim Bibi",D(2019,6,3)),
 ("Laboratório Análises de Bebidas Ltda","LAB BEBIDAS","SERV","J","Piracicaba","105","016","Centro",D(2018,7,2)),
 ("Papelaria e Suprimentos Central Ltda","PAPELARIA CENTRAL","IND","J","Campinas","105","014","Centro",D(2018,3,1)),
 ("TechSul Informática e Licenças Ltda","TECHSUL","IND","J","São Paulo","105","016","Vila Olímpia",D(2020,1,2)),
 ("Nuvem Fácil Serviços de Software Ltda","NUVEM FACIL","IND","J","Florianópolis","105","013","Centro",D(2022,5,2)),
 ("EPI Segura Uniformes Ltda","EPI SEGURA","IND","J","Sumaré","105","016","Centro",D(2018,4,1)),
 ("Agência Lúpulo Criativo Marketing Ltda","AGENCIA LUPULO","IND","J","São Paulo","105","016","Pinheiros",D(2021,3,1)),
 ("Seguradora Patrimonial Brasil S.A.","SEGURADORA PB","IND","J","São Paulo","105","013","Centro",D(2018,3,1))]
# códigos: 1-4 reps; demais por categoria
ROWS=[]
for c in ("000001","000002","000003","000004"):
    a=ext[c]; ROWS.append(dict(cod=c,nome=a[2],nred=a[3],cat="REP",tipo="F",cgc=a[11],mun="Campinas" if a[6] in ("0101",) else ("Ribeirão Preto" if a[6]=="0102" else "São Paulo"),pais="105",cond="016",bairro="Centro",ini=a[15]))
faixa={"MP":10,"EMB":30,"UTIL":50,"SERV":60,"IND":80}; cont={}
for nome,nred,cat,tipo,mun,pais,cond,bai,ini in S:
    cont[cat]=cont.get(cat,faixa[cat])+1 if cat in cont else faixa[cat]+1
    ROWS.append(dict(cod=f"{cont[cat]:06d}",nome=nome,nred=nred,cat=cat,tipo=tipo,cgc=None,mun=mun,pais=pais,cond=cond,bairro=bai,ini=ini))
N=len(ROWS); last=N+1
BANCOS=["001","033","104","237","341"]
for r in ROWS:
    m=MD[r["mun"]]; r["uf"],r["cmun"]=m[0],m[1]
    if r["tipo"]=="J":
        r["cgc"]=cnpj_dv(str(random.randint(10**7,10**8-1))+"0001")
        r["insc"]=ie_sp(str(random.randint(10**7,10**8-1)),"000") if (r["uf"]=="SP" and r["cat"] in("MP","EMB","UTIL")) else "ISENTO"
        r["banco"]=random.choice(BANCOS); r["ag"]=f"{random.randint(1,9999):04d}"; r["cta"]=f"{random.randint(10000,99999)}-{random.randint(0,9)}"
    elif r["tipo"]=="F": r["insc"]="ISENTO"; r["banco"]=random.choice(BANCOS); r["ag"]=f"{random.randint(1,9999):04d}"; r["cta"]=f"{random.randint(10000,99999)}-{random.randint(0,9)}"
    else: r["cgc"]=None; r["insc"]=None; r["banco"]=r["ag"]=r["cta"]=None
    r["cep"]=None if r["tipo"]=="X" else f"{random.randint(1000000,19999999):08d}"
    r["end"]=("Exterior - endereço no cadastro do importador" if r["tipo"]=="X" else random.choice(["Rua","Avenida","Rodovia"])+" "+random.choice(["das Indústrias","Brasil","dos Estados","Santos Dumont","Dom Pedro I","das Acácias"])+", "+str(random.randint(10,2999)))
    r["conta"]="210101002" if r["tipo"]=="X" else "210101001"
    r["nat"]=dict((c[0],c[2]) for c in CAT)[r["cat"]]
    r["email"]=f"{r['cod']}.01@fornecedor.example"
assert len({r["cod"] for r in ROWS})==N
# ---- LEIAME
ws=wb.active; ws.title="LEIAME"
txt=[("SA2 — Fornecedores | Cervejaria fictícia Lupulária | Etapa 2 — versão v1 (aprovada pelo Dennis em 2026-12-10)",TIT),
 ("Dados 100% fictícios (CNPJ/CPF com dígito válido, e-mail em domínio reservado .example). SA2 é tabela padrão do Protheus (A2_*); A2_Z* são campos customizados.",PRETO),("",PRETO),
 ("Abas",NEG),("SA2 — cadastro: um fornecedor/loja por linha. Cálculo e controle à direita (cinza).",PRETO),
 ("Premissas — categorias (A2_ZCATEG) com natureza e condição padrão, contas contábeis, domínio do e-mail.",PRETO),
 ("CT1_ref, SE4_ref, CC2_ref, SYA_ref, SA3_ref — cópias só para checagem de FK. A relação oficial fica na silver (Etapa 5) e no Power BI (Etapa 6).",PRETO),
 ("Dicionario, Dominios, Checagens, Decisoes — como nas demais dimensões (coluna F de Decisoes é para seu comentário).",PRETO),("",PRETO),
 ("Fonte azul = entrada | amarelo = premissa-chave | preta = fórmula | verde = cópia de outra tabela | cinza = controle",PRETO),
 ("Passe o mouse sobre o cabeçalho de qualquer coluna para ver a descrição do campo.",PRETO),
 ("Cadastro compartilhado entre filiais (A2_FILIAL vazio), como a SA1 (D82). Fornecedores 000001–000004 = representantes externos da SA3 (A3_FORNECE).",PRETO),
 ("Fonte TOTVS: campos A2_COD, A2_LOJA, A2_NOME, A2_NREDUZ, A2_END, A2_BAIRRO, A2_EST, A2_MUN, A2_TIPO, A2_CGC confirmados na Central de Atendimento TOTVS. Demais campos: NÃO CONFIRMADO (TDN indisponível nesta consulta). Ver aba Dicionario.",PRETO)]
for i,(t,f) in enumerate(txt,1): ws.cell(row=i,column=i if False else 1,value=t).font=f
ws.column_dimensions["A"].width=150
# ---- Premissas
wp=wb.create_sheet("Premissas"); wp["A1"]="Premissas da SA2"; wp["A1"].font=TIT
cab(wp,3,["Categoria (A2_ZCATEG)","Descrição","Natureza padrão (A2_NATUREZ)","Condição padrão (A2_COND)","Fornecedores"],[22,62,28,24,14],{
 "Categoria (A2_ZCATEG)":"Código da categoria de compra (customizado).","Descrição":"O que a categoria cobre.",
 "Natureza padrão (A2_NATUREZ)":"Código da natureza financeira (FK para a SED v1, D116–D124). Checagem 10.",
 "Condição padrão (A2_COND)":"Condição de pagamento mais comum da categoria (FK para SE4). Editável.","Fornecedores":"Fórmula. Quantidade de fornecedores na categoria."})
for r,(c,d,n,co) in enumerate(CAT,4):
    wp.cell(row=r,column=1,value=c).font=PRETO; wp.cell(row=r,column=2,value=d).font=PRETO
    x=wp.cell(row=r,column=3,value=n); x.font=AZUL; x.fill=FAMA
    x=wp.cell(row=r,column=4,value=co); x.font=AZUL; x.fill=FAMA; x.number_format="@"
    wp.cell(row=r,column=5,value=f"=COUNTIFS(SA2!$AA$2:$AA${last},A{r})").font=PRETO
wp["A11"]="Outras premissas"; wp["A11"].font=NEG
cab(wp,12,["Premissa","Valor","Uso"],[22,62,28],{"Premissa":"Nome do parâmetro.","Valor":"Valor editável.","Uso":"Onde é usado."})
wp.column_dimensions["C"].width=28
OUTR=[("Conta fornecedor nacional","210101001","A2_CONTA de fornecedor nacional (CT1 v1.2). Checagem 6."),
      ("Conta fornecedor estrangeiro","210101002","A2_CONTA de fornecedor do exterior (CT1 v1.2). Checagem 6."),
      ("Domínio do e-mail","@fornecedor.example","Sufixo obrigatório de A2_EMAIL. Checagem 9."),
      ("País Brasil (YA_CODGI)","105","Código Bacen do Brasil. Fornecedor com A2_EST diferente de EX tem este país.")]
for r,(a,b,c) in enumerate(OUTR,13):
    wp.cell(row=r,column=1,value=a).font=PRETO; x=wp.cell(row=r,column=2,value=b); x.font=AZUL; x.fill=FAMA; x.number_format="@"
    wp.cell(row=r,column=3,value=c).font=PRETO
PCT=lambda c:f"Premissas!${c}$4:${c}$9"
# ---- refs
def ref(nome,cols,rows,notas,larg):
    w=wb.create_sheet(nome); cab(w,1,cols,larg,notas)
    for i,row in enumerate(rows,2):
        for c,v in enumerate(row,1): x=w.cell(row=i,column=c,value=v); x.font=VERDE; x.number_format="@"
    return w
ref("CT1_ref",["CT1_CONTA","CT1_DESC01"],[("210101001","Fornecedores nacionais"),("210101002","Fornecedores estrangeiros"),("210101003","Fornecedores intercompany")],
 {"CT1_CONTA":"Conta analítica, cópia da CT1 v1.2 (só para checagem de FK).","CT1_DESC01":"Descrição da conta, cópia da CT1 v1.2."},[14,34])
ref("SE4_ref",["E4_CODIGO","E4_DESCRI","E4_COND"],CONDS,
 {"E4_CODIGO":"Código da condição. 013–018 são PROPOSTAS de compra (a incluir na SE4 v1.2 após aprovação). Vendas 001–012 ficam na SE4 v1.1.","E4_DESCRI":"Descrição da condição.","E4_COND":"Dias das parcelas."},[10,34,12])
ref("CC2_ref",["CC2_EST","CC2_CODMUN","CC2_MUN","Chave UF + município"],[(m[0],m[1],m[2],m[0]+m[1]) for m in cc2],
 {"CC2_EST":"UF, cópia da CC2 usada na SA1 v1.1.","CC2_CODMUN":"Código IBGE (7 dígitos), NÃO conferido contra a tabela oficial. EX = 99999.","CC2_MUN":"Nome do município.","Chave UF + município":"UF + código, para busca."},[8,12,26,16])
ref("SYA_ref",["YA_CODGI","YA_DESCR"],[("105","Brasil"),("249","Estados Unidos"),("023","Alemanha")],
 {"YA_CODGI":"Código Bacen do país (SA1 v1.1).","YA_DESCR":"Nome do país."},[10,24])
ref("SA3_ref",["A3_COD","A3_NOME","A3_CGC","A3_ZTIPO","A3_FORNECE","A3_LOJA"],[(r[1],r[2],r[11],r[4],r[13],r[14]) for r in sa3],
 {"A3_COD":"Código do vendedor, cópia da SA3 v1.1.","A3_NOME":"Nome do vendedor.","A3_CGC":"CPF do vendedor.","A3_ZTIPO":"Interno ou Externo.","A3_FORNECE":"Fornecedor (SA2) do vendedor externo.","A3_LOJA":"Loja do fornecedor."},[10,32,14,10,12,8])
for n in("CT1_ref","SE4_ref","CC2_ref","SYA_ref","SA3_ref"):
    pass
# ---- Dominios
wd=wb.create_sheet("Dominios")
doms={"A2_TIPO":["F","J","X"],"A2_ZCATEG":[c[0] for c in CAT],"A2_MSBLQL":["1","2"]}
cab(wd,1,list(doms),[12,12,12],{k:f"Valores permitidos para {k} (lista de validação na aba SA2). F = pessoa física; J = jurídica; X = exterior (F e J confirmados na Central TOTVS; X NÃO CONFIRMADO)." if k=="A2_TIPO" else f"Valores permitidos para {k} (lista de validação na aba SA2)." for k in doms})
DR={}
for j,(k,v) in enumerate(doms.items(),1):
    for i,x in enumerate(v,2): wd.cell(row=i,column=j,value=x).font=AZUL; wd.cell(row=i,column=j).number_format="@"
    DR[k]=f"Dominios!${L(j)}$2:${L(j)}${len(v)+1}"
# ---- SA2
wz=wb.create_sheet("SA2",1)
cols=["A2_FILIAL","A2_COD","A2_LOJA","A2_NOME","A2_NREDUZ","A2_TIPO","A2_CGC","A2_INSCR","A2_END","A2_BAIRRO","A2_EST","A2_COD_MUN","A2_MUN","A2_CEP","A2_PAIS",
 "A2_COND","A2_CONTA","A2_NATUREZ","A2_BANCO","A2_AGENCIA","A2_NUMCON","A2_EMAIL","A2_ZDTCAD","A2_MSBLQL","A2_ZCATEG",
 "Município válido","Categoria (descrição)","Categoria","Condição (descrição)","Conta (descrição)","País (nome)",
 "Ctrl: qtd código + loja","Ctrl: CNPJ/CPF","Ctrl: município e país","Ctrl: fora do domínio","Ctrl: atributos vazios","Ctrl: conta × origem","Ctrl: condição","Ctrl: e-mail","Ctrl: natureza × categoria","Ctrl: vínculo SA3"]
# reorganização: colunas calculadas ficam após Z; AA = categoria (cópia p/ COUNTIFS)
dic=[("A2_FILIAL","C",2,"Filial dona do registro. Vazio = fornecedor compartilhado por todas as filiais (D98).","Vazio","Padrão (não confirmado)"),
("A2_COD","C",6,"Código do fornecedor (parte 1 da chave). 000001–000004 = representantes externos da SA3. Faixas: 0001x MP, 0003x embalagens, 0005x utilidades, 0006x serviços, 0008x indiretos.","Único com a loja","Padrão (confirmado)"),
("A2_LOJA","C",2,"Loja do fornecedor (parte 2 da chave). 01 em todos nesta versão.","01","Padrão (confirmado)"),
("A2_NOME","C",60,"Razão social (fictícia). Para pessoa física, nome da pessoa.","Texto","Padrão (confirmado)"),
("A2_NREDUZ","C",20,"Nome reduzido (nome fantasia), em maiúsculas.","Texto","Padrão (confirmado)"),
("A2_TIPO","C",1,"Tipo de fornecedor: F = pessoa física; J = pessoa jurídica; X = exterior.","Dominios","Padrão (F confirmado; J e X não confirmado)"),
("A2_CGC","C",14,"CNPJ (jurídica) ou CPF (física), só números, com dígito válido. Vazio no exterior.","Único","Padrão (confirmado)"),
("A2_INSCR","C",18,"Inscrição estadual (SP, com dígito válido) ou ISENTO. Vazio no exterior.","Texto","Padrão (não confirmado)"),
("A2_END","C",60,"Endereço fictício.","Texto","Padrão (confirmado)"),
("A2_BAIRRO","C",30,"Bairro.","Texto","Padrão (confirmado)"),
("A2_EST","C",2,"UF. EX = exterior. Forma a chave com A2_COD_MUN (FK para CC2).","FK → CC2","Padrão (confirmado)"),
("A2_COD_MUN","C",7,"Código IBGE de 7 dígitos (D108: a silver padroniza; a CC2 usa 5). 99999 no exterior. NÃO conferido contra a tabela oficial.","FK → CC2","Padrão (não confirmado)"),
("A2_MUN","C",40,"Nome do município.","FK → CC2","Padrão (confirmado)"),
("A2_CEP","C",8,"CEP fictício, sem validação. Vazio no exterior.","Texto","Padrão (não confirmado)"),
("A2_PAIS","C",3,"País (código Bacen, FK para SYA). 105 = Brasil.","FK → SYA","Padrão (não confirmado)"),
("A2_COND","C",3,"Condição de pagamento de compra (FK para SE4). 013–018 são propostas para a SE4 v1.2.","FK → SE4","Padrão (não confirmado)"),
("A2_CONTA","C",20,"Conta contábil do fornecedor (FK para CT1): 210101001 nacionais; 210101002 estrangeiros.","FK → CT1","Padrão (não confirmado)"),
("A2_NATUREZ","C",10,"Natureza financeira do fornecedor (usada nos títulos a pagar). Por categoria; FK para a SED v1.","FK → SED","Padrão (existe; confirmado só pelo título do artigo TOTVS)"),
("A2_BANCO","C",3,"Banco do fornecedor para pagamento. Vazio no exterior.","Código de banco","Padrão (não confirmado)"),
("A2_AGENCIA","C",5,"Agência (fictícia).","Texto","Padrão (não confirmado)"),
("A2_NUMCON","C",15,"Conta corrente (fictícia).","Texto","Padrão (não confirmado)"),
("A2_EMAIL","C",60,"E-mail fictício no domínio reservado .example.","Único","Padrão (não confirmado)"),
("A2_ZDTCAD","D",8,"Data de cadastro do fornecedor. Todos anteriores ao início dos dados do modelo.","Data","Customizado"),
("A2_MSBLQL","C",1,"Registro bloqueado: 1 = sim; 2 = não.","Dominios","Padrão (não confirmado)"),
("A2_ZCATEG","C",4,"Categoria de compra (MP, EMB, UTIL, SERV, IND, REP). Base para análise de compras e contas a pagar.","Dominios","Customizado")]
EX={"Município válido":"Fórmula. Chave UF + código na CC2_ref; 1 se existe. Checagem 3.","Categoria (descrição)":"Fórmula. Descrição da categoria (Premissas).",
"Categoria":"Fórmula. Cópia de A2_ZCATEG para os controles.","Condição (descrição)":"Fórmula. Descrição da condição (SE4_ref).","Conta (descrição)":"Fórmula. Descrição da conta (CT1_ref).",
"País (nome)":"Fórmula. Nome do país (SYA_ref).",
"Ctrl: qtd código + loja":"Controle. Quantas vezes a chave aparece. Esperado: 1. Checagem 1.","Ctrl: CNPJ/CPF":"Controle. 1 se repetido ou com tamanho errado (14 jurídica; 11 física; vazio no exterior). Checagem 2.",
"Ctrl: município e país":"Controle. 1 se UF/município fora da CC2 ou país fora da SYA, ou EX sem país exterior. Checagem 3.",
"Ctrl: fora do domínio":"Controle. Campos fora da aba Dominios. Checagem 4.","Ctrl: atributos vazios":"Controle. Obrigatórios vazios. Checagem 5.",
"Ctrl: conta × origem":"Controle. 1 se a conta não corresponde à origem (EX = estrangeiros). Checagem 6.","Ctrl: condição":"Controle. 1 se A2_COND não existe na SE4_ref. Checagem 7.",
"Ctrl: e-mail":"Controle. 1 se repetido ou fora do domínio fictício. Checagem 8 (no domínio) e 9.","Ctrl: natureza × categoria":"Controle. 1 se A2_NATUREZ difere da natureza padrão da categoria. Checagem 10.",
"Ctrl: vínculo SA3":"Controle. Representantes: 1 se fornecedor não está em A3_FORNECE na SA3 ou CPF difere. Demais: 0. Checagem 11."}
notas={d[0]:d[3] for d in dic}; notas.update(EX)
# ordem final de colunas
cols=[d[0] for d in dic]+list(EX)
cab(wz,1,cols,[8,9,6,40,20,7,15,16,34,18,6,10,22,10,7,8,12,11,7,9,13,36,11,9,9]+[16]*17,notas)
wz.freeze_panes="E2"
# letras: A..Y = 25 campos; Z.. calculados
ix={c:L(i) for i,c in enumerate(cols,1)}
def R(c): return f"${ix[c]}$2:${ix[c]}${last}"
for i,r in enumerate(ROWS,2):
    vals={"B":r["cod"],"C":"01","D":r["nome"],"E":r["nred"],"F":r["tipo"],"G":r["cgc"],"H":r["insc"],"I":r["end"],"J":r["bairro"] or None,"K":r["uf"] if r["tipo"]!="X" else "EX",
          "L":r["cmun"],"M":r["mun"] if r["tipo"]!="X" else "Exterior","N":r["cep"],"O":r["pais"],"P":r["cond"],"Q":r["conta"],"R":r["nat"],"S":r["banco"],"T":r["ag"],"U":r["cta"],
          "V":r["email"],"W":r["ini"],"X":"2","Y":r["cat"]}
    for col,v in vals.items():
        c=wz[f"{col}{i}"]; c.value=v; c.font=AZUL; c.number_format="dd/mm/yyyy" if col=="W" else "@"
    # calculados: Z=Município válido AA=Categoria AB=Cat desc AC=Cond desc AD=Conta desc AE=País nome ...
f=lambda c:ix[c]
for i,r in enumerate(ROWS,2):
    g=lambda k:f"{ix[k]}{i}"
    wz[g("Município válido")]=f'=IF(COUNTIFS(CC2_ref!$D$2:$D${len(cc2)+1},K{i}&L{i})=1,1,0)'
    wz[g("Categoria (descrição)")]=f'=IFERROR(INDEX({PCT("B")},MATCH(Y{i},{PCT("A")},0)),"NÃO ENCONTRADO")'
    wz[g("Categoria")]=f'=Y{i}'
    wz[g("Condição (descrição)")]=f'=IFERROR(INDEX(SE4_ref!$B$2:$B$7,MATCH(P{i},SE4_ref!$A$2:$A$7,0)),"NÃO ENCONTRADO")'
    wz[g("Conta (descrição)")]=f'=IFERROR(INDEX(CT1_ref!$B$2:$B$4,MATCH(Q{i},CT1_ref!$A$2:$A$4,0)),"NÃO ENCONTRADO")'
    wz[g("País (nome)")]=f'=IFERROR(INDEX(SYA_ref!$B$2:$B$4,MATCH(O{i},SYA_ref!$A$2:$A$4,0)),"NÃO ENCONTRADO")'
    wz[g("Ctrl: qtd código + loja")]=f'=COUNTIFS({R("A2_COD")},B{i},{R("A2_LOJA")},C{i})'
    wz[g("Ctrl: CNPJ/CPF")]=(f'=IF(F{i}="X",IF(G{i}="",0,1),IF(OR(COUNTIFS({R("A2_CGC")},G{i})>1,LEN(G{i})<>IF(F{i}="J",14,11),NOT(ISNUMBER(--G{i}))),1,0))')
    wz[g("Ctrl: município e país")]=(f'=IF(F{i}="X",IF(AND(K{i}="EX",L{i}="99999",O{i}<>"105",COUNTIFS(SYA_ref!$A$2:$A$4,O{i})=1),0,1),'
                                     f'IF(AND({g("Município válido")}=1,O{i}="105"),0,1))')
    wz[g("Ctrl: fora do domínio")]="="+"+".join(f'IF(COUNTIFS({DR[k]},{c}{i})=0,1,0)' for k,c in [("A2_TIPO","F"),("A2_MSBLQL","X"),("A2_ZCATEG","Y")])
    wz[g("Ctrl: atributos vazios")]="="+"+".join(f'({c}{i}="")' for c in "BCDEFIKLMPQRVWXY")+f'+IF(F{i}="X",0,(G{i}="")+(H{i}="")+(N{i}="")+(S{i}="")+(J{i}=""))'
    wz[g("Ctrl: conta × origem")]=f'=IF(Q{i}=IF(F{i}="X",Premissas!$B$14,Premissas!$B$13),0,1)'
    wz[g("Ctrl: condição")]=f'=IF(COUNTIFS(SE4_ref!$A$2:$A$7,P{i})=1,0,1)'
    wz[g("Ctrl: e-mail")]=f'=IF(COUNTIFS({R("A2_EMAIL")},V{i})>1,1,IF(RIGHT(V{i},LEN(Premissas!$B$15))=Premissas!$B$15,0,1))'
    wz[g("Ctrl: natureza × categoria")]=f'=IF(R{i}=IFERROR(INDEX({PCT("C")},MATCH(Y{i},{PCT("A")},0)),""),0,1)'
    wz[g("Ctrl: vínculo SA3")]=f'=IF(Y{i}="REP",IF(COUNTIFS(SA3_ref!$E$2:$E${len(sa3)+1},B{i},SA3_ref!$F$2:$F${len(sa3)+1},C{i},SA3_ref!$C$2:$C${len(sa3)+1},G{i})=1,0,1),0)'
    for c in range(26,len(cols)+1): wz.cell(row=i,column=c).font=PRETO
    for c in range(32,len(cols)+1): wz.cell(row=i,column=c).fill=FINA
    for c in range(1,26): wz.cell(row=i,column=c).border=BORDA
for k,col in [("A2_TIPO","F"),("A2_MSBLQL","X"),("A2_ZCATEG","Y")]:
    dv=DataValidation(type="list",formula1="="+DR[k],allow_blank=True); wz.add_data_validation(dv); dv.add(f"{col}2:{col}{last}")
wz.auto_filter.ref=f"A1:{L(len(cols))}{last}"
# fix categoria count in Premissas to the "Categoria" column
cat_col=ix["Categoria"]
for r in range(4,10): wp.cell(row=r,column=5,value=f"=COUNTIFS(SA2!${cat_col}$2:${cat_col}${last},A{r})")
# ---- Dicionario
wdi=wb.create_sheet("Dicionario")
cab(wdi,1,["Campo","Tipo","Tam.","Descrição","Valores / regra","Origem"],[14,6,6,110,18,40],{
 "Campo":"Nome do campo na SA2.","Tipo":"C = caractere; N = numérico; D = data.","Tam.":"Tamanho proposto, NÃO conferido no SX3.","Descrição":"Significado do campo.",
 "Valores / regra":"Valores permitidos ou regra.","Origem":"Padrão do Protheus ou customizado (Z), com status da conferência na documentação oficial TOTVS (Central de Atendimento)."})
for r,row in enumerate(dic,2):
    for c,v in enumerate(row,1): wdi.cell(row=r,column=c,value=v).font=PRETO
wrap(wdi,2,len(dic)+1,4,4)
# ---- Checagens
wk=wb.create_sheet("Checagens")
cab(wk,1,["#","Teste","Resultado","Esperado","Status","Como ler"],[4,62,11,10,12,80],{"#":"Número da checagem.","Teste":"O que é verificado.","Resultado":"Vínculo com a aba SA2: casos que falham.","Esperado":"Valor esperado (entrada).","Status":"OK = igual ao esperado; ERRO = diferente.","Como ler":"O que significa e o que corrigir."})
Z=lambda c:f"SA2!{R(c)}"
chk=[("Chave código + loja única (PK)",f'=COUNTIFS({Z("Ctrl: qtd código + loja")},">1")',"Chave repetida."),
 ("CNPJ/CPF único e com tamanho correto",f'=SUM({Z("Ctrl: CNPJ/CPF")})',"Documento repetido ou mal formatado."),
 ("Município na CC2 e país válido",f'=SUM({Z("Ctrl: município e país")})',"UF + código fora da CC2_ref ou país incoerente."),
 ("Valores dentro dos domínios",f'=SUM({Z("Ctrl: fora do domínio")})',"Valor fora das listas da aba Dominios."),
 ("Atributos obrigatórios preenchidos",f'=SUM({Z("Ctrl: atributos vazios")})',"Campo vazio (exterior dispensa documento, endereço local e banco)."),
 ("Conta contábil conforme origem (nacional/estrangeiro)",f'=SUM({Z("Ctrl: conta × origem")})',"A2_CONTA diferente da conta de Premissas."),
 ("Condição de pagamento existe na SE4",f'=SUM({Z("Ctrl: condição")})',"A2_COND fora da SE4_ref."),
 ("E-mail único",f'=COUNTIFS({Z("Ctrl: e-mail")},1)',"E-mail repetido."),
 ("E-mail no domínio fictício",f'=SUMPRODUCT(--(RIGHT({Z("A2_EMAIL")},LEN(Premissas!$B$15))<>Premissas!$B$15))',"E-mail fora de .example."),
 ("Natureza igual à padrão da categoria",f'=SUM({Z("Ctrl: natureza × categoria")})',"A2_NATUREZ diferente da Premissas."),
 ("Representantes da SA3 batem com a SA2 (código, loja, CPF)",f'=SUM({Z("Ctrl: vínculo SA3")})',"Fornecedor externo da SA3 ausente ou CPF diferente."),
 ("Todas as 6 categorias têm ao menos um fornecedor",'=COUNTIFS(Premissas!$E$4:$E$9,0)',"Categoria sem fornecedor.")]
for r,(t,fm,cm) in enumerate(chk,2):
    wk.cell(row=r,column=1,value=r-1); wk.cell(row=r,column=2,value=t); wk.cell(row=r,column=3,value=fm)
    e=wk.cell(row=r,column=4,value=0); e.font=AZUL
    wk.cell(row=r,column=5,value=f'=IF(C{r}=D{r},"OK","ERRO")'); wk.cell(row=r,column=6,value=cm)
    for c in (1,2,3,5,6): wk.cell(row=r,column=c).font=PRETO
# ---- Decisoes
wdc=wb.create_sheet("Decisoes")
cab(wdc,1,["#","Decisão","Alternativa descartada","Justificativa","Status","Comentário do Dennis"],[6,70,40,70,12,40],{
 "#":"Número da decisão.","Decisão":"O que foi decidido.","Alternativa descartada":"Opção avaliada e não adotada.","Justificativa":"Por que a decisão foi tomada.",
 "Status":"Aprovada (com data) ou Proposta.","Comentário do Dennis":"Observação do revisor; entrada livre."})
DEC=[("SA2 compartilhada entre filiais (A2_FILIAL vazio), mesma regra da SA1","SA2 exclusiva por empresa","D82: um fornecedor atende Matriz, Filial e Subsidiária; evita cadastro duplicado."),
("Chave A2_COD + A2_LOJA; loja 01 em todos nesta versão","Lojas extras (filiais do fornecedor)","Modelo de dados v0.5; lojas adicionais podem entrar se o orçamento de compras pedir."),
("Fornecedores 000001–000004 = representantes externos da SA3 (nome, CPF e código vindos da SA3 v1.1)","Criar representantes novos na SA2","Mantém a FK A3_FORNECE ↔ SA2; comissão paga por título a pagar (D30)."),
("Categoria customizada A2_ZCATEG (MP, EMB, UTIL, SERV, IND, REP), 40 fornecedores","Sem categoria; usar só a natureza","Base para análise de compras, prazo médio de pagamento e capital de giro."),
("A2_CONTA por origem: 210101001 nacionais, 210101002 estrangeiros; 210101003 (intercompany) sem fornecedor na v1","Conta única de fornecedores","Usa o plano da CT1 v1.2; intercompany fica fora, como na SA1."),
("Condições de compra novas na SE4 (a incluir na SE4 v1.2): 013 à vista, 014 15d, 015 28d, 016 30d, 017 30/60, 018 60d (aba SE4_ref)","Criar tabela própria de condições de compra","SE4 é única no Protheus para compra e venda; exige SE4 v1.2 após sua aprovação."),
("A2_NATUREZ por categoria (2.01.01 a 2.05.01), FK para a SED v1 (D116–D124); a SED confirmou que nenhum código da SA2 muda. Sem retenções nem detalhe fiscal na SA2 (D122)","Modelar a SED dentro da SA2; campos fiscais completos","Natureza financeira definida na SED v1; menos detalhe fiscal, pedido do Dennis. A2_NATUREZ NÃO CONFIRMADO na TOTVS além do título do artigo."),
("Fontes TOTVS: só 10 campos conferidos na Central de Atendimento; os demais marcados NÃO CONFIRMADO (TDN indisponível na consulta)","Propor campos sem checar","Regra do Dennis (2026-12-10). Conferir A2_NATUREZ, A2_COND, A2_CONTA, A2_BANCO no TDN antes de aprovar."),
("Dados fictícios: CNPJ/CPF com dígito válido, IE de SP com dígito válido, e-mail @fornecedor.example, endereços e CEP inventados; exterior sem documento","CNPJ aleatório sem dígito","Mesmo critério de D52/D82.")
]
for r,(d,a,j) in enumerate(DEC,2):
    for c,v in enumerate([f"D{98+r-2}",d,a,j,"Aprovada (Dennis, 2026-12-10)",None],1): wdc.cell(row=r,column=c,value=v).font=PRETO
wrap(wdc,2,len(DEC)+1,2,4)
wb.move_sheet("Premissas",offset=0)
order=["LEIAME","SA2","Premissas","Dominios","CT1_ref","SE4_ref","CC2_ref","SYA_ref","SA3_ref","Dicionario","Checagens","Decisoes"]
wb._sheets=[wb[n] for n in order]
wb.save(OUT); print(N,"fornecedores")
