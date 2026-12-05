import pdfplumber
import re
import sys
import json

def parse_valor(s):
    if not s:
        return None
    s = str(s).strip()
    if not s:
        return None
    s = s.replace("R$", "").strip()
    s = s.replace(".", "").replace(",", ".")
    try:
        return round(float(s), 2)
    except ValueError:
        return None

def extract_despesas(path):
    rows_out = []
    with pdfplumber.open(path) as pdf:
        for pnum, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for t in tables:
                for row in t:
                    if row is None:
                        continue
                    row = (row + [None]*9)[:9]
                    data, categoria, descricao, sangria, pix, credito, debito, dinheiro, total = row
                    if data in (None, "", "DATA", "Coluna1"):
                        continue
                    if not re.match(r"^\d{2}/\d{2}/\d{4}$", (data or "").strip()):
                        continue
                    rows_out.append({
                        "data": data.strip(),
                        "categoria": (categoria or "").strip(),
                        "descricao": (descricao or "").strip(),
                        "sangria": parse_valor(sangria),
                        "pix": parse_valor(pix),
                        "credito": parse_valor(credito),
                        "debito": parse_valor(debito),
                        "dinheiro": parse_valor(dinheiro),
                        "total": parse_valor(total),
                    })
    return rows_out

def find_footer(path):
    all_text_lines = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            txt = page.extract_text() or ""
            all_text_lines.extend(txt.split("\n"))
    footer_vals = []
    for line in all_text_lines:
        line = line.strip()
        if not line:
            continue
        if re.match(r"^\d{2}/\d{2}/\d{4}", line):
            continue
        m = re.findall(r"R\$\s*[\d.,]+", line)
        if m and not re.search(r"[A-Za-zÀ-ÿ]{3,}", line):
            for v in m:
                footer_vals.append(parse_valor(v))
    return footer_vals

if __name__ == "__main__":
    path = sys.argv[1]
    rows = extract_despesas(path)
    total_sum = sum(r["total"] for r in rows if r["total"] is not None)
    sangria_sum = sum(r["sangria"] for r in rows if r["sangria"] is not None)
    footer_vals = find_footer(path)
    print(f"File: {path}")
    print(f"Rows extracted: {len(rows)}")
    print(f"Sum of VALOR TOTAL: {total_sum:.2f}")
    print(f"Sum of SANGRIA: {sangria_sum:.2f}")
    print(f"Footer raw values found: {footer_vals}")
    out_path = sys.argv[2] if len(sys.argv) > 2 else path.replace("pdfs/", "").replace(".pdf", "_despesas.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print(f"Saved -> {out_path}")
