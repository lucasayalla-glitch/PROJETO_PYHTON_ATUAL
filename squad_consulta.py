# squad_consulta.py

import requests

# REQUISITO: Estrutura de dicionário com nome e CEP de cada integrante
# Usamos uma lista de dicionários para armazenar múltiplos integrantes
squad_integrantes = [
    {
        "nome": "Alice",
        "cep": "01001000"  # Praça da Sé, São Paulo
    },
    {
        "nome": "Bruno",
        "cep": "70040000"  # Esplanada dos Ministérios, Brasília
    },
    {
        "nome": "Carla",
        "cep": "20040003"  # Avenida Rio Branco, Rio de Janeiro (o mesmo do exercício anterior)
    }
]

def consultar_cidade_por_cep(cep):
    """Faz a requisição ao ViaCep e retorna a cidade ou None em caso de falha."""
    cep_limpo = cep.replace('-', '').replace(' ', '') 
    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
    
    try:
        response = requests.get(url, timeout=5) # Adicionando timeout para segurança
        response.raise_for_status() # Lança exceção para status codes 4xx/5xx
        
        dados = response.json()
        
        if dados.get("erro"):
            return "CEP Inválido/Não Encontrado"
        
        return dados.get("localidade") # Retorna o nome da cidade

    except requests.exceptions.RequestException as e:
        print(f"Erro ao consultar CEP {cep}: {e}")
        return "Erro de Conexão"

# REQUISITO: Fazer a requisição e imprimir o nome e a cidade de cada integrante
print("--- Resultado da Consulta ViaCep do Squad ---")
for integrante in squad_integrantes:
    nome = integrante["nome"]
    cep = integrante["cep"]
    
    # Chama a função de requisição
    cidade = consultar_cidade_por_cep(cep)
    
    # Imprime o resultado formatado
    print(f"Nome: {nome} | Cidade: {cidade}")

print("---------------------------------------------")