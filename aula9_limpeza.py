import csv,pandas as pd, numpy as np, matplotlib.pyplot as pit

# df = pd.read_csv('treinamento_alunos.csv')
# print(df.head(10))

linhas = []

with open('treinamento_alunos.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6: # Corrige Lucas Ferrão ('850', '00')​
            partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:], columns=linhas[0])

# 1. Nomes de colunas curtos e sem acento​
df.columns = ['id', 'nome', 'data_nasc', 'mensalidade', 'curso']

# 2. Remove espaços (.strip) e corrige escapes '\xc3\xa3' -> 'ã'​
def corrigir_texto(texto):

    texto = str(texto).strip()
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
        texto = texto.encode('latin-1').decode('utf-8')
    return texto

df['nome'] = df['nome'].apply(corrigir_texto)
df['curso'] = df['curso'].apply(corrigir_texto)

# Inicio do tratmento dos valores
def limpar_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:
            texto = texto.replace('.' '').replace(',', '.')
    return texto

# errors= 'coerce' transforma qualquer texto invalido em NaN
df['mensalidade'] = pd.to_numeric(
    df['mensalidade'].apply(limpar_valor), errors='coerce')

df['id'] = pd.to_numeric(df['id'], errors='coerce')

# Inicio do tratamento das datas e dos nulos
df['data_nasc'] = pd.to_datetime(df['data_nasc'], dayfirist=True, format='mixed', errors='coerce')
print('Datas inválidas/vazias:', df['data_nasc'].isna().sum())

df['data_fmt'] = df['data_nasc'].dt.strftime('%d/%m/%Y')
df['data_fmt'] = df['data_fmt'].fillna('DATA INVÁLIDA')

# Média, mediana e distância
media_antes = np.mean(df['mensalidade'])    
mediana_antes = np.median(df['mensalidade'])
dist_antes = (media_antes - mediana_antes) / mediana_antes

print(f'DEPOIS -> MÉDIA: R$ {media_antes:,.2f} ')
print(f'Distância: {distancia_antes * 100:.2f}%')

df = df.drop_duplicates(subset=['nome', 'data_nasc', 'mensalidade', 'curso'])
df_limpo = df[df['mensalidade'] < 50000].copy()

media_dps = np.mean(df_limpo['mensalidade'])
mediana_dps = np.median(df_limpo['mensalidade'])
distancia_dps = (media_dps - media_dps)/ mediana_dps

print(f'DEPOIS -> mÉDIA: R$ {media_dps:,.2f} ')
print(f'Distância: {distancia_dps * 100:.2f}%')



