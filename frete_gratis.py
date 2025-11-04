# frete_gratis.py

import requests
import sys

# 1. REQUISITO: Lista de UFs elegíveis (Norte e Nordeste)
# Conjuntos (set) são mais eficientes para checagem rápida (uf in REGIOES_NORTE_NORDESTE)
REGIOES_NORTE_NORDESTE = {
    'AC', 'AM', 'AP', 'PA', 'RO', 'RR', 'TO',  # Norte
    'AL', 'BA', 'CE', 'MA', 'PB', 'PE', 'PI', 'RN', 'SE'  # Nordeste
}

def consultar_cep(cep_numero):
    """Faz a requisição ao ViaCep e retorna a UF ou None em caso de falha."""
    cep_limpo = cep_numero.replace('-', '').replace(' ', '') 
    
    if len(cep_limpo) != 8 or not cep_limpo.isdigit():
        print("❌ CEP inválido. Por favor, digite 8 dígitos numéricos.")
        return None

    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() 
        
        dados = response.json()
        
        if dados.get("erro"):
            print("❌ CEP não encontrado na base de dados do ViaCep.")
            return None
        
        # Retorna a UF em maiúsculas (ViaCep já retorna em maiúsculas)
        return dados.get("uf") 

    except requests.exceptions.RequestException as e:
        print(f"❌ Erro de conexão ao consultar o ViaCep: {e}")
        return None

def verificar_frete_gratis():
    """Analisa o CEP inserido e determina a elegibilidade para frete grátis."""
    print("--- Verificador de Frete Grátis Loja Joga Junto ---")
    
    cep_digitado = input("Digite o CEP para verificar a elegibilidade (apenas números): ")
    
    uf_destino = consultar_cep(cep_digitado)
    
    if uf_destino is None:
        return # Encerra se a consulta falhou ou o CEP é inválido

    # REQUISITO: Determinar se o CEP é elegível para frete grátis
    if uf_destino in REGIOES_NORTE_NORDESTE:
        # Elegível (Norte ou Nordeste)
        print(f"\n🎉 FRETE GRÁTIS! 🎉")
        print(f"O CEP pertence ao estado {uf_destino}, que está nas regiões Norte/Nordeste.")
    else:
        # Não elegível (Sul, Sudeste ou Centro-Oeste)
        print(f"\n🚚 Frete Cobrado.")
        print(f"O CEP pertence ao estado {uf_destino}. A política de frete grátis é válida apenas para Norte e Nordeste.")

# Executa a função principal
if __name__ == "__main__":
    # Garante que a dependência requests está instalada, caso contrário, encerra.
    try:
        import requests
    except ImportError:
        print("Erro: A biblioteca 'requests' não está instalada no ambiente virtual (pvenv).")
        print("Por favor, execute: .\\pvenv\\Scripts\\pip install requests")
        sys.exit(1) # Encerra o programa com código de erro

    verificar_frete_gratis()