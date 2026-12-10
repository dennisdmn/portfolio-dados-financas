import openpyxl, sys
from collections import Counter
from openpyxl.comments import Comment
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
OUT=sys.argv[1]
SA2='/mnt/project-files/etapa2/SA2_fornecedores_r1.xlsx'
# (codigo, descricao, tipo 1=sint 2=anal, uso, movbco, conta CT1, DFC)
N=[
("1","RECEITAS","1","1","2","",""),
("1.01","Vendas de cerveja","1","1","2","",""),
("1.01.01","Vendas - Distribuidores","2","1","2","310101001","O"),
("1.01.02","Vendas - Bares e restaurantes","2","1","2","310101001","O"),
("1.01.03","Vendas - Taproom e e-commerce","2","1","2","310101001","O"),
("1.01.04","Vendas - Exportação","2","1","2","310101002","O"),
("1.02","Receitas financeiras","1","1","2","",""),
("1.02.01","Rendimento de aplicações (CDB com liquidez diária)","2","3","1","610101001","E"),
("2","PAGAMENTOS OPERACIONAIS","1","2","2","",""),
("2.01","Compras de insumos","1","2","2","",""),
("2.01.01","Matéria-prima","2","2","2","","O"),
("2.01.02","Embalagens","2","2","2","","O"),
("2.02","Utilidades","1","2","2","",""),
("2.02.01","Energia, gás, água e gases industriais","2","2","2","","O"),
("2.03","Serviços","1","2","2","",""),
("2.03.01","Serviços de terceiros","2","2","2","","O"),
("2.04","Despesas indiretas","1","2","2","",""),
("2.04.01","Escritório, TI, EPI e marketing","2","2","2","","O"),
("2.05","Comissões","1","2","2","",""),
("2.05.01","Comissões de representantes","2","2","2","510101002","O"),
("2.06","Folha de pagamento","1","2","2","",""),
("2.06.01","Salários e benefícios","2","2","2","","O"),
("2.06.02","INSS e FGTS","2","2","2","","O"),
("2.07","Tributos","1","2","2","",""),
("2.07.01","Tributos sobre vendas","2","2","2","","O"),
("2.07.02","IRPJ e CSLL","2","2","2","","O"),
("3","FINANCIAMENTO E ENCARGOS","1","3","1","",""),
("3.01","Empréstimos e encargos","1","3","1","",""),
("3.01.01","Captação de empréstimos","2","3","1","","F"),
("3.01.02","Amortização de principal","2","3","1","","F"),
("3.01.03","Juros de empréstimos","2","3","1","","F"),
("3.01.04","IOF e tarifas bancárias","2","3","1","620102001","O"),
("4","INVESTIMENTOS","1","2","2","",""),
("4.01","Imobilizado","1","2","2","",""),
("4.01.01","Aquisição de máquinas e equipamentos","2","2","2","","I"),
("5","TRANSFERÊNCIAS","1","3","1","",""),
("5.01","Entre contas da empresa","1","3","1","",""),
("5.01.01","Transferência entre contas bancárias","2","3","1","","T"),
]
n=len(N); last=n+1
ct1={}
w=openpyxl.load_workbook('/mnt/project-files/etapa2/CT1_plano_contas_v1.2.xlsx',data_only=True)['CT1']
for r in w.iter_rows(min_row=2,values_only=True): ct1[str(r[1])]=r[2]
used=sorted({x[5] for x in N if x[5]})
pr=openpyxl.load_workbook(SA2)
prem=[r for r in pr['Premissas'].iter_rows(min_row=4,max_row=9,values_only=True)]
cat=Counter(r[24] for r in pr['SA2'].iter_rows(min_row=2,values_only=True))
wb=openpyxl.Workbook()
HF=Font(bold=True,color='FFFFFF'); HFILL=PatternFill('solid',fgColor='1F4E78')
def sheet(ws,headers,rows,widths=None):
    for j,(h,c) in enumerate(headers,1):
        x=ws.cell(1,j,h); x.font=HF; x.fill=HFILL; x.comment=Comment(c,'Claude'); x.comment.width=320; x.comment.height=110
        ws.column_dimensions[L(j)].width=(widths or {}).get(j,18)
    for r in rows: ws.append(r)
    ws.freeze_panes='A2'
ws=wb.active; ws.title='SED'
H=[("ED_FILIAL","Filial da natureza. Vazio = cadastro compartilhado entre empresas (D116)."),
("ED_CODIGO","Código da natureza, formato da máscara MV_MASCNAT=122 (9.99.99): nível 1 = 1 dígito, nível 2 = 4 caracteres, nível 3 = 7 caracteres, com pontos. Chave da SED. Campo confirmado no TDN."),
("ED_DESCRIC","Descrição da natureza (nome do campo NÃO CONFIRMADO; a descrição existe na rotina FINA010)."),
("ED_TIPO","Tipo da natureza: 1 = Sintética (agrupa), 2 = Analítica (recebe lançamentos). Exige MV_NATSINT=1 (TDN). Nome e códigos NÃO CONFIRMADOS."),
("ED_PAI","Código da natureza sintética superior (Código Pai no TDN). Vazio no nível 1. Nome do campo NÃO CONFIRMADO."),
("ED_USO","Uso da natureza: 0 Livre, 1 Contas a Receber, 2 Contas a Pagar, 3 Mov. Bancário. Os quatro usos são do TDN; os códigos 0–3 e o nome do campo são NÃO CONFIRMADOS."),
("ED_MOVBCO","Permite movimentação bancária: 1 = Sim, 2 = Não (TDN mostra '1-Sim'). Nome do campo NÃO CONFIRMADO."),
("ED_CONTA","Conta contábil (CT1_CONTA) associada, preenchida só quando a natureza leva a uma única conta (D120). Vazio = conta definida na silver."),
("ED_ZDFC","Customizado. Grupo do fluxo de caixa direto: O operacional, I investimento, F financiamento, T transferência (neutra), E equivalente de caixa (sem linha própria no DFC). Só em analíticas (D121)."),
("Nível","Calculado: 1, 2 ou 3 conforme o tamanho do código (1, 4 ou 7 caracteres)."),
("Conta (descrição)","Calculado: descrição da conta em CT1_ref. Só para conferência."),
("Ctrl: formato e unicidade","1 se o código não segue a máscara 122 ou está repetido."),
("Ctrl: pai","1 se ED_PAI não é o prefixo do código ou não aponta para uma sintética."),
("Ctrl: tipo × nível","1 se nível 3 não é analítica ou se nível 1/2 não é sintética."),
("Ctrl: domínios","Quantidade de campos (ED_TIPO, ED_USO, ED_MOVBCO) fora da aba Dominios."),
("Ctrl: conta","1 se ED_CONTA preenchida não existe em CT1_ref ou está numa sintética."),
("Ctrl: DFC","1 se analítica sem ED_ZDFC válido ou sintética com ED_ZDFC."),
("Ctrl: receita × uso","1 se analítica de receita (1.x) tem uso Pagar ou analítica de pagamento (2.x) tem uso Receber."),
]
rows=[]
for i,(c,d,t,u,m,ct,df) in enumerate(N,2):
    pai='' if len(c)==1 else c[:-3]
    rows.append(['',c,d,t,pai,u,m,ct,df,
     f'=IF(LEN(B{i})=1,1,IF(LEN(B{i})=4,2,IF(LEN(B{i})=7,3,0)))',
     f'=IF(H{i}="","",IFERROR(INDEX(CT1_ref!$B$2:$B${len(used)+1},MATCH(H{i},CT1_ref!$A$2:$A${len(used)+1},0)),"NÃO ENCONTRADO"))',
     f'=IF(AND(J{i}>0,COUNTIF($B$2:$B${last},B{i})=1,ISNUMBER(--SUBSTITUTE(B{i},".",""))),0,1)',
     f'=IF(J{i}=1,IF(E{i}="",0,1),IF(AND(E{i}=LEFT(B{i},LEN(B{i})-3),COUNTIFS($B$2:$B${last},E{i},$D$2:$D${last},"1")=1),0,1))',
     f'=IF(D{i}=IF(J{i}=3,"2","1"),0,1)',
     f'=IF(COUNTIF(Dominios!$A$2:$A$3,D{i})=0,1,0)+IF(COUNTIF(Dominios!$B$2:$B$5,F{i})=0,1,0)+IF(COUNTIF(Dominios!$C$2:$C$3,G{i})=0,1,0)',
     f'=IF(H{i}="",0,IF(AND(J{i}=3,COUNTIF(CT1_ref!$A$2:$A${len(used)+1},H{i})=1),0,1))',
     f'=IF(J{i}=3,IF(COUNTIF(Dominios!$D$2:$D$6,I{i})=1,0,1),IF(I{i}="",0,1))',
     f'=IF(AND(J{i}=3,OR(AND(LEFT(B{i},1)="1",F{i}="2"),AND(LEFT(B{i},1)="2",F{i}="1"))),1,0)'])
sheet(ws,H,rows,{3:40,11:30})
for r in ws.iter_rows(min_row=2,max_row=last,min_col=1,max_col=9):
    for c in r: c.number_format='@'
d=wb.create_sheet('Dominios')
sheet(d,[("ED_TIPO","Códigos válidos de ED_TIPO."),("ED_USO","Códigos válidos de ED_USO."),("ED_MOVBCO","Códigos válidos de ED_MOVBCO."),("ED_ZDFC","Códigos válidos do grupo DFC: O, I, F, T, E."),("Significado","Descrição de cada código, em ordem de coluna: tipo (1 Sintética, 2 Analítica); uso (0 Livre, 1 Receber, 2 Pagar, 3 Mov. Bancário); movimento bancário (1 Sim, 2 Não); DFC (O, I, F, T, E).")],
 [['1','0','1','O','Operacional'],['2','1','2','I','Investimento'],[None,'2',None,'F','Financiamento'],[None,'3',None,'T','Transferência (neutra no DFC)'],[None,None,None,'E','Equivalente de caixa (sem linha própria no DFC)']])
for r in d.iter_rows(min_row=2,max_col=4):
    for c in r: c.number_format='@'
c1=wb.create_sheet('CT1_ref')
sheet(c1,[("CT1_CONTA","Conta contábil usada em ED_CONTA (CT1 v1.2). Cópia só para checagem de FK; relação oficial na silver/Power BI."),("CT1_DESC01","Descrição da conta na CT1 v1.2.")],[[c,ct1[c]] for c in used],{2:45})
for r in c1.iter_rows(min_row=2,max_col=1):
    for c in r: c.number_format='@'
s2=wb.create_sheet('SA2_ref')
sheet(s2,[("A2_ZCATEG","Categoria do fornecedor na SA2 r1."),("A2_NATUREZ","Natureza padrão da categoria na SA2 r1 (Premissas). Cópia só para checagem."),("Fornecedores","Quantidade de fornecedores da categoria na SA2 r1."),("Natureza na SED","Calculado: 1 se a natureza existe na SED como analítica de uso Contas a Pagar.")],
 [[p[0],p[2],cat[p[0]],f'=IF(COUNTIFS(SED!$B$2:$B${last},B{i},SED!$D$2:$D${last},"2",SED!$F$2:$F${last},"2")=1,1,0)'] for i,p in enumerate(prem,2)],{4:20})
for r in s2.iter_rows(min_row=2,max_col=2):
    for c in r: c.number_format='@'
pm=wb.create_sheet('Premissas')
sheet(pm,[("Item","Item da premissa."),("Regra","Regra adotada."),("Fonte","Origem da regra.")],
 [["Juros pagos","ED_ZDFC = F (Financiamento).","Prática de empresas não financeiras; CPC 03 (R2) itens 31–33 permite mais de uma classificação. Aprovado pelo Dennis (2026-12-10)."],
  ["Rendimento de aplicação que NÃO é equivalente de caixa","ED_ZDFC = I (Investimento). Sem natureza própria na v1, pois o projeto só tem CDB com liquidez diária.","CPC 03 (R2) itens 31–33. Se surgir aplicação de longo prazo, criar natureza 1.02.02 com I."],
  ["Rendimento de CDB com liquidez diária (CT1 110103001)","ED_ZDFC = E (equivalente de caixa): o investimento em equivalente de caixa não aparece como fluxo separado; já compõe o saldo de caixa.","CPC 03 (R2): equivalente de caixa = liquidez imediata e risco insignificante de mudança de valor."],
  ["Máscara MV_MASCNAT","122 (9.99.99).","TDN, rotina FINA010."]],{1:45,2:70,3:70})
k=wb.create_sheet('Checagens')
rg=lambda col:f'SUM(SED!${col}$2:${col}${last})'
chk=[("Códigos no formato 9.99.99 e únicos",'='+rg('L'),0),
("Código pai existe, é sintética e é prefixo",'='+rg('M'),0),
("Sintética no nível 1–2 e analítica no nível 3",'='+rg('N'),0),
("Domínios de tipo, uso e movimento bancário",'='+rg('O'),0),
("ED_CONTA existe na CT1 e só em analíticas",'='+rg('P'),0),
("ED_ZDFC só em analíticas e válido",'='+rg('Q'),0),
("Receita sem uso Pagar; pagamento sem uso Receber",'='+rg('R'),0),
("Naturezas da SA2 (6 categorias) existem na SED como analíticas a pagar",f'=6-SUM(SA2_ref!$D$2:$D$7)',0),
("Quantidade de naturezas",f'=COUNTA(SED!$B$2:$B${last})',n),
("Quantidade de analíticas",f'=COUNTIF(SED!$D$2:$D${last},"2")',sum(1 for x in N if x[2]=="2"))]
sheet(k,[("#","Número da checagem."),("Checagem","O que é verificado."),("Resultado","Valor calculado por fórmula."),("Esperado","Valor esperado."),("Status","OK se Resultado = Esperado; ALERTA caso contrário.")],
 [[i,c[0],c[1],c[2],f'=IF(C{i+1}=D{i+1},"OK","ALERTA")'] for i,c in enumerate(chk,1)],{2:70,3:12,4:12,5:10})
D=[("D116","SED compartilhada entre empresas (ED_FILIAL vazio).","SED por empresa","Mesmo critério da SA1 (D82) e da SA2 (D98): a natureza é a mesma para Matriz, Filial e Subsidiária."),
("D117","Máscara MV_MASCNAT=122 (9.99.99, 3 níveis). Grupos: 1 Receitas, 2 Pagamentos operacionais, 3 Financiamento, 4 Investimentos, 5 Transferências.","Máscara plana ou com 4 níveis","Receitas e despesas em grupos diferentes é a orientação do TDN (FINA010). Mantém os códigos 2.01.01 a 2.05.01 já usados na SA2."),
("D118","Estrutura sintética/analítica (ED_TIPO + ED_PAI), com MV_NATSINT=1: 38 naturezas, 21 analíticas.","Só analíticas","O TDN permite estruturar as naturezas como plano contábil, com totais por grupo (relatórios FINR158, FINR138, FINR730)."),
("D119","Receitas por canal: 1.01.01 a 1.01.04 = canais 1 a 4 da CTH (Distribuidores, Bares, Taproom/e-com, Exportação). Ligação com a CTH na silver.","Campo de canal na SED","Derivações ficam na silver (decisão da CC2)."),
("D120","ED_CONTA preenchido só quando a natureza vai para uma única conta da CT1 v1.2 (7 casos). Nas demais, a conta é definida na silver.","Mapear toda natureza para conta","Insumos, folha e tributos dependem do item, centro de custo e filial; forçar uma conta seria falso."),
("D121","Campo customizado ED_ZDFC (O/I/F/T/E) para o fluxo de caixa direto. Juros pagos = F (Financiamento). Rendimento de aplicação: I (Investimento) só quando a aplicação NÃO é equivalente de caixa; CDB com liquidez diária é equivalente de caixa = E, sem linha própria na DFC. Ver Premissas.","DFC só pela conta contábil","O projeto usa fluxo de caixa; sem o campo a natureza não classifica o DFC. CPC 03 (R2) itens 31–33 permite mais de uma classificação para juros; adotada a prática de empresas não financeiras. Aprovado pelo Dennis em 2026-12-10."),
("D122","Sem naturezas de retenção (IRF, ISS, INSS; parâmetros MV_IRF, MV_ISS, MV_INSS) e sem detalhe fiscal.","Modelar retenções","D107: menos detalhe fiscal. O TDN informa que esses parâmetros apontam naturezas próprias; entram se a etapa de contas a pagar pedir."),
("D123","Fontes: TDN 'Naturezas - FINA010 - Financeiro - P12' lido no navegador do Dennis (tdn.totvs.com). Confirmados: conceito, campos Código, Descrição, Tipo, Código Pai, Uso, Movimentação Bancária, MV_MASCNAT, MV_NATSINT. Nomes técnicos ED_CODIGO, ED_DEBITO e ED_CREDIT aparecem em notas do TDN; os demais nomes ED_* e os códigos de domínio estão NÃO CONFIRMADOS.","Propor sem conferir","Regra do Dennis (2026-12-10). A página de campos do TDN não lista os nomes técnicos; falta conferir no dicionário (SX3) do ambiente."),
("D124","Impacto na SA2: nenhum A2_NATUREZ muda (2.01.01, 2.01.02, 2.02.01, 2.03.01, 2.04.01, 2.05.01 existem na SED). A D104 da SA2 passa a dizer que a SED está definida; ajuste de texto na próxima revisão.","Trocar os códigos da SA2","A máscara foi escolhida para preservar os códigos; evita revisão da SA2 só por causa da SED.")]
sheet(wb.create_sheet('Decisoes'),[("#","Identificador da decisão (próximo ID livre: D125)."),("Decisão","Texto da proposta."),("Alternativa descartada","O que não foi adotado."),("Justificativa","Motivo."),("Status","Aprovada após o OK do Dennis."),("Comentário do Dennis","Espaço para a resposta do Dennis.")],
 [[a,b,c,e,'Aprovada (Dennis, 2026-12-10)',None] for a,b,c,e in D],{2:80,3:28,4:70,5:11,6:30})
for s in wb:
    for row in s.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(OUT)
