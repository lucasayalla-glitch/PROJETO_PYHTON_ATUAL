# gerar_e_salvar_csv.py

from faker import Faker
import pandas as pd
import os

# Define o nome do arquivo de saída
NOME_ARQUIVO_CSV = "personas_faker.csv"
NUMERO_PERSONAS = 10

# 1. REQUISITO: Uma função para criar personas (nome, cidade, idade)
def criar_persona(fake_generator):
    """Gera um dicionário contendo nome, cidade e idade fictícios."""
    persona = {
        "Nome": fake_generator.name(),
        "Cidade": fake_generator.city(),
        "Idade": fake_generator.random_int(min=18, max=99),
    }
    return persona

def gerar_e_salvar_dados():
    fake = Faker('pt_BR') 
    
    lista_de_personas = []
    
    # Gera o número definido de personas
    for i in range(NUMERO_PERSONAS):
        persona = criar_persona(fake)
        lista_de_personas.append(persona)
        print(f"Gerando persona {i + 1}/{NUMERO_PERSONAS}: {persona['Nome']}")
        
    # 2. REQUISITO: Salve os dados dessas personas em um arquivo CSV
    
    # Converte a lista de dicionários para um DataFrame do Pandas
    df = pd.DataFrame(lista_de_personas)
    
    # Salva o DataFrame no arquivo CSV
    df.to_csv(NOME_ARQUIVO_CSV, index=False, encoding='utf-8')
    
    caminho_completo = os.path.join(os.getcwd(), NOME_ARQUIVO_CSV)
    
    print("\n=============================================")
    print(f"✅ Sucesso! {NUMERO_PERSONAS} personas salvas em:")
    print(f"Arquivo: {NOME_ARQUIVO_CSV}")
    print(f"Caminho: {caminho_completo}")
    print("=============================================")
    
    # Opcional: Mostra as primeiras linhas do DataFrame
    print("\n--- Primeiras 5 linhas do CSV ---")
    print(df.head())

# Executa a função principal
if __name__ == "__main__":
    gerar_e_salvar_dados()