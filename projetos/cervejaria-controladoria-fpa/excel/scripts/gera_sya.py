import sys
from collections import Counter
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
def uso(f,sh,col,desc):
    ws=load_workbook(DIR+f)[sh]; rows=list(ws.iter_rows(values_only=True)); h=list(rows[0]); i=h.index(col)
    return Counter(str(r[i]) for r in rows[1:] if r[i])
sa1=uso("SA1_clientes_v1.1.xlsx","SA1","A1_PAIS",0); sa2=uso("SA2_fornecedores_r1.xlsx","SA2","A2_PAIS",0)
# codigo Bacen, sigla ISO, nome, grupo
P=[("105","BR","Brasil"),("249","US","Estados Unidos"),("607","PT","Portugal"),("087","AR","Argentina"),("845","UY","Uruguai"),
("586","PY","Paraguai"),("023","DE","Alemanha")]
N=len(P); last=N+1
wb=Workbook(); wb.calculation.fullCalcOnLoad=True
ws=wb.active; ws.title="SYA"
H=["YA_FILIAL","YA_CODGI","YA_SIGLA","YA_DESCR","Ctrl: código 3 dígitos","Ctrl: sigla 2 letras","Ctrl: código único","Ctrl: sigla única","Ctrl: descrição única","Uso SA1","Uso SA2","Uso total"]
NT={"YA_FILIAL":"Filial dona do registro. Vazio = cadastro compartilhado (D113). Índice 1 da SYA = YA_FILIAL+YA_CODGI (confirmado na TDN).",
"YA_CODGI":"Código do país com 3 dígitos (tabela de países do Banco Central). É a chave da SYA e o conteúdo de A1_PAIS/A2_PAIS. Chave confirmada na TDN; a lista de códigos Bacen NÃO FOI VERIFICADA online.",
"YA_SIGLA":"Sigla de 2 letras (ISO 3166-1 alfa-2). Campo confirmado na TDN (documento de Tesaka); o padrão ISO é NÃO CONFIRMADO.",
"YA_DESCR":"Nome do país em português. Campo confirmado na TDN (usado em Posicione na SYA).",
"Ctrl: código 3 dígitos":"1 se YA_CODGI não tem exatamente 3 dígitos numéricos.","Ctrl: sigla 2 letras":"1 se YA_SIGLA não tem 2 letras maiúsculas.",
"Ctrl: código único":"1 se o código se repete.","Ctrl: sigla única":"1 se a sigla se repete.","Ctrl: descrição única":"1 se o nome se repete.",
"Uso SA1":"Calculado: clientes que usam o país (aba USO_ref).","Uso SA2":"Calculado: fornecedores que usam o país (aba USO_ref).","Uso total":"Soma SA1 + SA2. Zero = país reservado para exportação futura."}
cab(ws,1,H,[10,11,10,26,12,12,12,12,12,10,10,10],NT)
for i,(c,s,n) in enumerate(P,2):
    for j,v in enumerate(["",c,s,n],1): ws.cell(row=i,column=j,value=v).font=AZUL
    ws.cell(row=i,column=2).number_format="@"
    f={5:f'=IF(AND(LEN(B{i})=3,ISNUMBER(--B{i})),0,1)',6:f'=IF(AND(LEN(C{i})=2,EXACT(C{i},UPPER(C{i}))),0,1)',
       7:f'=IF(COUNTIFS($B$2:$B${last},B{i})>1,1,0)',8:f'=IF(COUNTIFS($C$2:$C${last},C{i})>1,1,0)',9:f'=IF(COUNTIFS($D$2:$D${last},D{i})>1,1,0)',
       10:f'=SUMIFS(USO_ref!$D$2:$D$200,USO_ref!$A$2:$A$200,"SA1",USO_ref!$B$2:$B$200,B{i})',
       11:f'=SUMIFS(USO_ref!$D$2:$D$200,USO_ref!$A$2:$A$200,"SA2",USO_ref!$B$2:$B$200,B{i})',12:f'=J{i}+K{i}'}
    for j,v in f.items(): ws.cell(row=i,column=j,value=v).font=PRETO
ws.freeze_panes="A2"
wu=wb.create_sheet("USO_ref")
cab(wu,1,["Origem","Código do país (como na fonte)","Tabela de origem do uso","Registros"],[10,18,24,10],
{"Origem":"SA1 (clientes) ou SA2 (fornecedores). Aba só para checagem; a relação oficial fica na silver (Etapa 5) e no Power BI (Etapa 6).","Código do país (como na fonte)":"Valor de A1_PAIS/A2_PAIS.","Tabela de origem do uso":"Campo de origem.","Registros":"Quantidade de registros com este país."})
r=2
for o,d,cp in (("SA1",sa1,"A1_PAIS"),("SA2",sa2,"A2_PAIS")):
    for c,q in sorted(d.items()):
        for j,v in enumerate([o,c,cp,q],1): wu.cell(row=r,column=j,value=v).font=AZUL
        wu.cell(row=r,column=2).number_format="@"; r+=1
ul=r-1
wk=wb.create_sheet("Checagens")
cab(wk,1,["#","Teste","Resultado","Esperado","Status","Como ler"],[5,50,12,10,10,60],{"#":"Número.","Teste":"O que é testado.","Resultado":"Valor calculado.","Esperado":"Valor esperado.","Status":"OK, ERRO ou ALERTA.","Como ler":"Como interpretar."})
rg=lambda c:f"SYA!${c}$2:${c}${last}"
T=[("Código com 3 dígitos",f"=SUM({rg('E')})",0,"E","YA_CODGI fora do padrão."),
("Sigla com 2 letras maiúsculas",f"=SUM({rg('F')})",0,"E","YA_SIGLA fora do padrão."),
("Código único",f"=SUM({rg('G')})",0,"E","Chave repetida."),
("Sigla única",f"=SUM({rg('H')})",0,"E","Sigla repetida."),
("Descrição única",f"=SUM({rg('I')})",0,"E","Nome repetido."),
("Brasil cadastrado (105 / BR)",f'=COUNTIFS({rg("B")},"105",{rg("C")},"BR")',1,"E","A SYA precisa ter o Brasil (clientes domésticos)."),
("Países da SA1 cobertos pela SYA",f'=SUMPRODUCT((USO_ref!$A$2:$A${ul}="SA1")*(COUNTIFS({rg("B")},USO_ref!$B$2:$B${ul})=0))',0,"E","País de cliente ausente na SYA."),
("Países da SA2 cobertos pela SYA",f'=SUMPRODUCT((USO_ref!$A$2:$A${ul}="SA2")*(COUNTIFS({rg("B")},USO_ref!$B$2:$B${ul})=0))',0,"E","País de fornecedor ausente na SYA."),
("Clientes cobertos (registros)",f'=SUM({rg("J")})',sum(sa1.values()),"E","Todos os clientes da SA1 têm país na SYA."),
("Fornecedores cobertos (registros)",f'=SUM({rg("K")})',sum(sa2.values()),"E","Todos os fornecedores da SA2 têm país na SYA."),
("Países sem uso",f'=COUNTIFS({rg("L")},0)',0,"E","Todo país cadastrado é usado."),
("Total de países",f"=COUNTA({rg('B')})",N,"E","Linhas da SYA.")]
for i,(t,f,e,k,h) in enumerate(T,2):
    for j,v in enumerate([i-1,t,f,e,f'=IF(C{i}=D{i},"OK","{"ERRO" if k=="E" else "ALERTA"}")',h],1): wk.cell(row=i,column=j,value=v).font=PRETO
wc=wb.create_sheet("Decisoes")
cab(wc,1,["#","Decisão","Alternativa descartada","Justificativa","Status","Comentário do Dennis"],[7,56,36,64,11,30],{"#":"ID.","Decisão":"Proposta.","Alternativa descartada":"Outra opção.","Justificativa":"Motivo.","Status":"Proposta/Aprovada.","Comentário do Dennis":"Espaço para comentário."})
DC=[("D113","SYA compartilhada entre filiais (YA_FILIAL vazio), como SA1/SA2/CC2","SYA por empresa","País é cadastro público. Compartilhamento NÃO CONFIRMADO na TOTVS."),
("D114","Só os 7 países que aparecem na SA1/SA2; só campos nativos (YA_FILIAL, YA_CODGI, YA_SIGLA, YA_DESCR). Novo país de exportação entra quando houver cliente de fato; flags e regiões ficam na silver","Carga ampla de países de exportação; campos Z","Enxuto, no mesmo critério da CC2 (D109)."),
("D115","Código = Bacen de 3 dígitos (105 Brasil), o já usado em A1_PAIS/A2_PAIS; YA_SISEXP não preenchido","Código ISO numérico","Compatível com SA1 v1.1 e SA2 r1. Códigos Bacen e siglas ISO NÃO VERIFICADOS online.")]
for i,x in enumerate(DC,2):
    for j,v in enumerate(list(x)+["Aprovada",None],1): wc.cell(row=i,column=j).value=v; wc.cell(row=i,column=j).font=PRETO; wc.cell(row=i,column=j).alignment=Alignment(wrap_text=True,vertical="top")
wl=wb.create_sheet("LEIAME",0); wl.column_dimensions["A"].width=130
for i,t in enumerate(["SYA — Países | Cervejaria fictícia Lupulária | Etapa 2 — versão v1 (r2 aprovada pelo Dennis em 2026-12-10)",
"Cadastro de países usado por A1_PAIS (SA1) e A2_PAIS (SA2); relevante para o canal 4 (Exportação). Próximo ID livre depois deste arquivo: D116.",
"","Fontes TOTVS consultadas na TDN em 2026-12-10: TSS0076 (pageId 1041772433, tabela SYA, campo YA_SISEXP, rotina EICA100) e resultados de busca da TDN com YA_CODGI (índice 1 YA_FILIAL+YA_CODGI), YA_DESCR e YA_SIGLA. Central de Atendimento TOTVS: link do artigo 360040591674 retornou 404.",
"NÃO VERIFICADO: lista de códigos Bacen e siglas ISO (de memória, não conferida no site do Bacen); tamanhos dos campos; compartilhamento.",
"","Campos (TDN): YA_FILIAL (índice 1 YA_FILIAL+YA_CODGI), YA_CODGI (3 dígitos), YA_SIGLA, YA_DESCR; tamanhos NÃO CONFIRMADOS. YA_SISEXP e rotina EICA100 existem (TSS0076), mas não são usados aqui.","Abas: SYA (dados), USO_ref (só checagem), Checagens, Decisoes (comentário do Dennis na coluna F)."],1):
    wl.cell(row=i,column=1,value=t).font=TIT if i==1 else PRETO; wl.cell(row=i,column=1).alignment=Alignment(wrap_text=True)
wb.save(OUT)
