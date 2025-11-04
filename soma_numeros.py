# soma_numeros.py

def somar(a, b):
    """
    Esta função calcula a soma de dois números.
    
    Args:
        a (float ou int): O primeiro número.
        b (float ou int): O segundo número.
        
    Returns:
        float ou int: A soma dos dois números.
    """
    # A instrução 'return' envia o resultado da soma de volta
    resultado = a + b
    return resultado

# --- Exemplo de Uso ---

# 1. Definir os números
numero1 = 15
numero2 = 7

# 2. Chamar a função 'somar' e armazenar o valor retornado
soma_total = somar(numero1, numero2)

# 3. Imprimir o resultado
print(f"Os números a serem somados são: {numero1} e {numero2}")
print(f"O resultado da soma (retornado pela função) é: {soma_total}")

# Exemplo com outros números:
print("-" * 30)
print(f"A soma de 100 e 50 é: {somar(100, 50)}")