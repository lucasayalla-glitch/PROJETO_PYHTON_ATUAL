# validador_matriculas.py

# 1. Função para verificar par ou ímpar (Reutilizando a lógica do desafio anterior)
def verificar_paridade(matricula):
    """Retorna a cor do grupo baseado na paridade da matrícula."""
    if matricula % 2 == 0:
        return "AZUL (Par)"
    else:
        return "AMARELO (Ímpar)"

def coletar_e_validar_matriculas():
    # Estrutura para armazenar os números de matrícula
    lista_matriculas = []
    
    # REQUISITO: Validador que permite a inserção de dados até ocupar 5 espaços index (0 a 4)
    # Usamos um loop 'while' e verificamos o tamanho da lista (len)
    LIMITE_MATRICULAS = 5
    
    print("--- Coleta de Matrículas (Limite de 5) ---")
    
    while len(lista_matriculas) < LIMITE_MATRICULAS:
        # Pede o número de matrícula ao usuário
        prompt = f"[{len(lista_matriculas) + 1}/{LIMITE_MATRICULAS}] Digite o número da matrícula: "
        entrada = input(prompt).strip()
        
        # Validação da entrada
        if not entrada.isdigit():
            print("❌ Entrada inválida. Por favor, digite apenas números inteiros.")
            continue
            
        matricula = int(entrada)
        
        if matricula <= 0:
            print("❌ Matrícula inválida. O número deve ser positivo.")
            continue
            
        # Adiciona o número de matrícula à lista
        lista_matriculas.append(matricula)
        print(f"✅ Matrícula {matricula} adicionada.")

    print("\n--- Processamento dos Grupos ---")
    
    # REQUISITO: Fazer um laço de repetição para passar todos os números da lista em uma função
    for matricula in lista_matriculas:
        # Chama a função para verificar a paridade
        grupo = verificar_paridade(matricula)
        
        # Imprime o resultado formatado
        print(f"Matrícula {matricula} -> Grupo: {grupo}")

    print("\nColeta e processamento concluídos.")

# Executa a função principal
coletar_e_validar_matriculas()