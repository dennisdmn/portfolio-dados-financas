# Aplica D138 (ZRG extinta): CC2 v1 -> v1.1 e SA1 v1.1 -> v1.2. Só texto; fórmulas intactas.
import openpyxl, copy, sys
from openpyxl.comments import Comment
D="/mnt/project-files/etapa2/"
OUT="/home/claude/work/"
D138=("ZRG extinta: nunca será construída. A região comercial (1–6) fica como domínio de CC2_ZREGIAO na aba Premissas da CC2; a dimensão de região é derivada na silver (Etapa 5). A1_ZREG segue derivada do município. Referências à ZRG nos modelos (SYA/Exterior, ZDR) passam a usar esse domínio. A SM0 v1 ainda cita ZRG em decisão histórica (texto a corrigir na próxima revisão da SM0)",
"Tabela ZRG de 6 linhas","A região só tem código e nome; tabela própria não acrescenta atributo. Menos uma dimensão para manter (régua: o que o projeto realmente usa).","Aprovada (Dennis, 2026-12-10; D138)")
def rep(ws,old,new,comment=False):
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and not c.value.startswith("=") and old in c.value: c.value=c.value.replace(old,new)
def setc(c,text):
    c.comment=Comment(text,"Claude",width=300,height=110)
def add_row(ws,vals):
    g=ws.max_row+1
    for col in range(1,7):
        d=ws.cell(g,col); d._style=copy.copy(ws.cell(g-1,col)._style); d.value=vals[col-1] if col<=len(vals) else None
    ws.row_dimensions[g].height=ws.row_dimensions[g-1].height
# ---- CC2
wb=openpyxl.load_workbook(D+"CC2_municipios_v1.xlsx")
setc(wb["CC2"]["F1"],"Campo customizado: região comercial (1–6). Valores válidos na aba Premissas (domínio; ZRG extinta, D138).")
p=wb["Premissas"]; p["A19"]="Regiões comerciais (domínio de CC2_ZREGIAO, D138)"; p["A20"]="CC2_ZREGIAO"
setc(p["A20"],"Código da região (valor válido de CC2_ZREGIAO).")
rep(wb["Dicionario"],"FK ZRG","Domínio (Premissas)")
dc=wb["Decisoes"]
for r in range(2,dc.max_row+1):
    if dc.cell(r,1).value=="D111":
        dc.cell(r,2).value="CC2_ZREGIAO guarda a região (1–6) no município; os valores válidos ficam na aba Premissas (ZRG extinta, D138)"
add_row(dc,["D138"]+list(D138))
l=wb["LEIAME"]
l["A1"]="CC2 — Municípios | Cervejaria fictícia Lupulária | Etapa 2 — versão v1.1 (aguarda aprovação do Dennis)"
l["A2"]=l["A2"].value+" v1.1 (2026-12-10): ZRG extinta (D138); região vira domínio na Premissas."
rep(l,"(D107–D112, coluna F","(D107–D112 e D138, coluna F")
wb.save(OUT+"CC2_municipios_v1.1.xlsx")
# ---- SA1
wb=openpyxl.load_workbook(D+"SA1_clientes_v1.1.xlsx")
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            if c.comment and "ZRG" in c.comment.text:
                t=c.comment.text.replace("FK para ZRG, proposta em Premissas","domínio de regiões em Premissas").replace("FK para ZRG","domínio de regiões em Premissas (D138)").replace(" (modelo v0.2)","")
                setc(c,t)
rep(wb["LEIAME"],"regiões (proposta de ZRG)","regiões (domínio, D138)")
p=wb["Premissas"]; p["A22"]="Regiões (domínio de A1_ZREG, D138)"; p["A23"]="Região (código)"
setc(p["A23"],"Código da região comercial (domínio de CC2_ZREGIAO; ZRG extinta, D138).")
dd=wb["Dicionario"]; dd["D26"]="Fórmula. Região comercial (domínio em Premissas), derivada do município na CC2."; dd["E26"]="Domínio (Premissas)"
wb["Checagens"]["B5"]="Região derivada do município existe no domínio de regiões (Premissas)"
dc=wb["Decisoes"]
dc["D5"]="Evita divergência entre município e região. ZRG extinta pela D138: as regiões ficam como domínio, sem tabela própria."
dc["B5"]="Segmentos (ZSG, 8) e regiões (6) como no modelo de dados 5.1, com códigos propostos 01–08 e 1–6; A1_ZREG derivada do município"
add_row(dc,["13","ZRG extinta (D138): a região de A1_ZREG continua derivada do município na CC2; o domínio de 6 regiões fica em Premissas","Tabela ZRG","Sem atributo além de código e nome.","Aprovada (Dennis, 2026-12-10; D138)"])
l=wb["LEIAME"]
l["A1"]="SA1 — Clientes | Cervejaria fictícia Lupulária | Etapa 2 — versão v1.2 (v1.1 + D138: ZRG extinta; arquivo aguarda OK do Dennis)"
for r in l.iter_rows(max_row=3):
    for c in r:
        if isinstance(c.value,str) and "v1.1" in c.value: print("LEIAME SA1",c.coordinate,c.value[:140])
wb.save(OUT+"SA1_clientes_v1.2.xlsx")
