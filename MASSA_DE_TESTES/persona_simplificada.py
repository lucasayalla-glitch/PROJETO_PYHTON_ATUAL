# persona_simplificada.py

from faker import Faker

def criar_persona_simplificada():
    # Inicializa o Faker com o local (pt_BR)
    fake = Faker('pt_BR') 
    
    # Gera os dados da persona
    persona = {
        # 1. Nome: usa o método .name()
        "Nome": fake.name(),
        
        # 2. Idade: usa o método .random_int() para gerar um valor aleatório (ex: entre 18 e 99)
        "Idade": fake.random_int(min=18, max=99),
        
        # 3. Cidade: usa o método .city()
        "Cidade": fake.city(),
    }
    
    print("--- 👤 Persona Simplificada ---")
    for chave, valor in persona.items():
        print(f"{chave.ljust(6)}: {valor}")
    print("------------------------------")

# Executa a função
criar_persona_simplificada()