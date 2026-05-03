import pandas as pd
import os

def limpar_dados(input_file, output_file):
    print(f"Lendo {input_file}...")
    # Lendo o arquivo CSV com o separador correto
    # O encoding pode ser utf-8 ou latin1, vamos tentar utf-8 primeiro
    try:
        df = pd.read_csv(input_file, sep=';', encoding='utf-8', decimal=',')
    except UnicodeDecodeError:
        df = pd.read_csv(input_file, sep=';', encoding='latin1', decimal=',')
    
    print(f"Filtrando dados para o Amazonas (AM)...")
    # Filtrando apenas para o estado do Amazonas
    df_am = df[df['UF'] == 'AM'].copy()
    
    print(f"Convertendo datas...")
    # Convertendo a coluna Data de YYYYMMDD para datetime
    df_am['Data'] = pd.to_datetime(df_am['Data'].astype(str), format='%Y%m%d')
    
    # Verificando se há valores nulos
    nulos = df_am.isnull().sum().sum()
    if nulos > 0:
        print(f"Removendo {nulos} valores nulos...")
        df_am = df_am.dropna()
    
    print(f"Salvando dados limpos em {output_file}...")
    df_am.to_csv(output_file, index=False, sep=';', encoding='utf-8')
    print("Concluído!")

if __name__ == "__main__":
    input_csv = 'data/Dados brutos.csv'
    output_csv = 'data/Dados_amazonas_limpos.csv'
    limpar_dados(input_csv, output_csv)
