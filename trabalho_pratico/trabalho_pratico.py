import pandas as pd

dados = pd.read_csv('dados.csv', sep=';', engine='python', encoding='utf-8')

print('\n ==== Informações gerais dos dados: ====')
dados.info()



dados_inicio = dados.head(10)
print('\n ==== Primeiras 10 linhas: ====')
print(dados_inicio)

dados_fim = dados.tail(10)
print('\n ==== Ultimas 10 linhas: ====')
print(dados_fim)



dados_copia = dados.copy()
dados_copia['Calories'] = dados_copia['Calories'].fillna(0)

print('\n ==== Dados nulos substituidos por 0 na coluna "Calories": ====')
print(dados_copia)



dados_copia['Date'] = dados_copia['Date'].fillna('1900/01/01')

print('\n ==== Dados nulos substituidos por "1900/01/01" na coluna "Date": ====')
print(dados_copia)

# erro da conversão
# dados_copia['Date'] = pd.to_datetime(dados_copia['Date'])



dados_copia['Date'] = dados_copia['Date'].replace('1900/01/01', float('NaN'))
print('\n ==== Nulos substituidos por NaN na coluna "Date": ====')
print(dados_copia)

# erro da conversão
# dados_copia['Date'] = pd.to_datetime(dados_copia['Date'])



dados_copia['Date'] = dados_copia['Date'].replace('20201226', pd.to_datetime('20201226', format='%Y%m%d'))
dados_copia['Date'] = pd.to_datetime(dados_copia['Date'])

print('\n ==== Datas convertidas para o tipo datetime: ====')
print(dados_copia)




dados_copia = dados_copia.dropna(subset=['Date'])

print('\n ==== Conjunto de dados finais: ====')
print(dados_copia)
