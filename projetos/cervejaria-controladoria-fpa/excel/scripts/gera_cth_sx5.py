import sys
from collections import Counter
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
DIR="/mnt/project-files/etapa2/"; OUT=sys.argv[1]
F="Arial"; AZUL=Font(name=F,size=10,color="0000FF"); PRETO=Font(name=F,size=10)
CAB=Font(name=F,size=10,bold=True,color="FFFFFF"); FCAB=PatternFill("solid",fgColor="1F3864")
def cab(ws,row,nomes,larg,notas):
    for i,n in enumerate(nomes,1):
        c=ws.cell(row=row,column=i,value=n); c.font,c.fill=CAB,FCAB; c.alignment=Alignment(wrap_text=True,vertical="center")
        ws.column_dimensions[L(i)].width=larg[i-1]; t=notas.get(n); assert t,(ws.title,n)
        cm=Comment(t,"Modelo"); cm.width,cm.height=320,110; c.comment=cm
def col(f,sh,nome):
    ws=load_workbook(DIR+f)[sh]; rows=list(ws.iter_rows(values_only=True)); h=list(rows[0]); i=h.index(nome)
    return [str(r[i]) for r in rows[1:] if r[i] not in (None,"")]
sa1c=Counter(col("SA1_clientes_v1.1.xlsx","SA1","A1_ZCANAL")); sa1s=Counter(col("SA1_clientes_v1.1.xlsx","SA1","A1_ZSEG"))
se4=Counter(col("SE4_condicoes_pagamento_v1.1.xlsx","SE4","E4_ZCANAL")); sa3=Counter(col("SA3_vendedores_v1.1.xlsx","SA3","A3_ZCANAL"))
CANAIS=[("1","Distribuidores"),("2","Bares e restaurantes"),("3","Taproom e e-commerce"),("4","Exportação")]
SEG=[("101","Atacadista regional"),("102","Distribuidor exclusivo"),("203","Bar"),("204","Restaurante"),("205","Casa de eventos"),("306","Taproom"),("307","E-commerce"),("408","Importador")]
def uso(wb,linhas,cabn):
    wu=wb.create_sheet("USO_ref")
    cab(wu,1,["Origem","Campo","Código usado","Registros"],[10,14,14,10],
    {"Origem":"Tabela de origem (SA1, SE4 ou SA3). Aba só para checagem de FK; a relação oficial fica na silver (Etapa 5) e no Power BI (Etapa 6).","Campo":"Campo da tabela de origem que guarda o código.","Código usado":"Valor encontrado no campo.","Registros":"Quantidade de registros com esse valor."})
    r=2
    for o,c,d in linhas:
        for k,q in sorted(d.items()):
            for j,v in enumerate([o,c,k,q],1): wu.cell(row=r,column=j,value=v).font=AZUL
            wu.cell(row=r,column=3).number_format="@"; r+=1
    return r-1
def checks(wb,T):
    wk=wb.create_sheet("Checagens")
    cab(wk,1,["#","Teste","Resultado","Esperado","Status","Como ler"],[5,52,12,10,10,60],{"#":"Número.","Teste":"O que é testado.","Resultado":"Valor calculado por fórmula.","Esperado":"Valor esperado.","Status":"OK ou ERRO.","Como ler":"Como interpretar."})
    for i,(t,f,e,h) in enumerate(T,2):
        for j,v in enumerate([i-1,t,f,e,f'=IF(C{i}=D{i},"OK","ERRO")',h],1): wk.cell(row=i,column=j,value=v).font=PRETO
def decs(wb,D):
    wc=wb.create_sheet("Decisoes")
    cab(wc,1,["#","Decisão","Alternativa descartada","Justificativa","Status","Comentário do Dennis"],[7,56,36,64,11,30],{"#":"ID da decisão.","Decisão":"Proposta.","Alternativa descartada":"Outra opção.","Justificativa":"Motivo.","Status":"Proposta ou Aprovada.","Comentário do Dennis":"Espaço para comentário."})
    for i,x in enumerate(D,2):
        for j,v in enumerate(list(x)+["Aprovada",None],1):
            c=wc.cell(row=i,column=j,value=v); c.font=PRETO; c.alignment=Alignment(wrap_text=True,vertical="top")
def leiame(wb,linhas):
    wl=wb.create_sheet("LEIAME",0); wl.column_dimensions["A"].width=130
    for i,t in enumerate(linhas,1):
        wl.cell(row=i,column=1,value=t).font=Font(name=F,size=13 if i==1 else 10,bold=i==1); wl.cell(row=i,column=1).alignment=Alignment(wrap_text=True)
D=[("D127","CTH compartilhada entre filiais (CTH_FILIAL vazio). Canal é visão do grupo","CTH exclusiva por filial","TDN confirma que a chave é CTH_FILIAL+CTH_CLVL; o modo (compartilhado/exclusivo) é configuração da SX2 e NÃO foi confirmado para a CTH em específico."),
("D128","CTH com 4 classes analíticas planas (1 a 4), só campos nativos CTH_FILIAL, CTH_CLVL, CTH_DESC01, CTH_CLASSE, CTH_BLOQ; sem CTH_NORMAL, sem hierarquia, sem máscara","Classes sintéticas/hierarquia; máscara; CTH_NORMAL","Enxuto. CTH_CLVL tem 9 posições (TDN). Máscara de classe de valor NÃO CONFIRMADA; com 1 dígito não é necessária. Valores de CTH_CLASSE (1 sintética, 2 analítica) NÃO CONFIRMADOS na TDN."),
("D129","Lançamento contábil liga à CTH por CT2_CLVLDB (débito) e CT2_CLVLCR (crédito), não por CT2_CLVL","CT2_CLVL","CONFIRMADO na TDN (CTBA102, ampliação de entidades: ambos com 9 posições). O campo CT2_CLVL não aparece. Corrige a premissa anterior."),
("D130","Segmentos = os 8 já usados na SA1 v1.1, com a mesma chave de 3 posições (1ª = canal; 2ª e 3ª = sequência geral 01 a 08). Nenhum segmento sem cliente","Criar segmentos novos","Sem divergência com a SA1. O canal do segmento é derivado na silver como LEFT(X5_CHAVE,1); não vira campo."),
("D131","Código da tabela SX5 mantido como \"SG\", provisório","Trocar já","TDN confirma X5_FILIAL, X5_TABELA, X5_CHAVE e que o modo é definido na SX2. Se \"SG\" já é tabela padrão TOTVS NÃO foi possível confirmar; conferir no SX5 do ambiente real antes de implantar. Só 1 constante a trocar.")]
# ---------- CTH
wb=Workbook(); wb.calculation.fullCalcOnLoad=True; ws=wb.active; ws.title="CTH"
H=["CTH_FILIAL","CTH_CLVL","CTH_DESC01","CTH_CLASSE","CTH_BLOQ","Ctrl: código 1 dígito","Ctrl: código único","Ctrl: descrição única","Uso SA1","Uso SE4","Uso SA3","Uso total"]
NT={"CTH_FILIAL":"Filial dona do registro. Vazio = classe compartilhada (D127). Faz parte da chave CTH_FILIAL+CTH_CLVL (confirmado na TDN).",
"CTH_CLVL":"Código da classe de valor = canal de venda (1 a 4). Campo de 9 posições (TDN); aqui só 1 é usado. É gravado em CT2_CLVLDB/CT2_CLVLCR, e nos campos A1_ZCANAL, E4_ZCANAL e A3_ZCANAL.",
"CTH_DESC01":"Descrição da classe de valor na moeda 1 (campo confirmado na TDN).",
"CTH_CLASSE":"Classe: 2 = analítica (recebe lançamento). Campo confirmado na TDN; o significado dos valores 1 e 2 NÃO foi confirmado.",
"CTH_BLOQ":"Bloqueio: 2 = ativa, 1 = bloqueada (valores confirmados na TDN, rotina CTBA180). Classe bloqueada não recebe lançamento.",
"Ctrl: código 1 dígito":"1 se CTH_CLVL não é um único dígito numérico.","Ctrl: código único":"1 se o código se repete.","Ctrl: descrição única":"1 se a descrição se repete.",
"Uso SA1":"Calculado: clientes no canal (USO_ref).","Uso SE4":"Calculado: condições de pagamento no canal.","Uso SA3":"Calculado: vendedores no canal.","Uso total":"Soma dos usos. Zero = canal sem uso."}
cab(ws,1,H,[10,10,26,11,10,12,12,12,10,10,10,10],NT)
n=len(CANAIS); last=n+1; ul=None
ulast=uso(wb,[("SA1","A1_ZCANAL",sa1c),("SE4","E4_ZCANAL",se4),("SA3","A3_ZCANAL",sa3)],None)
for i,(c,d) in enumerate(CANAIS,2):
    for j,v in enumerate(["",c,d,"2","2"],1):
        x=ws.cell(row=i,column=j,value=v); x.font=AZUL; x.number_format="@"
    U=lambda o:f'=SUMIFS(USO_ref!$D$2:$D${ulast},USO_ref!$A$2:$A${ulast},"{o}",USO_ref!$C$2:$C${ulast},B{i})'
    f={6:f'=IF(AND(LEN(B{i})=1,ISNUMBER(--B{i})),0,1)',7:f'=IF(COUNTIFS($B$2:$B${last},B{i})>1,1,0)',8:f'=IF(COUNTIFS($C$2:$C${last},C{i})>1,1,0)',9:U("SA1"),10:U("SE4"),11:U("SA3"),12:f'=I{i}+J{i}+K{i}'}
    for j,v in f.items(): ws.cell(row=i,column=j,value=v).font=PRETO
ws.freeze_panes="A2"
R=lambda c:f"CTH!${c}$2:${c}${last}"
U_=lambda o:f'=SUMPRODUCT((USO_ref!$A$2:$A${ulast}="{o}")*(COUNTIFS({R("B")},USO_ref!$C$2:$C${ulast})=0)*USO_ref!$D$2:$D${ulast})'
checks(wb,[("Código com 1 dígito",f"=SUM({R('F')})",0,"CTH_CLVL fora do padrão."),("Código único",f"=SUM({R('G')})",0,"Chave repetida."),("Descrição única",f"=SUM({R('H')})",0,"Nome repetido."),
("Clientes (SA1) com canal inexistente na CTH",U_("SA1"),0,"FK A1_ZCANAL."),("Condições (SE4) com canal inexistente na CTH",U_("SE4"),0,"FK E4_ZCANAL."),("Vendedores (SA3) com canal inexistente na CTH",U_("SA3"),0,"FK A3_ZCANAL."),
("Clientes cobertos (registros)",f'=SUM({R("I")})',sum(sa1c.values()),"Todo cliente tem canal."),("Canais sem uso",f'=COUNTIFS({R("L")},0)',0,"Todo canal é usado."),("Total de classes",f"=COUNTA({R('B')})",n,"Linhas da CTH.")])
decs(wb,[x for x in D if x[0] in("D127","D128","D129")])
leiame(wb,["CTH — Classes de valor (canal de venda) | Lupulária | Etapa 2 — v1 (r1 aprovada pelo Dennis em 2026-12-10)",
"Tabela nativa Protheus CTH (rotina CTBA060, SIGACTB). Cada classe = um canal. Premissas D93–D97.","",
"CONFIRMADO na TDN (2026-12-10): tabela CTH, índice CTH_FILIAL+CTH_CLVL; campos CTH_DESC01, CTH_CLASSE, CTH_BLOQ; CTH_CLVL com 9 posições; lançamento usa CT2_CLVLDB e CT2_CLVLCR (não CT2_CLVL).",
"NÃO CONFIRMADO: máscara da CTH; se é compartilhada ou exclusiva; valores de CTH_CLASSE. A URL direta CTBA050 da TDN retornou 404; consulta feita pela busca da TDN.",
"Abas USO_ref são só checagem de FK. Relação oficial na silver (Etapa 5, dim_canal) e Power BI (Etapa 6). Decisões D127 a D129 aguardam aprovação."])
wb.save(OUT+"CTH_classes_valor_r1.xlsx")
# ---------- SX5
wb=Workbook(); wb.calculation.fullCalcOnLoad=True; ws=wb.active; ws.title="SX5"
TAB="SG"
H=["X5_FILIAL","X5_TABELA","X5_CHAVE","X5_DESCRI","Ctrl: tabela correta","Ctrl: chave 3 dígitos","Ctrl: chave única","Ctrl: canal existe na CTH","Uso SA1"]
NT={"X5_FILIAL":"Filial dona do registro. Vazio = compartilhada (campo confirmado na TDN; o modo é definido na SX2).",
"X5_TABELA":"Código da tabela genérica. Aqui \"SG\" (segmento), PROVISÓRIO: não foi possível confirmar se SG já é tabela padrão TOTVS (D131).",
"X5_CHAVE":"Código do segmento, 3 posições: a 1ª é o canal (CTH_CLVL), a 2ª e 3ª são sequência geral. Gravado em A1_ZSEG.",
"X5_DESCRI":"Descrição do segmento (campo confirmado na TDN).",
"Ctrl: tabela correta":"1 se X5_TABELA difere do código da tabela de segmentos definido na aba Checagens.","Ctrl: chave 3 dígitos":"1 se a chave não tem 3 dígitos numéricos.","Ctrl: chave única":"1 se a chave se repete.",
"Ctrl: canal existe na CTH":"1 se o 1º dígito da chave não existe em CTH_CLVL (aba CTH_ref).","Uso SA1":"Calculado: clientes no segmento (USO_ref)."}
cab(ws,1,H,[10,11,11,26,12,12,12,14,10],NT)
n=len(SEG); last=n+1
ulast=uso(wb,[("SA1","A1_ZSEG",sa1s)],None)
wr=wb.create_sheet("CTH_ref")
cab(wr,1,["CTH_CLVL","CTH_DESC01"],[10,26],{"CTH_CLVL":"Cópia do código de canal da CTH r1, só para checagem de FK.","CTH_DESC01":"Descrição do canal."})
for i,(c,d) in enumerate(CANAIS,2):
    wr.cell(row=i,column=1,value=c).number_format="@"; wr.cell(row=i,column=2,value=d)
    for j in (1,2): wr.cell(row=i,column=j).font=AZUL
for i,(c,d) in enumerate(SEG,2):
    for j,v in enumerate(["",TAB,c,d],1):
        x=ws.cell(row=i,column=j,value=v); x.font=AZUL; x.number_format="@"
    f={5:f'=IF(B{i}=Checagens!$C$12,0,1)',6:f'=IF(AND(LEN(C{i})=3,ISNUMBER(--C{i})),0,1)',7:f'=IF(COUNTIFS($C$2:$C${last},C{i})>1,1,0)',8:f'=IF(COUNTIFS(CTH_ref!$A$2:$A$5,LEFT(C{i},1))=1,0,1)',
       9:f'=SUMIFS(USO_ref!$D$2:$D${ulast},USO_ref!$C$2:$C${ulast},C{i})'}
    for j,v in f.items(): ws.cell(row=i,column=j,value=v).font=PRETO
ws.freeze_panes="A2"
R=lambda c:f"SX5!${c}$2:${c}${last}"
T=[("Tabela correta",f"=SUM({R('E')})",0,"X5_TABELA diferente do código definido."),("Chave com 3 dígitos",f"=SUM({R('F')})",0,"Chave fora do padrão."),("Chave única",f"=SUM({R('G')})",0,"Chave repetida."),
("Canal do segmento existe na CTH",f"=SUM({R('H')})",0,"1º dígito sem canal."),
("Clientes (SA1) com segmento inexistente na SX5",f'=SUMPRODUCT((COUNTIFS({R("C")},USO_ref!$C$2:$C${ulast})=0)*USO_ref!$D$2:$D${ulast})',0,"FK A1_ZSEG."),
("Clientes cobertos (registros)",f'=SUM({R("I")})',sum(sa1s.values()),"Todo cliente tem segmento."),
("Cliente com segmento de canal diferente do seu canal",f'=SUMPRODUCT((SA1_canalseg!$C$2:$C$30<>"")*(LEFT(SA1_canalseg!$B$2:$B$30,1)<>SA1_canalseg!$A$2:$A$30))',0,"A1_ZCANAL deve ser o 1º dígito de A1_ZSEG."),
("Segmentos sem cliente",f'=COUNTIFS({R("I")},0)',0,"Nenhum segmento sem cliente."),("Total de segmentos",f"=COUNTA({R('C')})",n,"Linhas da SX5."),("Código da tabela de segmentos (constante)",None,TAB,"Constante D131; mude aqui se \"SG\" for trocado.")]
# aba canal x segmento por combinação (SA1)
wcs=wb.create_sheet("SA1_canalseg")
cab(wcs,1,["A1_ZCANAL","A1_ZSEG","Registros"],[12,12,10],{"A1_ZCANAL":"Canal do cliente (SA1 v1.1). Aba só para checagem de FK.","A1_ZSEG":"Segmento do cliente.","Registros":"Clientes com a combinação."})
comb=Counter(zip(col("SA1_clientes_v1.1.xlsx","SA1","A1_ZCANAL"),col("SA1_clientes_v1.1.xlsx","SA1","A1_ZSEG")))
for i,((a,b),q) in enumerate(sorted(comb.items()),2):
    for j,v in enumerate([a,b,q],1): x=wcs.cell(row=i,column=j,value=v); x.font=AZUL; x.number_format="@" if j<3 else "General"
checks(wb,[t for t in T if t[1]])
wk=wb["Checagens"]; wk.cell(row=12,column=1,value=11).font=PRETO
wk.cell(row=12,column=2,value="Código da tabela de segmentos (constante)").font=PRETO; wk.cell(row=12,column=3,value=TAB).font=AZUL; wk.cell(row=12,column=6,value="Constante D131; troque aqui se \"SG\" mudar.").font=PRETO
wk.cell(row=13,column=1,value="").font=PRETO
decs(wb,[x for x in D if x[0] in("D130","D131")])
leiame(wb,["SX5 — Segmentos de cliente (tabela genérica) | Lupulária | Etapa 2 — v1 (r1 aprovada pelo Dennis em 2026-12-10)",
"Tabela genérica SX5, código provisório SG. Chave de 3 posições: 1ª = canal (CTH), 2ª e 3ª = sequência. Premissas D93–D97.","",
"CONFIRMADO na TDN (2026-12-10): SX5 guarda cadastros simples código/valor; campos X5_FILIAL, X5_TABELA, X5_CHAVE, X5_DESCRI; modo compartilhado/exclusivo definido na SX2.",
"NÃO CONFIRMADO: se o código SG já é usado pela TOTVS; se a SX5 do ambiente é compartilhada. Os 8 segmentos vêm da SA1 v1.1 (sem segmento sem cliente).",
"Abas CTH_ref, USO_ref e SA1_canalseg são só checagem de FK. Relação oficial na silver (dim_segmento, canal = LEFT(X5_CHAVE,1)) e Power BI. Decisões D130 e D131 aprovadas em 2026-12-10."])
wb.save(OUT+"SX5_segmentos_r1.xlsx")
