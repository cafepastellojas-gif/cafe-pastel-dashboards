PA_MAP = {
    "SALGADO": "Mercadoria (Salgados/Fornecedores)",
    "MAIONESE CASEIRA": "Mercadoria (Salgados/Fornecedores)",
    "MAIONESE": "Mercadoria (Salgados/Fornecedores)",
    "MASSA": "Mercadoria (Salgados/Fornecedores)",
    "MASSA DE PASTEL": "Mercadoria (Salgados/Fornecedores)",
    "PAO DE QUEIJO": "Mercadoria (Salgados/Fornecedores)",
    "QUEIJO": "Mercadoria (Salgados/Fornecedores)",
    "CAMILE": "Mercadoria (Salgados/Fornecedores)",
    "DOCES": "Mercadoria (Salgados/Fornecedores)",
    "BOLO E DOCES": "Mercadoria (Salgados/Fornecedores)",
    "CONGELADOS": "Mercadoria (Salgados/Fornecedores)",

    "FUNCIONARIO": "Pessoal (Salários/Vales/Extras)",
    "DERICK": "Pessoal (Salários/Vales/Extras)",
    "EXAME ADMISSIONAL": "Pessoal (Salários/Vales/Extras)",

    "SUPERMERCADO": "Insumos Diversos (Supermercado)",

    "ALUGUEL": "Estrutura (Aluguel/Energia/Internet)",
    "ENERGIA": "Estrutura (Aluguel/Energia/Internet)",
    "INTERNET": "Estrutura (Aluguel/Energia/Internet)",
    "SISTEMA": "Estrutura (Aluguel/Energia/Internet)",
    "GAS": "Estrutura (Aluguel/Energia/Internet)",

    "DEDETIZAÇÃO": "Manutenção e Estrutura Diversos",
    "CAÇOLA": "Manutenção e Estrutura Diversos",
    "CACOLA": "Manutenção e Estrutura Diversos",
    "DELLEY": "Manutenção e Estrutura Diversos",
    "DEPOSITO": "Manutenção e Estrutura Diversos",
    "VEDA CALHAS": "Manutenção e Estrutura Diversos",
    "PLACA DE NUMERO": "Manutenção e Estrutura Diversos",
    "CHEQUE": "Manutenção e Estrutura Diversos",
    "EXTENSAO": "Manutenção e Estrutura Diversos",
    "MANUTENÇAO": "Manutenção e Estrutura Diversos",
    "PROLONGADOR": "Manutenção e Estrutura Diversos",
    "TORNEIRA": "Manutenção e Estrutura Diversos",
    "SEGURO DE VIDA": "Manutenção e Estrutura Diversos",

    "AMBEV": "Bebidas (Cerveja/Refrigerante)",
    "COCA COLA": "Bebidas (Cerveja/Refrigerante)",
    "ATILA": "Bebidas (Sucos/Água)",
    "ATILAS": "Bebidas (Sucos/Água)",

    "EMBALAGEM": "Embalagens",

    "CARTAO": "Fatura Cartão Empresarial",
    "CARTÃO": "Fatura Cartão Empresarial",

    "IMPOSTO": "Impostos e Encargos",
    "RECEITA": "Impostos e Encargos",
    "FGTS": "Impostos e Encargos",
    "INSS": "Impostos e Encargos",

    "CONTABILIADE": "Serviços Contábeis",
    "CONTABILIDADES": "Serviços Contábeis",

    "ENTREGA": "Logística (Entregas/Frete/Viagens)",
    "GASOLINA": "Logística (Entregas/Frete/Viagens)",

    "UNIFORMES": "Outros",
    "TOUCAS": "Outros",
    "RECARGA DE CELULAR": "Outros",

    "DIVULGAÇÃO DA VAGA": "Marketing e Diversos",
    "MARKENTIG": "Marketing e Diversos",
    "MARKETING": "Marketing e Diversos",
}

def classify_pa_nov(categoria, descricao):
    c = (categoria or "").upper().strip()
    d = (descricao or "").upper().strip()
    if "ARAXA" in c or "ARAXA" in d or "ARAXÁ" in c or "ARAXÁ" in d:
        return "Investimento — Nova Loja (Araxá)"
    return PA_MAP.get(c, "Outros")
