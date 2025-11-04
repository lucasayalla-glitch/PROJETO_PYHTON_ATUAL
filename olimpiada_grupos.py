# olimpiada_grupos.py

def determinar_grupo():
    """
    Solicita o número de matrícula ao aluno e determina seu grupo (Azul ou Amarelo)
    baseado na paridade do número.
    """
    
    while True:
        try:
            # 1. Solicita o número de matrícula ao usuário (simulando a catraca)
            entrada = input("Digite o número da sua matrícula para saber seu grupo (ou 'sair' para encerrar): ")
            
            if entrada.lower() == 'sair':
                print("Obrigado por participar! Evento encerrado.")
                return

            # Converte a entrada para um número inteiro
            matricula = int(entrada)
            
            # Garante que o número é positivo, como esperado em matrículas
            if matricula <= 0:
                print("Matrícula inválida. Por favor, digite um número positivo.")
                continue

            # 2. DESAFIO: Função para retornar se o número é par ou ímpar
            # O operador módulo (%) retorna o resto da divisão. 
            # Se o resto da divisão por 2 for 0, o número é PAR.
            if matricula % 2 == 0:
                # REQUISITO: Número de matrícula par (Time Azul)
                print("\n===============================")
                print(" VOCÊ ESTÁ NO TIME AZUL")
                print("===============================\n")
            else:
                # REQUISITO: Número de matrícula ímpar (Time Amarelo)
                print("\n===============================")
                print(" VOCÊ ESTÁ NO TIME AMARELO")
                print("===============================\n")
                
            # Sai do loop após uma entrada válida
            break 
            
        except ValueError:
            # Captura erros se o usuário digitar algo que não é um número
            print("Entrada inválida. Por favor, digite apenas números inteiros para a matrícula.")

# Executa a função
determinar_grupo()