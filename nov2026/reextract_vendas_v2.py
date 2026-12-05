import pdfplumber, re, json, sys

def parse_valor(s):
    if s is None:
        return 0.0
    s = str(s).strip()
    if s in ('', '-', 'R$ -', 'R$-'):
        return 0.0
    s = s.replace('R$', '')
    s = re.sub(r'\s+', '', s)
    s = s.replace('.', '').replace(',', '.')
    try:
        return round(float(s), 2)
    except ValueError:
        return 0.0

def extract(path):
    days = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            for t in page.extract_tables():
                for row in t:
                    if not row:
                        continue
                    first = (row[0] or '').strip()
                    if not re.match(r'^\d{2}/\d{2}/\d{4}$', first):
                        continue
                    cells = [c if c is not None else '' for c in row]
                    while len(cells) < 9:
                        cells.append('')
                    data = cells[0].strip()
                    c1_cartao = parse_valor(cells[1]); c1_dinheiro = parse_valor(cells[2]); c1_voucher = parse_valor(cells[3]); c1_total = parse_valor(cells[4])
                    c2_cartao = parse_valor(cells[5]); c2_dinheiro = parse_valor(cells[6]); c2_voucher = parse_valor(cells[7]); c2_total = parse_valor(cells[8])
                    total_dia = round(c1_total + c2_total, 2)
                    days.append({
                        'data': data, 'c1_cartao': c1_cartao, 'c1_dinheiro': c1_dinheiro, 'c1_voucher': c1_voucher, 'c1_total': c1_total,
                        'c2_cartao': c2_cartao, 'c2_dinheiro': c2_dinheiro, 'c2_voucher': c2_voucher, 'c2_total': c2_total,
                        'total_dia': total_dia,
                    })
    return days

if __name__ == '__main__':
    path = sys.argv[1]
    out_path = sys.argv[2]
    days = extract(path)
    soma = round(sum(d['total_dia'] for d in days), 2)
    cartao_total = round(sum(d['c1_cartao'] + d['c2_cartao'] for d in days), 2)
    dinheiro_total = round(sum(d['c1_dinheiro'] + d['c2_dinheiro'] for d in days), 2)
    voucher_total = round(sum(d['c1_voucher'] + d['c2_voucher'] for d in days), 2)
    print('File:', path)
    print('Dias extraidos:', len(days))
    print('Soma TOTAL DO DIA (LIQUIDA recomputada):', soma)
    print('Cartao total:', cartao_total, ' Dinheiro total:', dinheiro_total, ' Voucher total:', voucher_total)
    json.dump(days, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Salvo em', out_path)
