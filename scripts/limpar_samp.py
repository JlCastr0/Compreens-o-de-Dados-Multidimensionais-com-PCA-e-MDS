import pandas as pd
import os

def limpar_samp(input_file, output_file):
    print(f"Lendo {input_file}...")
    # Lendo o arquivo SAMP com encoding latin1 e decimal ','
    try:
        df = pd.read_csv(input_file, sep=';', encoding='latin1', decimal=',')
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        return

    print(f"Filtrando dados para Amazonas Energia (AME)...")
    df_ame = df[df['SigAgenteDistribuidora'] == 'AME'].copy()
    
    print(f"Convertendo datas...")
    # DatCompetencia parece ser o campo de data relevante para a análise temporal
    df_ame['DatCompetencia'] = pd.to_datetime(df_ame['DatCompetencia'])
    
    print(f"Salvando dados filtrados em {output_file}...")
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    df_ame.to_csv(output_file, index=False, sep=';', encoding='utf-8')
    print("Concluído!")

if __name__ == "__main__":
    input_csv = 'samp-2025.csv'
    output_csv = 'data/samp_amazonas_limpos.csv'
    limpar_samp(input_csv, output_csv)
