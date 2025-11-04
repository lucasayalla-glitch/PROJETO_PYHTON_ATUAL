# criar_persona.py

from faker import Faker

def criar_persona():
    # Inicializa o Faker com o local (Português do Brasil)
    # Isso garante que nomes e endereços sejam brasileiros.
    fake = Faker('pt_BR') 
    
    # Gera dados para uma "persona"
    persona = {
        "Nome Completo": fake.name(),
        "Idade": fake.random_int(min=18, max=80), # Idade entre 18 e 80
        "Profissão": fake.job(),
        "Email": fake.email(),
        "Telefone": fake.phone_number(),
        "Endereço Completo": fake.address(),
        "CPF": fake.cpf(), # CPF válido (fictício)
        "Empresa Atual": fake.company(),
    }
    
    print("--- 👤 Nova Persona Fictícia Criada ---")
    for chave, valor in persona.items():
        print(f"{chave.ljust(20)}: {valor}")
    print("---------------------------------------")

# Executa a função
criar_persona()