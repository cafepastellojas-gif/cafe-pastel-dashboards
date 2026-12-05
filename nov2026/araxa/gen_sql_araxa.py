import json, sys
sys.path.insert(0, '.')
from categorize_araxa_nov import classify_araxa_nov

LOJA_ID = 10

NORMALIZE = {}
OFICIAIS = {
    'Mercadoria (Salgados/Fornecedores)','Bebidas (Cerveja/Refrigerante)','Bebidas (Sucos/Polpas/Água)',
    'Pessoal (Salários/Vales/Extras)','Impostos e Encargos','Fatura Cartão Empresarial','Empréstimo',
    'Serviços Contábeis','Estrutura (Aluguel/Energia/Sistema/Internet)','Manutenção e Estrutura Diversos',
    'Logística (Entregas/Frete/Viagens)','Embalagens','Insumos Diversos (Supermercado)','Marketing e Diversos',
    'Investimento — Nova Loja/Expansão','Outros',
}

def sqlstr(s):
    return "'" + str(s).replace("'", "''") + "'"

def num(v):
    if v is None:
        return '0'
    return repr(round(float(v), 2))

despesas = json.load(open('despesa_nov_araxa_despesas.json', encoding='utf-8'))
rows_sql = []
bad = []
for r in despesas:
    g = classify_araxa_nov(r['categoria'], r['descricao'])
    g_norm = NORMALIZE.get(g, g)
    if g_norm not in OFICIAIS:
        bad.append((g, r))
        continue
    d, m, y = r['data'].split('/')
    data_sql = f'{y}-{m}-{d}'
    descricao = (r['descricao'] or '').strip() or (r['categoria'] or '').strip() or 'Despesa'
    descricao_full = f"{r['categoria']} — {descricao}" if r['categoria'] and r['categoria'].strip().upper() != descricao.strip().upper() else descricao
    rows_sql.append(
        f"({LOJA_ID}, DATE '{data_sql}', {sqlstr(g_norm)}, {sqlstr(descricao_full[:200])}, "
        f"{num(r['sangria'])}, {num(r['pix'])}, {num(r['credito'])}, {num(r['debito'])}, {num(r['dinheiro'])})"
    )
if bad:
    print('CATEGORIAS FORA DA LISTA OFICIAL (nao inseridas):')
    for g, r in bad:
        print(' ', g, '|', r)

sql_despesas = (
    "insert into despesas (loja_id, data, categoria, descricao, sangria, pix, credito, debito, dinheiro) values\n"
    + ",\n".join(rows_sql) + ";\n"
)
open('araxa_despesas_insert.sql', 'w', encoding='utf-8').write(sql_despesas)
print(f'araxa: {len(rows_sql)} linhas de despesas geradas -> araxa_despesas_insert.sql  ({len(bad)} rejeitadas)')

dias = json.load(open('venda_nov_araxa_dias.json', encoding='utf-8'))
rows_caixa = []
for dd in dias:
    data_sql = dd['data']
    rows_caixa.append(
        f"({LOJA_ID}, DATE '{data_sql}', {num(dd['c1_cartao'])}, {num(dd['c1_dinheiro'])}, {num(dd['c1_voucher'])}, "
        f"{num(dd['c2_cartao'])}, {num(dd['c2_dinheiro'])}, {num(dd['c2_voucher'])})"
    )
sql_caixa = (
    "insert into fechamento_caixa (loja_id, data, caixa1_cartao, caixa1_dinheiro, caixa1_voucher, caixa2_cartao, caixa2_dinheiro, caixa2_voucher) values\n"
    + ",\n".join(rows_caixa) + ";\n"
)
open('araxa_caixa_insert.sql', 'w', encoding='utf-8').write(sql_caixa)
print(f'araxa: {len(rows_caixa)} linhas de caixa geradas -> araxa_caixa_insert.sql')

open('araxa_combined_insert.sql', 'w', encoding='utf-8').write(sql_despesas + "\n" + sql_caixa)
