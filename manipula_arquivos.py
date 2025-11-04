# manipula_arquivos.py

import os

# REQUISITO: Criar uma lista de dados
lista_de_dados = [
    "Nome: Ana, Idade: 28, Cidade: Curitiba",
    "Nome: João, Idade: 35, Cidade: São Paulo",
    "Nome: Maria, Idade: 22, Cidade: Belo Horizonte",
    "Nome: Pedro, Idade: 41, Cidade: Rio de Janeiro"
]

# 1. Definir o nome da nova pasta e o nome do arquivo
NOME_PASTA = "Relatorios_Dados"
NOME_ARQUIVO = "dados_finais.txt"

# O caminho completo onde a nova pasta será criada. 
# os.getcwd() obtém o diretório atual (ex: C:\Users\User\Desktop\dados_ficticios)
diretorio_atual = os.getcwd()
caminho_completo_pasta = os.path.join(diretorio_atual, NOME_PASTA)

print(f"Diretório atual de execução: {diretorio_atual}")

# 2. REQUISITO: Usar a biblioteca OS para interagir com o sistema operacional
# Cria a nova pasta se ela não existir
try:
    if not os.path.exists(caminho_completo_pasta):
        # os.makedirs() cria todos os diretórios necessários no caminho
        os.makedirs(caminho_completo_pasta)
        print(f"✅ Pasta '{NOME_PASTA}' criada com sucesso em: {caminho_completo_pasta}")
    else:
        print(f"Pasta '{NOME_PASTA}' já existe.")

    # 3. Salvar o arquivo de texto (txt) dentro da nova pasta
    caminho_completo_arquivo = os.path.join(caminho_completo_pasta, NOME_ARQUIVO)

    with open(caminho_completo_arquivo, 'w', encoding='utf-8') as arquivo:
        for linha in lista_de_dados:
            arquivo.write(linha + "\n")
    
    print(f"✅ Arquivo '{NOME_ARQUIVO}' salvo com sucesso em: {caminho_completo_pasta}")

except OSError as e:
    print(f"❌ Erro ao interagir com o sistema de arquivos: {e}")