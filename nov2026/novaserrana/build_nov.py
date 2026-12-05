import json, sys
from collections import defaultdict

STORES = {
    'pocos': dict(receita_bruta=173345.48, sangria_esperado=3912.90, despesa_esperado=134101.50, despesas_file='despesa_nov_pocos_despesas.json'),
    'passos': dict(receita_bruta=120871.72, sangria_esperado=4230.97, despesa_esperado=91343.69, despesas_file='despesa_nov_passos_despesas.json'),
    'novaserrana': dict(receita_bruta=44372.91, sangria_esperado=1558.25, despesa_esperado=37456.35, despesas_file='despesa_nov_ns_despesas.json'),
    'pousoalegre': dict(receita_bruta=76053.32, sangria_esperado=3107.32, despesa_esperado=70801.36, despesas_file='despesa_nov_pa_despesas.json'),
}

loja = sys.argv[1]
cfg = STORES[loja]

if loja == 'pocos':
    from classify_pocos_nov import classify_pocos_nov as classify_fn
elif loja == 'passos':
    from categorize_passos_nov import classify_passos_nov as classify_fn
elif loja == 'novaserrana':
    from categorize_ns_nov import classify_ns_nov as classify_fn
elif loja == 'pousoalegre':
    from categorize_pa_nov import classify_pa_nov as classify_fn

despesas = json.load(open(cfg['despesas_file'], encoding='utf-8'))
despesa_soma = round(sum(r['total'] or 0 for r in despesas), 2)
sangria_soma = round(sum(r['sangria'] or 0 for r in despesas), 2)

grupos = defaultdict(float)
for r in despesas:
    g = classify_fn(r['categoria'], r['descricao'])
    grupos[g] += r['total'] or 0
grupos = {k: round(v, 2) for k, v in grupos.items()}
investimento = round(sum(v for k, v in grupos.items() if k.startswith('Investimento')), 2)
despesa_operacional = round(despesa_soma - investimento, 2)

dias = json.load(open('venda_nov_dias.json', encoding='utf-8'))
receita_liquida = round(sum(d['total_dia'] for d in dias), 2)
cartao_total = round(sum(d['c1_cartao'] + d['c2_cartao'] for d in dias), 2)
dinheiro_total = round(sum(d['c1_dinheiro'] + d['c2_dinheiro'] for d in dias), 2)
voucher_total = round(sum(d['c1_voucher'] + d['c2_voucher'] for d in dias), 2)

daily_out = []
for d in dias:
    dia, mes_, ano = d['data'].split('/')
    daily_out.append({'mes': 'nov', 'data': f'{ano}-{mes_}-{dia}', 'dia': int(dia), 'receita': d['total_dia'], 'estimado': False})

receita_bruta = cfg['receita_bruta']
resultado = round(receita_bruta - despesa_operacional, 2)
margem = round(resultado / receita_bruta, 4) if receita_bruta else 0

mes_entry = {
    'mes': 'nov', 'mes_label': 'Novembro', 'mes_num': 11,
    'receita_bruta': receita_bruta, 'receita_liquida': receita_liquida,
    'despesa_total': despesa_operacional, 'resultado': resultado, 'margem': margem,
    'investimento_nova_loja': investimento,
    'cartao_total': cartao_total, 'dinheiro_total': dinheiro_total, 'voucher_total': voucher_total,
    'estimado': False,
}

despesas_grupo_out = [{'mes': 'nov', 'grupo': g, 'valor': v} for g, v in grupos.items()]

softcom = json.load(open('pdfs/softcom_produtos.json', encoding='utf-8'))
produtos_out = [{'mes': 'nov', 'produto': p['produto'], 'qtd': p['qtd'], 'valor_venda': p['valor_venda'], 'lucro_bruto': p['lucro_bruto']} for p in softcom['products']]

print(f'=== {loja} ===')
print('Despesas: soma transcrita =', despesa_soma, ' (esperado:', cfg['despesa_esperado'], ')')
print('Sangria (despesas) =', sangria_soma, ' (esperado:', cfg['sangria_esperado'], ')')
print('BRUTA - LIQUIDA =', round(receita_bruta - receita_liquida, 2), ' vs SANGRIA =', sangria_soma)
print('Investimento Araxa/outro:', investimento, ' | Despesa operacional:', despesa_operacional)
print('mes_entry:', json.dumps(mes_entry, ensure_ascii=False, indent=1))
print('Grupos:', json.dumps(grupos, ensure_ascii=False, indent=1))

assert abs(despesa_soma - cfg['despesa_esperado']) < 0.01, 'despesa nao bate'
assert abs(sangria_soma - cfg['sangria_esperado']) < 0.01, 'sangria nao bate'
assert abs(round(receita_bruta - receita_liquida, 2) - sangria_soma) < 0.01, 'bruta-liquida != sangria'

json.dump({
    'mes_entry': mes_entry,
    'despesas_grupo_nov': despesas_grupo_out,
    'daily_nov': daily_out,
    'produtos_nov': produtos_out,
    'despesas_raw': despesas,
    'grupos_map': {r['data']+'|'+r['categoria']+'|'+r['descricao']+'|'+str(r['total']): classify_fn(r['categoria'], r['descricao']) for r in despesas},
}, open(f'nov_{loja}_computed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Salvo em', f'nov_{loja}_computed.json')
