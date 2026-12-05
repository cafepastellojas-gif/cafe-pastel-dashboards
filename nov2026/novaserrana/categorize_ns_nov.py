NS_MAP = {
    "SALGADO": "Mercadoria (Salgados/Fornecedores)",

    "FUNCIONARIO": "Pessoal (Salários/Vales/Extras)",
    "RESCISAO": "Pessoal (Salários/Vales/Extras)",
    "IMPRESSÃO": "Pessoal (Salários/Vales/Extras)",

    "SUPERMERCADO": "Insumos Diversos (Supermercado)",

    "ALUGUEL": "Estrutura (Aluguel/Energia/Sistema)",
    "ENERGIA": "Estrutura (Aluguel/Energia/Sistema)",
    "SISTEMA": "Estrutura (Aluguel/Energia/Sistema)",

    "AMBEV": "Bebidas (Cerveja/Refrigerante)",
    "POLPAS": "Bebidas (Sucos/Polpas)",
    "SUCOS": "Bebidas (Sucos/Polpas)",

    "EMBALAGEM": "Embalagens",

    "CARTAO": "Fatura Cartão Empresarial",
    "CARTÃO": "Fatura Cartão Empresarial",

    "IMPOSTO": "Impostos e Encargos",
    "INSS": "Impostos e Encargos",
    "FGTS": "Impostos e Encargos",

    "CONTABILIDADE": "Serviços Contábeis",

    "GASOLINA": "Logística (Entregas/Frete/Viagens)",
    "GUILHERME": "Logística (Entregas/Frete/Viagens)",
    "ENTREGA": "Logística (Entregas/Frete/Viagens)",

    "MARKETING": "Marketing e Diversos",
}

def classify_ns_nov(categoria, descricao):
    c = (categoria or "").upper().strip()
    d = (descricao or "").upper().strip()
    if "ARAXA" in c or "ARAXA" in d:
        return "Investimento — Nova Loja (Araxá)"
    return NS_MAP.get(c, "Outros")
