import sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
DIR="/mnt/project-files/etapa2/"; OUT=sys.argv[1]
F="Arial"; AZUL=Font(name=F,size=10,color="0000FF"); PRETO=Font(name=F,size=10); NEG=Font(name=F,size=10,bold=True)
TIT=Font(name=F,size=13,bold=True); CAB=Font(name=F,size=10,bold=True,color="FFFFFF"); FCAB=PatternFill("solid",fgColor="1F3864")
def cab(ws,row,nomes,larg,notas):
    for i,n in enumerate(nomes,1):
        c=ws.cell(row=row,column=i,value=n); c.font,c.fill=CAB,FCAB; c.alignment=Alignment(wrap_text=True,vertical="center")
        ws.column_dimensions[L(i)].width=larg[i-1]; t=notas.get(n); assert t,(ws.title,n)
        cm=Comment(t,"Modelo"); cm.width,cm.height=320,110; c.comment=cm
# --- fontes
src=load_workbook(DIR+"SA1_clientes_v1.1.xlsx")
cc2=[r[:4] for r in src["CC2_ref"].iter_rows(min_row=2,values_only=True)]
reg={r[0]:r[1] for r in src["Premissas"].iter_rows(min_row=24,max_row=29,values_only=True)}
def col(ws,h): return [c.value for c in ws[1]].index(h)
def uso(f,sh,e,c,m,hdr=1):
    ws=load_workbook(DIR+f)[sh]; rows=list(ws.iter_rows(values_only=True))
    if hdr==1: h=list(rows[0]); data=rows[1:]
    ie,ic,im=h.index(e),h.index(c),h.index(m); d={}
    for r in data:
        if r[ic] and r[ie]: d[(r[ie],str(r[ic]))]=d.get((r[ie],str(r[ic])),(r[im],0)); d[(r[ie],str(r[ic]))]=(r[im],d[(r[ie],str(r[ic]))][1]+1)
    return d
U=[("SA1",uso("SA1_clientes_v1.1.xlsx","SA1","A1_EST","A1_COD_MUN","A1_MUN")),
   ("SA2",uso("SA2_fornecedores_r1.xlsx","SA2","A2_EST","A2_COD_MUN","A2_MUN")),
   ("SM0",uso("SM0_empresas_filiais_v1.xlsx","SM0","M0_ESTENT","M0_CODMUN","M0_CIDENT"))]
UFC={"SP":"35","RJ":"33","MG":"31","ES":"32","PR":"41","RS":"43","SC":"42","DF":"53","GO":"52","BA":"29","PE":"26","CE":"23","EX":"99"}
wb=Workbook(); wb.calculation.fullCalcOnLoad=True
# --- CC2
ws=wb.active; ws.title="CC2"; N=len(cc2); last=N+1
H=["CC2_FILIAL","CC2_EST","CC2_CODMUN","CC2_MUN","IBGE derivado (controle)","CC2_ZREGIAO","Região (nome)","Chave UF + município","Ctrl: chave única","Ctrl: código 5 dígitos","Ctrl: UF com código IBGE","Ctrl: dígito verificador IBGE","Ctrl: região válida","Ctrl: UF no domínio","Uso (SA1+SA2+SM0)"]
NT={"CC2_FILIAL":"Filial dona do registro. Vazio = cadastro compartilhado por todas as filiais (D107). Compartilhamento NÃO CONFIRMADO na TOTVS.",
"CC2_EST":"Sigla da UF (padrão Protheus; mesma do A1_EST/A2_EST). EX = exterior. Parte 1 da chave (índice 1: CC2_FILIAL+CC2_EST+CC2_CODMUN, confirmado na TDN).",
"CC2_CODMUN":"Código do município com 5 dígitos: a parte municipal do código IBGE, sem os 2 dígitos da UF (D108). Tamanho 5 confirmado na TDN (A1_COD_MUN); regra IBGE NÃO CONFIRMADA no Brasil.",
"CC2_MUN":"Nome do município (índice 2: CC2_FILIAL+CC2_MUN, confirmado na TDN).",
"IBGE derivado (controle)":"Calculado, NÃO é campo da CC2: código IBGE de 7 dígitos (código IBGE da UF + CC2_CODMUN). Serve só para validar o dígito verificador e cruzar com SA1/SA2/SM0; o enriquecimento oficial fica na silver do Databricks (D108/D109).",
"CC2_ZREGIAO":"Campo customizado: região comercial (1–6), FK para a tabela de regiões ZRG (D23/D111).",
"Região (nome)":"Calculado: nome da região, buscado em Premissas.","Chave UF + município":"Calculado: CC2_EST & CC2_CODMUN, usado nos cruzamentos.",
"Ctrl: chave única":"1 se a chave UF + código se repete.","Ctrl: código 5 dígitos":"1 se CC2_CODMUN não tem 5 dígitos numéricos.",
"Ctrl: UF com código IBGE":"1 se a UF não tem código IBGE em Premissas (IBGE derivado = ?).",
"Ctrl: dígito verificador IBGE":"1 se o 7º dígito do IBGE não bate com o cálculo (pesos 1-2-1-2-1-2 sobre os 6 primeiros). Exterior fica fora.",
"Ctrl: região válida":"1 se CC2_ZREGIAO não existe em Premissas.","Ctrl: UF no domínio":"1 se CC2_EST não está na lista de UFs de Premissas.",
"Uso (SA1+SA2+SM0)":"Calculado: quantos registros de clientes, fornecedores e filiais usam este município (aba USO_ref). Zero = município sem uso."}
cab(ws,1,H,[10,9,12,26,12,12,28,14,10,10,12,12,10,10,12],NT)
for i,(e,c,m,z) in enumerate(cc2,2):
    cm=c[2:] if e!="EX" else c
    vals=["",e,cm,m,None,z]
    for j,v in enumerate(vals,1):
        if j==5: continue
        x=ws.cell(row=i,column=j,value=v); x.font=AZUL
    f={5:f'=IF(B{i}="EX",C{i},IFERROR(INDEX(Premissas!$B$4:$B$16,MATCH(B{i},Premissas!$A$4:$A$16,0))&C{i},"?"))',
       7:f'=IFERROR(INDEX(Premissas!$B$21:$B$26,MATCH(F{i},Premissas!$A$21:$A$26,0)),"NÃO ENCONTRADO")',
       8:f'=B{i}&C{i}',
       9:f'=IF(COUNTIFS($H$2:$H${last},H{i})>1,1,0)',
       10:f'=IF(AND(LEN(C{i})=5,ISNUMBER(--C{i})),0,1)',
       11:f'=IF(E{i}="?",1,0)',
       12:f'=IF(OR(B{i}="EX",E{i}="?"),0,IF(AND(LEN(E{i})=7,ISNUMBER(--E{i})),IF(VALUE(RIGHT(E{i},1))=MOD(10-MOD(SUMPRODUCT(--MID(E{i},{{1,2,3,4,5,6}},1),{{1,2,1,2,1,2}})-9*SUMPRODUCT(--(--MID(E{i},{{2,4,6}},1)>=5)),10),10),0,1),1))',
       13:f'=IF(COUNTIFS(Premissas!$A$21:$A$26,F{i})=1,0,1)',
       14:f'=IF(COUNTIFS(Premissas!$A$4:$A$16,B{i})=1,0,1)',
       15:f'=COUNTIFS(USO_ref!$B$2:$B$200,B{i},USO_ref!$C$2:$C$200,E{i})'}
    for j,v in f.items(): ws.cell(row=i,column=j,value=v).font=PRETO
ws.freeze_panes="A2"
# --- Premissas
wp=wb.create_sheet("Premissas"); wp["A1"]="Premissas da CC2"; wp["A1"].font=TIT
wp["A3"]="UF"; wp["B3"]="Código IBGE da UF"; wp["C3"]="Observação"
for c in "ABC": wp[c+"3"].font=NEG
for i,(u,k) in enumerate(UFC.items(),4):
    wp.cell(row=i,column=1,value=u).font=AZUL; wp.cell(row=i,column=2,value=k).font=AZUL
    wp.cell(row=i,column=3,value="Exterior (convenção do projeto, D112)" if u=="EX" else "Código oficial IBGE da UF (NÃO VERIFICADO online; conferido contra a tabela DTB de memória)").font=PRETO
wp["A19"]="Regiões comerciais (ZRG, D23)"; wp["A19"].font=NEG
wp["A20"]="ZRG_CODIGO"; wp["B20"]="Região"; wp["C20"]="Municípios"
for c in "ABC": wp[c+"20"].font=NEG
for i,(k,v) in enumerate(reg.items(),21):
    wp.cell(row=i,column=1,value=k).font=AZUL; wp.cell(row=i,column=2,value=v).font=AZUL
    wp.cell(row=i,column=3,value=f"=COUNTIFS(CC2!$F$2:$F${last},A{i})").font=PRETO
wp.column_dimensions["A"].width=14; wp.column_dimensions["B"].width=34; wp.column_dimensions["C"].width=60
for a,t in {"A3":"Sigla da UF.","B3":"Código IBGE de 2 dígitos da UF, prefixo do código IBGE do município.","C3":"Origem e grau de confirmação.","A20":"Código da região (FK de CC2_ZREGIAO).","B20":"Nome da região.","C20":"Quantidade de municípios na região (calculado)."}.items():
    wp[a].comment=Comment(t,"Modelo")
# --- USO_ref
wu=wb.create_sheet("USO_ref")
cab(wu,1,["Origem","UF","Código IBGE (como na fonte)","Município (como na fonte)","Registros"],[10,8,22,28,10],
 {"Origem":"Tabela que usa o município (SA1, SA2 ou SM0). Aba só para checagem; a relação oficial fica na silver/Power BI.","UF":"UF informada na origem.","Código IBGE (como na fonte)":"Código do município como gravado na origem (7 dígitos nas versões atuais; ver D108).","Município (como na fonte)":"Nome gravado na origem.","Registros":"Quantidade de registros da origem com este município."})
r=2
for o,d in U:
    for (e,c),(m,q) in sorted(d.items()):
        for j,v in enumerate([o,e,c,m,q],1): wu.cell(row=r,column=j,value=v).font=AZUL
        r+=1
ul=r-1
# --- Dicionario
wd=wb.create_sheet("Dicionario")
cab(wd,1,["Campo","Tipo","Tam.","Descrição","Valores / regra","Origem"],[14,7,6,60,36,36],
 {"Campo":"Nome do campo.","Tipo":"C = caractere.","Tam.":"Tamanho.","Descrição":"Para que serve.","Valores / regra":"Regra de preenchimento.","Origem":"Grau de confirmação na documentação oficial."})
D=[("CC2_FILIAL","C",2,"Filial dona do registro; vazio = compartilhada (D107).","Vazio","Não confirmado"),
("CC2_EST","C",2,"UF do município (parte 1 da chave).","12 UFs + EX","Confirmado (TDN: índice CC2_FILIAL+CC2_EST+CC2_CODMUN; ExistCpo na SA1/SA2)"),
("CC2_CODMUN","C",5,"Código do município (parte 2 da chave).","5 dígitos; IBGE sem os 2 dígitos da UF","Tamanho confirmado (TDN, A1_COD_MUN tam. 05, boletim da localização Colômbia); regra IBGE NÃO CONFIRMADA"),
("CC2_MUN","C",60,"Nome do município.","Texto com acento","Campo e índice 2 confirmados (TDN); tamanho NÃO CONFIRMADO"),
("CC2_ZREGIAO","C",1,"Região comercial 1–6 (customizado).","FK ZRG","Customizado (D111)")]
for i,x in enumerate(D,2):
    for j,v in enumerate(x,1): wd.cell(row=i,column=j,value=v).font=PRETO
# --- Checagens
wk=wb.create_sheet("Checagens")
cab(wk,1,["#","Teste","Resultado","Esperado","Status","Como ler"],[5,46,12,10,10,60],{"#":"Número.","Teste":"O que é testado.","Resultado":"Valor calculado.","Esperado":"Valor esperado.","Status":"OK, ERRO ou ALERTA.","Como ler":"Como interpretar."})
def rg(c): return f"CC2!${c}$2:${c}${last}"
Q=lambda o: f'COUNTIFS(USO_ref!$A$2:$A${ul},"{o}")-SUMPRODUCT((USO_ref!$A$2:$A${ul}="{o}")*(COUNTIFS(CC2!$B$2:$B${last},USO_ref!$B$2:$B${ul},CC2!$E$2:$E${last},USO_ref!$C$2:$C${ul})>0))'
T=[("Chave UF + código única",f"=SUM({rg('I')})",0,"E","Chave repetida."),
("Código com 5 dígitos",f"=SUM({rg('J')})",0,"E","CC2_CODMUN fora do padrão."),
("UF com código IBGE",f"=SUM({rg('K')})",0,"E","UF sem código IBGE em Premissas."),
("Dígito verificador IBGE",f"=SUM({rg('L')})",0,"E","Código IBGE inválido (erro de digitação)."),
("Região válida",f"=SUM({rg('M')})",0,"E","Região fora de Premissas."),
("UF no domínio",f"=SUM({rg('N')})",0,"E","UF fora da lista."),
("Municípios da SA1 cobertos pela CC2","="+Q("SA1"),0,"E","Município de cliente ausente na CC2."),
("Municípios da SA2 cobertos pela CC2","="+Q("SA2"),0,"E","Município de fornecedor ausente na CC2."),
("Municípios da SM0 cobertos pela CC2","="+Q("SM0"),0,"E","Município de filial ausente na CC2."),
("Municípios sem uso",f'=COUNTIFS({rg("O")},0)',0,"A","Cadastro sem uso: pode ser reserva de crescimento."),
("Total de municípios",f"=COUNTA({rg('C')})",N,"E","Linhas da CC2.")]
for i,(t,f,e,k,h) in enumerate(T,2):
    for j,v in enumerate([i-1,t,f,e,(f'=IF(C{i}=D{i},"OK","{"ERRO" if k=="E" else "ALERTA"}")'),h],1): wk.cell(row=i,column=j,value=v).font=PRETO
# --- Decisoes
wc=wb.create_sheet("Decisoes")
cab(wc,1,["#","Decisão","Alternativa descartada","Justificativa","Status","Comentário do Dennis"],[7,56,36,64,11,30],{"#":"ID.","Decisão":"Proposta.","Alternativa descartada":"Outra opção.","Justificativa":"Motivo.","Status":"Proposta/Aprovada.","Comentário do Dennis":"Espaço para comentário."})
DC=[("D107","CC2 compartilhada entre filiais (CC2_FILIAL vazio), como SA1/SA2","CC2 por empresa","Município é cadastro público, igual para as 3 filiais. Compartilhamento NÃO CONFIRMADO na TOTVS."),
("D108","RESOLVIDA — enriquecimento na silver: CC2_CODMUN com 5 dígitos (IBGE sem a UF); chave CC2_EST + CC2_CODMUN. SA1 v1.1 e SA2 r1 mantêm 7 dígitos em A1/A2_COD_MUN; a silver padroniza o código (RIGHT 5 para a chave, 7 para o IBGE)","SA1 v1.2 / SA2 r2 só por causa do IBGE","TDN: A1_COD_MUN/A2_COD_MUN têm tamanho 05 e validam por ExistCpo('CC2',EST+COD_MUN). Ressalva: boletim é da localização Colômbia; a regra 'IBGE sem UF' no Brasil é NÃO CONFIRMADA."),
("D109","Enriquecimento IBGE de 7 dígitos feito na modelagem silver do Databricks (UF IBGE + CC2_CODMUN); a CC2 fica só com campos nativos mais CC2_ZREGIAO","Campo customizado CC2_ZIBGE na CC2","Decisão do Dennis em 2026-12-10: ajuste analítico pertence à silver (Etapa 5), não ao cadastro do ERP."),
("D110","Escopo: os 42 municípios usados em SA1/SA2/SM0 + Exterior (43 linhas)","Carga completa de 5.570 municípios","Portfólio fictício; a carga completa entra se for aplicado a dados reais."),
("D111","CC2_ZREGIAO guarda a região (1–6) no município; ZRG segue como tabela de regiões a construir","Região só na SA1","A região é atributo do município; evita inconsistência entre clientes."),
("D112","Exterior = UF EX, código 99999","Cadastrar países na CC2","Convenção já usada na SA1/SA2; países ficam na SYA. NÃO CONFIRMADO na TOTVS.")]
for i,x in enumerate(DC,2):
    for j,v in enumerate(list(x)+["Aprovada",None],1): wc.cell(row=i,column=j,value=v).font=PRETO
    for j in range(1,7): wc.cell(row=i,column=j).alignment=Alignment(wrap_text=True,vertical="top")
# --- LEIAME
wl=wb.create_sheet("LEIAME",0); wl.column_dimensions["A"].width=130
for i,t in enumerate(["CC2 — Municípios | Cervejaria fictícia Lupulária | Etapa 2 — versão v1 (aprovada pelo Dennis em 2026-12-10)",
"Versão v1 (r2 aprovada): CC2_ZIBGE removido; IBGE de 7 dígitos fica na silver (D108/D109). Dígito verificador do IBGE derivado validado por fórmula. NÃO VERIFICADOS contra a tabela oficial do IBGE (acesso bloqueado nesta sessão).",
"","Fonte TOTVS consultada (TDN, boletim 118756 'Cadastro de Municípios', localização Colômbia): índices da CC2 (EST+CODMUN, MUN, CODMUN), rotina FISA010, A1/A2_COD_MUN tamanho 05, validação ExistCpo. O restante é NÃO CONFIRMADO.",
"","Abas: CC2 (dados), Premissas (UFs e regiões), USO_ref (só checagem), Dicionario, Checagens, Decisoes (D107–D112, coluna F para seu comentário)."],1):
    wl.cell(row=i,column=1,value=t).font=TIT if i==1 else PRETO; wl.cell(row=i,column=1).alignment=Alignment(wrap_text=True)
wb.save(OUT); print(N)
