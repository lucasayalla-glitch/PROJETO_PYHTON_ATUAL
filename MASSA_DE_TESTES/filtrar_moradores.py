# filtrar_moradores.py

# 1. Lista de dados com Nome, Idade e Cidade, conforme os requisitos
dados_moradores = [
    # 3 pessoas de Recife
    {"nome": "Maria", "idade": 30, "cidade": "Recife"},
    {"nome": "João", "idade": 25, "cidade": "Recife"},
    {"nome": "Carla", "idade": 45, "cidade": "Recife"},
    
    # 2 pessoas de Salvador
    {"nome": "Bruno", "idade": 32, "cidade": "Salvador"},
    {"nome": "Alice", "idade": 28, "cidade": "Salvador"},
    
    # 1 pessoa de São Paulo
    {"nome": "Felipe", "idade": 50, "cidade": "São Paulo"},
    
    # 1 pessoa de Manaus
    {"nome": "Lia", "idade": 21, "cidade": "Manaus"},
]

print("--- 1. Lista Completa de Moradores ---")
for morador in dados_moradores:
    print(f"Nome: {morador['nome']}, Idade: {morador['idade']}, Cidade: {morador['cidade']}")

# 2. Filtrar os dados para exibir apenas os moradores de Recife
print("\n--- 2. Moradores de Recife (Dados Filtrados) ---")

# Criamos uma lista para armazenar os moradores filtrados (opcional, mas boa prática)
moradores_recife = []

# Iteração sobre a lista completa para realizar a filtragem
for morador in dados_moradores:
    # Verifica a condição: a cidade deve ser 'Recife'
    if morador['cidade'].lower() == 'recife':
        
        # Adiciona à nova lista
        moradores_recife.append(morador)
        
        # Exibe o resultado na tela
        print(f"✅ Nome: {morador['nome']} | Idade: {morador['idade']}")

# Exemplo de resumo final
print(f"\nTotal de moradores de Recife encontrados: {len(moradores_recife)}")