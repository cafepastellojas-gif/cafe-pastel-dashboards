ARAXA_MAP = {
    "ALMOÇO": "Pessoal (Salários/Vales/Extras)",
    "DERICK": "Pessoal (Salários/Vales/Extras)",   # overridden to Logística below when descricao == MOTO
    "EXAME": "Pessoal (Salários/Vales/Extras)",
    "EXTRA": "Pessoal (Salários/Vales/Extras)",
    "FUNCIONARIO": "Pessoal (Salários/Vales/Extras)",

    "SALGADO": "Mercadoria (Salgados/Fornecedores)",
    "MASSA DE PASTEL": "Mercadoria (Salgados/Fornecedores)",
    "YASMIN": "Mercadoria (Salgados/Fornecedores)",

    "AMBEV": "Bebidas (Cerveja/Refrigerante)",
    "SENHOR SUCOS": "Bebidas (Sucos/Polpas/Água)",
    "SUCOS": "Bebidas (Sucos/Polpas/Água)",

    "SUPERMERCADO": "Insumos Diversos (Supermercado)",

    "INTERNET": "Estrutura (Aluguel/Energia/Sistema/Internet)",
    "SISTEMA": "Estrutura (Aluguel/Energia/Sistema/Internet)",

    "BIOPRAG": "Manutenção e Estrutura Diversos",
    "CAMERA": "Manutenção e Estrutura Diversos",
    "ESPUMA": "Manutenção e Estrutura Diversos",
    "SEGURO DE VIDA": "Manutenção e Estrutura Diversos",
    "VALDEIR": "Manutenção e Estrutura Diversos",
    "XEROX": "Manutenção e Estrutura Diversos",
    "CHEQUE": "Manutenção e Estrutura Diversos",

    "ENTREGA": "Logística (Entregas/Frete/Viagens)",
    "MOTO": "Logística (Entregas/Frete/Viagens)",
    "TAXI": "Logística (Entregas/Frete/Viagens)",
    "CONCERTO CARRO": "Logística (Entregas/Frete/Viagens)",

    "EMBALAGEM": "Embalagens",

    "CARTÃO": "Fatura Cartão Empresarial",

    "IMPOSTO": "Impostos e Encargos",

    "JOÃO": "Marketing e Diversos",
}

def classify_araxa_nov(categoria, descricao):
    c = (categoria or "").upper().strip()
    d = (descricao or "").upper().strip()
    if c == "DERICK" and "MOTO" in d:
        return "Logística (Entregas/Frete/Viagens)"
    if "ARAXA" in c or "ARAXA" in d or "ARAXÁ" in c or "ARAXÁ" in d:
        return "Investimento — Nova Loja/Expansão"
    return ARAXA_MAP.get(c, "Outros")
