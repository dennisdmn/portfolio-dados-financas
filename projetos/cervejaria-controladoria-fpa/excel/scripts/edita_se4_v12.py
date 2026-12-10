# Edita a SE4 v1.1 (cópia local) e gera a v1.2: condições de compra 013, 014, 016, 017, 018 (D132–D137). Ajuste D e os caminhos do SA1/SA2 antes de rodar.
import openpyxl, copy
from openpyxl.formula.translate import Translator
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
D="/mnt/project-files/etapa2/"
wb=openpyxl.load_workbook(D+"SE4_condicoes_pagamento_v1.1.xlsx")
ws=wb["SE4"]
print("DV",[(str(d.sqref),d.formula1) for d in ws.data_validations.dataValidation])
print("CF",[str(k.sqref) for k in ws.conditional_formatting])
for s in wb:
    for row in s.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith("="):
                c.value=c.value.replace("$13","$18")
new=[("013","Compra - à vista","0","PIX / dinheiro"),("014","Compra - 15 dias","15","Boleto"),
("016","Compra - 30 dias","30","Boleto"),
("017","Compra - 30/60 dias (2x)","30,60","Boleto"),("018","Compra - 60 dias","60","Boleto")]
for i,(cod,des,cond,meio) in enumerate(new):
    r=14+i
    for col in range(1,25):
        src=ws.cell(13,col); dst=ws.cell(r,col)
        dst._style=copy.copy(src._style)
        if col>=10: dst.value=Translator(src.value,origin=src.coordinate).translate_formula(dst.coordinate)
    ws.cell(r,2,cod);ws.cell(r,3,"1");ws.cell(r,4,cond);ws.cell(r,5,des);ws.cell(r,6,0);ws.cell(r,7,"2");ws.cell(r,8,None);ws.cell(r,9,meio)
for r in range(2,19):
    ws[f"J{r}"]=f'=IF(H{r}="","(compra - sem canal)",IFERROR(INDEX(Premissas!$B$4:$B$7,MATCH(H{r},Premissas!$A$4:$A$7,0)),"NÃO ENCONTRADO"))'
    ws[f"T{r}"]=f'=IF(H{r}="",IF(M{r}>Premissas!$C$8,1,0),IFERROR(IF(M{r}>INDEX(Premissas!$C$4:$C$7,MATCH(H{r},Premissas!$A$4:$A$7,0)),1,0),1))'
    ws[f"U{r}"]=f'=IF(COUNTIFS(Dominios!$A$2:$A$2,C{r})=0,1,0)+IF(COUNTIFS(Dominios!$B$2:$B$3,G{r})=0,1,0)+IF(H{r}="",0,IF(COUNTIFS(Dominios!$C$2:$C$5,H{r})=0,1,0))+IF(COUNTIFS(Dominios!$D$2:$D$6,I{r})=0,1,0)'
    ws[f"V{r}"]=f'=(B{r}="")+(C{r}="")+(D{r}="")+(E{r}="")+(F{r}="")+(G{r}="")+(I{r}="")'
    ws[f"Y{r}"]=f'=IF(H{r}="","Compra","Venda")'
    ws[f"Z{r}"]=f'=COUNTIFS(FK_ref!$A$2:$A$200,B{r})+COUNTIFS(FK_ref!$B$2:$B$200,B{r})'
    for col in (25,26): ws.cell(r,col)._style=copy.copy(ws.cell(r,24)._style)
for col,(h,t) in {25:("Finalidade","Fórmula. Compra se E4_ZCANAL está vazio; Venda se tem canal (D134). Não é campo gravado: derivado do canal."),
 26:("Usos (SA1 + SA2)","Fórmula. Quantas linhas da SA1 (A1_COND) e da SA2 (A2_COND) usam a condição, contadas na aba FK_ref. Zero = condição sem uso (Checagem 10).")}.items():
    c=ws.cell(1,col,h);c._style=copy.copy(ws.cell(1,24)._style);c.comment=Comment(t,"Claude");ws.column_dimensions[L(col)].width=16
ws.auto_filter.ref="A1:Z18"
for d in ws.data_validations.dataValidation:
    d.sqref=openpyxl.worksheet.cell_range.MultiCellRange(str(d.sqref).replace("13","18")); d.allow_blank=(str(d.sqref).startswith("H") or d.allow_blank)
ws["H1"].comment=Comment("Canal de venda a que a condição se destina (FK para CTH_CLVL, D03). Vazio nas condições de compra (013–018): canal não se aplica a fornecedor (D133). Controla o prazo máximo por canal em Premissas.","Claude")
p=wb["Premissas"]
for col in range(1,5): p.cell(8,col)._style=copy.copy(p.cell(7,col)._style)
p["A8"]="(vazio)";p["B8"]="Compras (sem canal)";p["C8"]=60
p["D8"]='=SUMPRODUCT(--(SE4!$H$2:$H$18=""))'
sa1=openpyxl.load_workbook(D+"SA1_clientes_v1.1.xlsx")["SA1"]; sa2=openpyxl.load_workbook("/home/claude/SA2_fornecedores_v1.1.xlsx")["SA2"]
ix=[c.value for c in sa1[1]].index("A1_COND")
a1=[r[ix] for r in sa1.iter_rows(min_row=2,values_only=True) if r[1]]
a2=[r[15] for r in sa2.iter_rows(min_row=2,values_only=True) if r[1]]
f=wb.create_sheet("FK_ref",index=wb.sheetnames.index("Checagens"))
hdr=[("A1_COND (SA1)","Condição de pagamento de cada cliente da SA1 v1.1, copiada só para checagem de FK."),("A2_COND (SA2)","Condição de pagamento de cada fornecedor da SA2 r1, copiada só para checagem de FK."),("A1 existe como venda?","Fórmula. 0 = a condição existe na SE4 com finalidade Venda; 1 = erro."),("A2 existe como compra?","Fórmula. 0 = a condição existe na SE4 com finalidade Compra; 1 = erro.")]
for i,(h,t) in enumerate(hdr,1):
    c=f.cell(1,i,h);c._style=copy.copy(ws["B1"]._style);c.comment=Comment(t,"Claude");f.column_dimensions[L(i)].width=22
for i,v in enumerate(a1,2):
    f.cell(i,1,v); f.cell(i,3,f'=IF(A{i}="","",IF(COUNTIFS(SE4!$B$2:$B$18,A{i},SE4!$Y$2:$Y$18,"Venda")>0,0,1))')
for i,v in enumerate(a2,2):
    f.cell(i,2,v); f.cell(i,4,f'=IF(B{i}="","",IF(COUNTIFS(SE4!$B$2:$B$18,B{i},SE4!$Y$2:$Y$18,"Compra")>0,0,1))')
for row in f.iter_rows(min_row=2,max_col=2):
    for c in row: c.number_format="@"
c=wb["Checagens"]
for r in range(16,11,-1):
    for k in range(1,7):
        c.cell(r+1,k).value=c.cell(r,k).value; c.cell(r+1,k)._style=copy.copy(c.cell(r,k)._style)
rows={10:(9,"Toda A1_COND (SA1) existe na SE4 como condição de venda","=SUM(FK_ref!$C$2:$C$200)",0,'Cliente com condição inexistente ou de compra.'),
11:(10,"Toda condição tem uso (SA1 ou SA2) e toda A2_COND existe como compra","=COUNTIFS(SE4!$Z$2:$Z$18,0)+SUM(FK_ref!$D$2:$D$200)",0,"Condição sem cliente nem fornecedor ou A2_COND fora das condições de compra.")}
for r,(n,t,fm,e,h) in rows.items():
    c.cell(r,1,n);c.cell(r,2,t);c.cell(r,3,fm);c.cell(r,4,e);c.cell(r,5,f'=IF(C{r}=D{r},"OK","ERRO")');c.cell(r,6,h)
for k in range(1,7): c.cell(12,k)._style=copy.copy(c.cell(11,k)._style)
c.cell(12,1,11);c.cell(12,2,"Parcelas do SE1 batem com a condição da SE4");c.cell(12,3,None);c.cell(12,4,None);c.cell(12,5,"ALERTA");c.cell(12,6,"Entra com a SE1 (Etapa 3).")
for r in range(13,19):
    for k in range(1,7):
        v=c.cell(r,k).value
        if v is not None: print(r,k,v)
        if isinstance(v,str) and v.startswith('=COUNTIFS(E2:E11'): c.cell(r,k).value='=COUNTIFS(E2:E12,"ERRO")'
d=wb["Dicionario"]
for r in range(2,d.max_row+1):
    if d.cell(r,1).value=="E4_CODIGO": d.cell(r,4).value="Código da condição (chave primária). 3 dígitos: 001–012 venda, 013–018 compra (015 não usado, D137); 019–099 reservados."
    if d.cell(r,1).value=="E4_ZCANAL": d.cell(r,4).value="Canal de venda a que a condição se destina (FK para CTH_CLVL, D03). Vazio nas condições de compra (D133). Controla o prazo máximo por canal."; d.cell(r,5).value="FK → CTH; vazio = compra"
r0=d.max_row
for k,(a,b) in enumerate([("Finalidade","Fórmula. Compra se canal vazio, Venda se canal preenchido (D134)."),("Usos (SA1 + SA2)","Fórmula. Nº de linhas da SA1/SA2 que usam a condição (aba FK_ref).")],1):
    for col,v in enumerate([a,"-","-",b,"-","Cálculo"],1):
        x=d.cell(r0+k,col,v);x._style=copy.copy(d.cell(r0,col)._style)
dc=wb["Decisoes"];r0=dc.max_row
dec=[("Condições de compra 013, 014, 016, 017 e 018 (à vista, 15, 30, 30/60 e 60 dias), as que a SA2 v1.1 usa: 013 (2 forn.), 014 (2), 016 (32), 017 (1), 018 (3). Todas as 40 A2_COND batem; nenhuma condição sem uso. O código 015 fica sem uso (ver D137).","Cadastrar prazos que nenhum fornecedor usa; tabela própria de condições de compra","SE4 é tabela única no Protheus para compra e venda (TDN, FAT0089: condições valem para compras e vendas). 019–099 reservados.","Proposta (D132)"),
("E4_ZCANAL vazio nas condições de compra.","Valor '0' ou 'N/A'","Canal é FK para CTH_CLVL; um código fictício quebraria a FK. Vazio = não se aplica. Prazo máximo de compra (60 dias) fica em Premissas, linha (vazio).","Proposta (D133)"),
("Finalidade (venda/compra) derivada do canal, sem campo novo: canal vazio = compra. Coluna calculada Finalidade; FK_ref confere que A1_COND só aponta para venda e A2_COND só para compra.","Campo E4_ZUSO (V/C) ou convenção só por faixa de código","Resolve com o mínimo: nenhuma coluna gravada a mais. O Protheus não separa compra de venda na SE4 (TDN FAT0089). NÃO CONFIRMADO: existência de campo nativo de finalidade. ATENÇÃO: canal vazio = compra é convenção e fica frágil se surgir condição de venda sem canal; na silver (Etapa 5), derivar a finalidade do uso real (A1_COND = venda, A2_COND = compra; FK_ref já confere).","Escolha técnica aprovada em 10/12/2026; v1.2 aguarda OK do Dennis (D134)"),
("Meio nas compras: 013 PIX / dinheiro; 014–018 Boleto. Prazos em dias corridos, tipo 1, como na venda.","Novos meios (TED, cartão corporativo)","Mantém o domínio existente; Checagem 6 (meio × prazo) vale igual.","Proposta (D135)"),
("Sem amarração da SE4 com a SED. Natureza financeira fica em A2_NATUREZ (SA2) e no título (SE2).","E4_ZNATUR na SE4","A natureza depende da categoria do fornecedor, não do prazo. Evita dependência nova.","Proposta (D136)"),
("Sem condição de 28 dias nas compras (pedido do Dennis, 10/12/2026): o código 015 é descartado e os demais NÃO são renumerados (016, 017, 018 mantidos). Os 5 fornecedores da SA2 que usavam 015 passam para 016 (30 dias); a SA2 vira v1.1 só com essa troca e o ajuste da condição padrão da categoria EMB (015 para 016).","Renumerar 016–018 para 015–017","Código estável: renumerar mexe em chave já usada pela SA2 sem ganho. A lacuna no 015 é aceita; 015 não será reutilizado.","Proposta (D137)")]
for k,row in enumerate(dec,1):
    for col,v in enumerate([10+k]+list(row),1):
        x=dc.cell(r0+k,col,v);x._style=copy.copy(dc.cell(r0,col)._style)
le=wb["LEIAME"]
for row in le.iter_rows():
    for x in row:
        if isinstance(x.value,str) and "v1.1" in x.value and x.row==1:
            x.value=x.value.replace("v1.1 (D93–","v1.2 (D132–D137; v1.1 = D93–")
le.cell(le.max_row+1,1,"v1.2: condições de compra 013, 014, 016, 017, 018 (E4_ZCANAL vazio, D132–D137). FK_ref confere A1_COND (SA1) e A2_COND (SA2) contra a SE4; abas _ref só para checagem.")
print(le["A1"].value)
wb.save("/home/claude/out/SE4_condicoes_pagamento_v1.2.xlsx")
