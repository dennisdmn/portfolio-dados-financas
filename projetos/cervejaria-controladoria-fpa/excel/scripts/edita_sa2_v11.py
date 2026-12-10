# Edita a SA2 v1 e gera a v1.1 (D137): A2_COND 015 -> 016 nos 5 fornecedores, padrão da categoria EMB 016 e SE4_ref sem 015.
import openpyxl, copy, sys
src, dst = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(src)
ws = wb["SA2"]
for r in range(2, ws.max_row + 1):
    if ws.cell(r, 16).value == "015": ws.cell(r, 16).value = "016"
wb["Premissas"]["D5"] = "016"
s = wb["SE4_ref"]
rows = [[c.value for c in r] for r in s.iter_rows(min_row=2, max_row=7)]
rows = [r for r in rows if r[0] != "015"]
for i in range(6):
    for k in range(3): s.cell(2 + i, k + 1).value = rows[i][k] if i < len(rows) else None
d = wb["Decisoes"]
for r in range(2, d.max_row + 1):
    if d.cell(r, 1).value == "D103":
        d.cell(r, 2).value = "Condições de compra novas na SE4 (SE4 v1.2): 013 à vista, 014 15d, 016 30d, 017 30/60, 018 60d (aba SE4_ref). O 015 (28d) foi descartado, ver D137."
rr = d.max_row + 1
for k, v in enumerate(["D137", "Sem condição de 28 dias: os 5 fornecedores que usavam 015 (000011, 000012, 000018, 000031, 000032) passam para 016 (30 dias); condição padrão da categoria EMB também vai para 016. Nada mais muda.", "Renumerar 016–018", "Pedido do Dennis (10/12/2026). Código estável na SE4; 015 fica sem uso.", "Aprovada (Dennis, 2026-12-10)", None], 1):
    c = d.cell(rr, k, v); c._style = copy.copy(d.cell(rr - 1, k)._style)
wb.save(dst)
