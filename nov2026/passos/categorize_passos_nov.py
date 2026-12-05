PASSOS_MAP = {
    "SALGADO": "Mercadoria (Salgados/Fornecedores)",
    "BOLETO DO PASTEIS": "Mercadoria (Salgados/Fornecedores)",
    "PASTEL": "Mercadoria (Salgados/Fornecedores)",
    "MAY": "Mercadoria (Salgados/Fornecedores)",
    "ARTE E SABOR": "Mercadoria (Salgados/Fornecedores)",
    "MARCELE": "Mercadoria (Salgados/Fornecedores)",
    "PASSOS CARNE": "Mercadoria (Salgados/Fornecedores)",
    "PASSOS": "Mercadoria (Salgados/Fornecedores)",
    "MASSA": "Mercadoria (Salgados/Fornecedores)",

    "FUNCIONARIO": "Pessoal (Salários/Vales/Extras)",
    "FUNCIONARIOS": "Pessoal (Salários/Vales/Extras)",
    "EXAME": "Pessoal (Salários/Vales/Extras)",

    "SUPERMERCADO": "Insumos Diversos (Supermercado)",
    "SUP": "Insumos Diversos (Supermercado)",
    "QUEIJO": "Insumos Diversos (Supermercado)",

    "ALUGUEL": "Estrutura (Aluguel/Energia/Internet)",
    "INTERNET": "Estrutura (Aluguel/Energia/Internet)",
    "SISTEMA": "Estrutura (Aluguel/Energia/Internet)",
    "ENERGIA": "Estrutura (Aluguel/Energia/Internet)",
    "GAS": "Estrutura (Aluguel/Energia/Internet)",

    "AMBEV": "Bebidas (Cerveja/Refrigerante)",
    "SUCOS": "Bebidas (Sucos/Água)",
    "PATRICK": "Bebidas (Sucos/Água)",
    "LUIS": "Bebidas (Sucos/Água)",

    "EMBALAGEM": "Embalagens",

    "CARTAO": "Fatura Cartão Empresarial",
    "CARTÃO": "Fatura Cartão Empresarial",
    "MENSALIDADES": "Fatura Cartão Empresarial",

    "IMPOSTO": "Impostos e Encargos",
    "FGTS": "Impostos e Encargos",
    "RECEITA FEDERAL": "Impostos e Encargos",
    "INSS": "Impostos e Encargos",

    "CONTADOR": "Serviços Contábeis",
    "CONTABILIDADE": "Serviços Contábeis",

    "ENTREGA": "Logística (Entregas/Frete/Viagens)",
    "GASOLINA": "Logística (Entregas/Frete/Viagens)",
    "LANCHES": "Logística (Entregas/Frete/Viagens)",

    "SUPORTE": "Manutenção e Estrutura Diversos",
    "ENCANADOR": "Manutenção e Estrutura Diversos",
    "GUINCHO": "Manutenção e Estrutura Diversos",
    "PINTOR": "Manutenção e Estrutura Diversos",
    "UTILIDADES": "Manutenção e Estrutura Diversos",
    "LEANDRO": "Manutenção e Estrutura Diversos",
    "CAFÉ DA MANHA": "Manutenção e Estrutura Diversos",
    "SEGURO DE VIDA": "Manutenção e Estrutura Diversos",

    "MARKETING": "Marketing e Diversos",
}

def classify_passos_nov(categoria, descricao):
    c = (categoria or "").upper().strip()
    d = (descricao or "").upper().strip()
    if "ARAXA" in c or "ARAXA" in d:
        return "Investimento — Nova Loja (Araxá)"
    return PASSOS_MAP.get(c, "Outros")
