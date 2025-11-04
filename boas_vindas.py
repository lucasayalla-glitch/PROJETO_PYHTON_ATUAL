# boas_vindas.py

def dar_boas_vindas():
    # 1. Lista de nomes específicos (case-insensitive)
    nomes_especiais = ["alice", "bruno", "carla"] 
    
    # 2. Solicita o nome ao usuário
    nome_usuario = input("Digite seu nome para saudação: ").strip() # Remove espaços
    nome_formatado = nome_usuario.capitalize() # Formata a primeira letra para melhor apresentação
    
    # Converte o nome digitado para minúsculo para a checagem
    nome_para_checagem = nome_usuario.lower() 

    # 3. Verifica o nome e imprime a mensagem apropriada
    if nome_para_checagem in nomes_especiais:
        # Saudação especial para os nomes da lista
        print(f"\n🎉 Olá, {nome_formatado}! É um prazer especial ter você aqui! 🎉")
        print("Seja bem-vindo(a) ao nosso projeto!")
        
    elif nome_para_checagem == "admin":
        # Saudação específica para um usuário 'Admin'
        print(f"\n💻 Bem-vindo(a) de volta, Administrador! Acesso prioritário concedido. 💻")

    else:
        # Saudação genérica para qualquer outro nome
        print(f"\nOlá, {nome_formatado}! Seja bem-vindo(a)!")
        print("Fico feliz em ter você aqui.")

# Executa a função
dar_boas_vindas()