import pandas as pd


# Microatividade 1: Exibir dados do arquivo dados.csv
print('\n========== MICROATIVIDADE 1 ==========\n')


dados = pd.read_csv('dados.csv', sep=';', engine='python', encoding='utf-8') 
print(dados)


# Microatividade 2: Criar um subconjunto de dados sem modificar o conjunto original
print('\n========== MICROATIVIDADE 2 ==========\n')


dados_filtrados = dados[['ID', 'Date', 'Pulse']]
print(dados_filtrados)


# Microatividade 3: Configurar o numero maximo de linhas exibidas no console
print('\n========== MICROATIVIDADE 3 ==========\n')


pd.set_option('display.max_rows', 9999)
print(dados.to_string())


# Microativdade 4: Exibir as primeiras e ultimas N linhas do conjunto de dados
print('\n========== MICROATIVIDADE 4 ==========\n')


dados_inicio = dados.head(10)
print('Primeiras 10 linhas:')
print(dados_inicio)

dados_fim = dados.tail(10)
print('\n Ultimas 10 linhas:')
print(dados_fim)


# Microatividade 5: Exibir informaçoes gerais dos dados
print('\n========== MICROATIVIDADE 5 ==========\n')


dados.info()
