# consulta_cep.py

import requests

def consultar_cep(cep_numero):
    # A URL do ViaCep segue o padrão: https://viacep.com.br/ws/SEU_CEP/json/
    url = f"https://viacep.com.br/ws/{cep_numero}/json/"
    
    print(f"Buscando informações para o CEP: {cep_numero}...")
    
    try:
        # Fazendo a requisição HTTP GET
        response = requests.get(url)

        # Verificando se a requisição foi bem-sucedida (status code 200)
        if response.status_code == 200:
            # Converte o corpo da resposta de JSON para um dicionário Python
            dados = response.json()
            
            # O ViaCep retorna um campo 'erro' se o CEP for inválido, mesmo com status 200
            if "erro" in dados:
                print("❌ CEP não encontrado ou inválido.")
                return
            
            print("\n✅ Requisição bem-sucedida! Detalhes do Endereço:")
            print(f"CEP: {dados.get('cep')}")
            print(f"Logradouro: {dados.get('logradouro')}")
            print(f"Bairro: {dados.get('bairro')}")
            print(f"Cidade/UF: {dados.get('localidade')}/{dados.get('uf')}")
        else:
            print(f"❌ Erro na requisição. Status Code: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"Ocorreu um erro de conexão: {e}")

# CEP para teste (pode ser qualquer CEP válido de 8 dígitos sem traço)
cep_para_consulta = "20040003" 
consultar_cep(cep_para_consulta)