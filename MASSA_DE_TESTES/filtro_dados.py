# filtro_dados.py

import pandas as pd
import io

# --- 1. SIMULAÇÃO DE CRIAÇÃO DO ARQUIVO CSV ---
# (Isso garante que o código não falhe se o arquivo ainda não existir no seu ambiente)

csv_data = """
ID,Nome,Idade,Renda
1,Alice,35,4500
2,Bruno,42,6500
3,Carla,28,18000
4,Daniel,55,25000
5,Erica,40,4900
6,Felipe,61,8000
7,Giovana,33,12000
8,Henrique,50,3000
"""
nome_arquivo = "dados_ficticios.csv"
with open(nome_arquivo, 'w', encoding='utf-8') as f:
    f.write(csv_data.strip())
print(f"✅ Arquivo '{nome_arquivo}' criado/atualizado para simulação.")

# --- 2. LEITURA E CRIAÇÃO DO DATAFRAME (df) ---

# Criação do DataFrame a partir do arquivo CSV
try:
    df = pd.read_csv(nome_arquivo)
    print("\n--- DataFrame (df) Original Criado ---")
    print(df)
except FileNotFoundError:
    print(f"\n❌ ERRO: O arquivo {nome_arquivo} não foi encontrado.")
    exit()

# --- 3. FILTROS SOLICITADOS ---

# Critério 1: Idade maior que 40 anos
print("\n--- 1. Pessoas com Idade > 40 Anos ---")
filtro_idade = df[df['Idade'] > 40]
print(filtro_idade)

# Critério 2: Renda maior que 5.000 (e idade <= 40 para não repetir os do filtro 1)
print("\n--- 2. Pessoas com Renda > R$ 5.000 (Incluindo todas as idades) ---")
filtro_renda_5k = df[df['Renda'] > 5000]
print(filtro_renda_5k)

# Critério 3: Renda maior que 15.000
print("\n--- 3. Pessoas com Renda > R$ 15.000 ---")
filtro_renda_15k = df[df['Renda'] > 15000]
print(filtro_renda_15k)