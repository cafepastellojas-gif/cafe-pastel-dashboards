import pdfplumber, re, json

def parse_valor(s):
    if s is None:
        return None
    raw = str(s).strip()
    s = raw.replace('R$', '')
    s = re.sub(r'\s+', '', s)
    if s in ('-', ''):
        return 0.0
    s = s.replace('.', '').replace(',', '.')
    try:
        return float(s)
    except Exception:
        return None

pdf = pdfplumber.open('pdfs/venda_nov_araxa.pdf')
page = pdf.pages[0]
rows = []
for table in page.extract_tables():
    for row in table:
        if row and row[0] and re.match(r'^\d{2}/\d{2}/\d{4}', str(row[0])):
            d, m, y = row[0].split('/')
            c1_cartao = parse_valor(row[1]) or 0
            c1_dinheiro = parse_valor(row[2]) or 0
            c1_voucher = parse_valor(row[3]) or 0
            c2_cartao = parse_valor(row[5]) or 0
            c2_dinheiro = parse_valor(row[6]) or 0
            c2_voucher = parse_valor(row[7]) or 0
            # Confirmado por Douglas: 26/11 Caixa 1 = R$0,00 (relatório mostra total zerado
            # apesar de cartao/dinheiro lançados) -- zera os componentes também.
            if row[0] == '26/11/2026':
                c1_cartao = 0.0
                c1_dinheiro = 0.0
                c1_voucher = 0.0
            rows.append(dict(data=f'{y}-{m}-{d}', c1_cartao=c1_cartao, c1_dinheiro=c1_dinheiro,
                              c1_voucher=c1_voucher, c2_cartao=c2_cartao, c2_dinheiro=c2_dinheiro,
                              c2_voucher=c2_voucher))

total = round(sum(r['c1_cartao']+r['c1_dinheiro']+r['c1_voucher']+r['c2_cartao']+r['c2_dinheiro']+r['c2_voucher'] for r in rows), 2)
print('dias:', len(rows))
print('soma total (LIQUIDA calculada):', total)
print('LIQUIDA oficial esperada: 104434.54')
assert abs(total - 104434.54) < 0.01, 'LIQUIDA nao bate'
print('OK - bate com a LIQUIDA oficial')

json.dump(rows, open('venda_nov_araxa_dias.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
