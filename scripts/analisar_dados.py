import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analisar_dados(input_file):
    print(f"Lendo {input_file}...")
    df = pd.read_csv(input_file, sep=';')
    df['Data'] = pd.to_datetime(df['Data'])
    
    # 1. Resumo Geral
    consumo_total = df['Consumo'].sum()
    consumidores_total = df['Consumidores'].sum()
    
    resumo = []
    resumo.append("=== RESUMO GERAL DA ANÁLISE (AMAZONAS) ===")
    resumo.append(f"Consumo Total Histórico: {consumo_total:,.2f} MWh")
    resumo.append(f"Total de Unidades Consumidoras: {consumidores_total:,.0f}")
    resumo.append(f"Período: {df['Data'].min().strftime('%m/%Y')} a {df['Data'].max().strftime('%m/%Y')}")
    resumo.append("\n")

    # 2. Segmentação por Setor Econômico
    resumo.append("--- Consumo por Setor Econômico (N1) ---")
    setor_stats = df.groupby('Setor Econômico - N1')['Consumo'].sum().sort_values(ascending=False)
    for setor, valor in setor_stats.items():
        percent = (valor / consumo_total) * 100
        resumo.append(f"{setor}: {valor:,.2f} MWh ({percent:.2f}%)")
    resumo.append("\n")

    # 3. Cativo vs Livre
    resumo.append("--- Modelo de Contratação ---")
    tipo_stats = df.groupby('TipoConsumidor')['Consumo'].sum()
    for tipo, valor in tipo_stats.items():
        percent = (valor / consumo_total) * 100
        resumo.append(f"{tipo}: {valor:,.2f} MWh ({percent:.2f}%)")
    resumo.append("\n")

    # 4. Sistemas Isolados vs Interligado (Norte Interligado)
    resumo.append("--- Sistemas Isolados vs SIN ---")
    sistema_stats = df.groupby('Sistema')['Consumo'].sum()
    for sistema, valor in sistema_stats.items():
        percent = (valor / consumo_total) * 100
        resumo.append(f"{sistema}: {valor:,.2f} MWh ({percent:.2f}%)")
    resumo.append("\n")

    # Salvando o resumo em arquivo
    os.makedirs('outputs', exist_ok=True)
    with open('outputs/resumo_analise.txt', 'w', encoding='utf-8') as f:
        f.write("\n".join(resumo))
    
    print("Gerando gráficos...")
    os.makedirs('visualizacoes', exist_ok=True)
    sns.set_theme(style="whitegrid")

    # Gráfico 1: Evolução Histórica do Consumo
    df['Ano'] = df['Data'].dt.year
    evolucao_anual = df.groupby('Ano')['Consumo'].sum()
    plt.figure(figsize=(12, 6))
    evolucao_anual.plot(kind='line', marker='o', color='teal')
    plt.title('Evolução do Consumo de Energia no Amazonas (Anual)')
    plt.ylabel('Consumo (MWh)')
    plt.xlabel('Ano')
    plt.grid(True)
    plt.savefig('visualizacoes/evolucao_consumo.png')
    plt.close()

    # Gráfico 2: Consumo por Setor
    plt.figure(figsize=(10, 6))
    setor_stats.plot(kind='bar', color='skyblue')
    plt.title('Consumo de Energia por Setor Econômico no Amazonas')
    plt.ylabel('Consumo (MWh)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('visualizacoes/consumo_setores.png')
    plt.close()

    # Gráfico 3: Sistemas Isolados vs SIN
    recent_years = df['Data'].dt.year.max() - 5
    df_recent = df[df['Data'].dt.year >= recent_years].copy()
    sazonalidade = df_recent.groupby(['Data', 'Sistema'])['Consumo'].sum().unstack()
    plt.figure(figsize=(14, 7))
    sazonalidade.plot(ax=plt.gca())
    plt.title('Sazonalidade do Consumo: Sistemas Isolados vs SIN (Últimos 5 anos)')
    plt.ylabel('Consumo (MWh)')
    plt.xlabel('Data')
    plt.legend(title='Sistema')
    plt.savefig('visualizacoes/sazonalidade_sistemas.png')
    plt.close()

    print("Análise concluída!")

if __name__ == "__main__":
    analisar_dados('data/Dados_amazonas_limpos.csv')
