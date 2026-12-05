POCOS_INVEST = "Investimento — Nova Loja (Pouso Alegre)"
ARAXA_INVEST = "Investimento — Nova Loja (Araxá)"

POCOS_MAP = {
    "FUNCIONARIO": "Pessoal (Salários/Vales/Extras)",
    "FUNCIONARIOS": "Pessoal (Salários/Vales/Extras)",
    "EXTRA": "Pessoal (Salários/Vales/Extras)",
    "HERCULES": "Pessoal (Salários/Vales/Extras)",
    "SALGADO": "Mercadoria (Salgados/Fornecedores)",
    "ARTES E SABOR": "Mercadoria (Salgados/Fornecedores)",
    "ARTE E SABOR": "Mercadoria (Salgados/Fornecedores)",
    "CAMILE": "Mercadoria (Salgados/Fornecedores)",
    "CELSO": "Mercadoria (Salgados/Fornecedores)",
    "CLAUDIO": "Mercadoria (Salgados/Fornecedores)",
    "ELAINE": "Mercadoria (Salgados/Fornecedores)",
    "GABRIEL": "Mercadoria (Salgados/Fornecedores)",
    "GUILHERME": "Mercadoria (Salgados/Fornecedores)",
    "JULIO": "Mercadoria (Salgados/Fornecedores)",
    "LUIS": "Mercadoria (Salgados/Fornecedores)",
    "MICHELE": "Mercadoria (Salgados/Fornecedores)",
    "PAO DE MEL": "Mercadoria (Salgados/Fornecedores)",
    "PÃO DE MEL": "Mercadoria (Salgados/Fornecedores)",
    "PAO DE QUEIJO": "Mercadoria (Salgados/Fornecedores)",
    "QUEIJO": "Mercadoria (Salgados/Fornecedores)",
    "RONI": "Mercadoria (Salgados/Fornecedores)",
    "RAQUEL": "Mercadoria (Salgados/Fornecedores)",
    "LARANJA": "Mercadoria (Salgados/Fornecedores)",
    "ESPETINHO": "Mercadoria (Salgados/Fornecedores)",
    "TRUFA": "Mercadoria (Salgados/Fornecedores)",
    "PAULO": "Mercadoria (Salgados/Fornecedores)",
    "SUPERMERCADO": "Insumos Diversos (Supermercado)",
    "INES": "Insumos Diversos (Supermercado)",
    "ALUGUEL": "Estrutura (Aluguel/Energia/Internet)",
    "ENERGIA": "Estrutura (Aluguel/Energia/Internet)",
    "INTERNET": "Estrutura (Aluguel/Energia/Internet)",
    "SISTEMA": "Estrutura (Aluguel/Energia/Internet)",
    "GAS": "Estrutura (Aluguel/Energia/Internet)",
    "DEDETIZAÇÃO": "Manutenção e Estrutura Diversos",
    "LIQUIDIFICADOR": "Manutenção e Estrutura Diversos",
    "WESLEY": "Manutenção e Estrutura Diversos",
    "SEGURO DE VIDA": "Manutenção e Estrutura Diversos",
    "ADESIVOS": "Manutenção e Estrutura Diversos",
    "ELETRICISTA": "Manutenção e Estrutura Diversos",
    "ALFABRAZ": "Manutenção e Estrutura Diversos",
    "AMBEV": "Bebidas (Cerveja/Refrigerante)",
    "SEM LIMITES": "Bebidas (Polpas/Sucos)",
    "SEM LIMITE": "Bebidas (Polpas/Sucos)",
    "LILIANE": "Bebidas (Polpas/Sucos)",
    "LILIANE SUCOS": "Bebidas (Polpas/Sucos)",
    "AGUA": "Bebidas (Sucos/Café/Água)",
    "EMBALAGEM": "Embalagens",
    "EMBALA POÇOS": "Embalagens",
    "CARTAO": "Fatura Cartão Empresarial",
    "CARTÃO": "Fatura Cartão Empresarial",
    "CARTAO ITAU": "Fatura Cartão Empresarial",
    "IMPOSTO": "Impostos e Encargos",
    "INSS": "Impostos e Encargos",
    "FGTS": "Impostos e Encargos",
    "SEGURO": "Impostos e Encargos",
    "CONTABILIDADE": "Serviços Contábeis",
    "ENTREGA": "Logística (Entregas/Frete/Viagens)",
    "MOTO": "Logística (Entregas/Frete/Viagens)",
    "GEOVANA": "Marketing e Diversos",
    "MARKETING": "Marketing e Diversos",
    "CARDAPIO": "Marketing e Diversos",
    "DERICK": "Outros",
    "EXAME ADMISSIONAL": "Pessoal (Salários/Vales/Extras)",
    "PAMELA": "Pessoal (Salários/Vales/Extras)",
    "UNIFORME": "Outros",
}

def classify_pocos_nov(categoria, descricao):
    c = (categoria or "").upper().strip()
    d = (descricao or "").upper().strip()
    if "POUSO ALEGRE" in c or "POUSO ALEGRE" in d:
        return POCOS_INVEST
    if "ARAXA" in c or "ARAXA" in d or "ARAXÁ" in c or "ARAXÁ" in d:
        return ARAXA_INVEST
    if c == "GRANCOFFE":
        if "MAQUINA" in d:
            return "Manutenção e Estrutura Diversos"
        return "Bebidas (Sucos/Café/Água)"
    return POCOS_MAP.get(c, "Outros")
