import openpyxl
import json
import sys

def parse_br_number(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return round(float(v), 2)
    s = str(v).strip()
    if not s:
        return None
    s = s.replace(".", "").replace(",", ".")
    try:
        return round(float(s), 2)
    except ValueError:
        return None

def extract(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    products = []
    footer = {}
    for r in rows[1:]:
        codigo, referencia, produto, estoque, qtd, compra, venda, lucro = r[:8]
        label = str(codigo).strip() if codigo is not None else ""
        if label in ("Qtd. de Registros", "Estoque", "Qtd. de Vendas", "Valor Compra (R$)", "Valor Venda (R$)", "Lucro Bruto (R$)"):
            footer[label] = parse_br_number(referencia)
            continue
        if produto is None:
            continue
        if qtd is None and venda is None:
            continue
        products.append({
            "produto": str(produto).strip(),
            "qtd": parse_br_number(qtd) or 0.0,
            "valor_venda": parse_br_number(venda) or 0.0,
            "lucro_bruto": parse_br_number(lucro) or 0.0,
        })
    return products, footer

if __name__ == "__main__":
    path = sys.argv[1]
    products, footer = extract(path)
    sum_venda = round(sum(p["valor_venda"] for p in products), 2)
    sum_qtd = round(sum(p["qtd"] for p in products), 2)
    sum_lucro = round(sum(p["lucro_bruto"] for p in products), 2)
    print(f"File: {path}")
    print(f"Products: {len(products)}")
    print(f"Sum valor_venda: {sum_venda}  footer: {footer.get('Valor Venda (R$)')}")
    print(f"Sum qtd: {sum_qtd}  footer: {footer.get('Qtd. de Vendas')}")
    print(f"Sum lucro_bruto: {sum_lucro}  footer: {footer.get('Lucro Bruto (R$)')}")
    out = sys.argv[2] if len(sys.argv) > 2 else path.replace(".xlsx", "_produtos.json")
    json.dump({"products": products, "footer": footer}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Saved ->", out)
