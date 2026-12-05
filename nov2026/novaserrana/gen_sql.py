import json, sys

LOJA_ID = {'pocos': 3, 'passos': 2, 'novaserrana': 4, 'pousoalegre': 5}

NORMALIZE = {
    "Bebidas (Sucos/Polpas)": "Bebidas (Sucos/Polpas/Água)",
    "Bebidas (Sucos/Café/Água)": "Bebidas (Sucos/Polpas/Água)",
    "Bebidas (Sucos/Água)": "Bebidas (Sucos/Polpas/Água)",
    "Estrutura (Aluguel/Energia/Internet)": "Estrutura (Aluguel/Energia/Sistema/Internet)",
    "Estrutura (Aluguel/Energia/Sistema)": "Estrutura (Aluguel/Energia/Sistema/Internet)",
    "Investimento — Nova Loja (Araxá)": "Investimento — Nova Loja/Expansão",
    "Investimento — Nova Loja (Pouso Alegre)": "Investimento — Nova Loja/Expansão",
}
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

def main(loja):
    loja_id = LOJA_ID[loja]
    if loja == 'pocos':
        from classify_pocos_nov import classify_pocos_nov as classify_fn
    elif loja == 'passos':
        from categorize_passos_nov import classify_passos_nov as classify_fn
    elif loja == 'novaserrana':
        from categorize_ns_nov import classify_ns_nov as classify_fn
    elif loja == 'pousoalegre':
        from categorize_pa_nov import classify_pa_nov as classify_fn

    despesas_file = {'pocos':'despesa_nov_pocos_despesas.json','passos':'despesa_nov_passos_despesas.json',
                      'novaserrana':'despesa_nov_ns_despesas.json','pousoalegre':'despesa_nov_pa_despesas.json'}[loja]
    despesas = json.load(open(despesas_file, encoding='utf-8'))

    rows_sql = []
    bad = []
    for r in despesas:
        g = classify_fn(r['categoria'], r['descricao'])
        g_norm = NORMALIZE.get(g, g)
        if g_norm not in OFICIAIS:
            bad.append((g, r))
            continue
        d, m, y = r['data'].split('/')
        data_sql = f'{y}-{m}-{d}'
        descricao = (r['descricao'] or '').strip() or (r['categoria'] or '').strip() or 'Despesa'
        # junta categoria original na descricao para rastreabilidade (categoria do PDF nem sempre = grupo oficial)
        descricao_full = f"{r['categoria']} — {descricao}" if r['categoria'] and r['categoria'].strip().upper() != descricao.strip().upper() else descricao
        rows_sql.append(
            f"({loja_id}, DATE '{data_sql}', {sqlstr(g_norm)}, {sqlstr(descricao_full[:200])}, "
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
    open(f'{loja}_despesas_insert.sql', 'w', encoding='utf-8').write(sql_despesas)
    print(f'{loja}: {len(rows_sql)} linhas de despesas geradas -> {loja}_despesas_insert.sql  ({len(bad)} rejeitadas)')

    dias = json.load(open('venda_nov_dias.json', encoding='utf-8'))
    rows_caixa = []
    for dd in dias:
        d, m, y = dd['data'].split('/')
        data_sql = f'{y}-{m}-{d}'
        # voucher ainda nao tem coluna propria no banco -- somado ao cartao para manter o total do dia correto (flag para o Douglas)
        c1_cartao = round(dd['c1_cartao'] + dd['c1_voucher'], 2)
        c2_cartao = round(dd['c2_cartao'] + dd['c2_voucher'], 2)
        rows_caixa.append(
            f"({loja_id}, DATE '{data_sql}', {num(c1_cartao)}, {num(dd['c1_dinheiro'])}, {num(c2_cartao)}, {num(dd['c2_dinheiro'])})"
        )
    sql_caixa = (
        "insert into fechamento_caixa (loja_id, data, caixa1_cartao, caixa1_dinheiro, caixa2_cartao, caixa2_dinheiro) values\n"
        + ",\n".join(rows_caixa) + ";\n"
    )
    open(f'{loja}_caixa_insert.sql', 'w', encoding='utf-8').write(sql_caixa)
    print(f'{loja}: {len(rows_caixa)} linhas de caixa geradas -> {loja}_caixa_insert.sql')

if __name__ == '__main__':
    main(sys.argv[1])
