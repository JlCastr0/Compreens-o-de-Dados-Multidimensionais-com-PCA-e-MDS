import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analisar_samp(input_file):
    print(f"Lendo {input_file}...")
    df = pd.read_csv(input_file, sep=';')
    df['DatCompetencia'] = pd.to_datetime(df['DatCompetencia'])
    
    resumo = []
    resumo.append("=== ANÁLISE DETALHADA SAMP 2025 - AMAZONAS ENERGIA ===")
    resumo.append(f"Período: {df['DatCompetencia'].min().strftime('%m/%Y')} a {df['DatCompetencia'].max().strftime('%m/%Y')}")
    resumo.append("\n")

    # 1. Energia Consumida vs Número de Consumidores
    df_consumo = df[df['DscDetalheMercado'] == 'Energia Consumida (kWh)'].groupby('DatCompetencia')['VlrMercado'].sum()
    # Note: 'Número de consumidores' appears with different casing sometimes
    df_num_cons = df[df['DscDetalheMercado'].str.contains('Número de Consumidores', case=False)].groupby('DatCompetencia')['VlrMercado'].sum()
    
    resumo.append("--- Métricas Acumuladas no Período ---")
    resumo.append(f"Energia Consumida Total: {df_consumo.sum():,.2f} kWh")
    resumo.append(f"Média Mensal de Consumidores: {df_num_cons.mean():,.0f}")
    resumo.append("\n")

    # 2. Análise de Impostos
    impostos = ['ICMS (R$)', 'PIS/PASEP (R$)', 'COFINS (R$)', 'PIS/COFINS (R$)']
    resumo.append("--- Arrecadação de Impostos ---")
    for imp in impostos:
        valor = df[df['DscDetalheMercado'] == imp]['VlrMercado'].sum()
        resumo.append(f"{imp}: R$ {valor:,.2f}")
    resumo.append("\n")

    # 3. Geração Distribuída (GD)
    resumo.append("--- Impacto da Geração Distribuída (GD) ---")
    df_gd = df[df['NomTipoMercado'].str.contains('GD', case=False)]
    energia_compensada = df_gd[df_gd['DscDetalheMercado'] == 'Energia compensada (kWh)']['VlrMercado'].sum()
    resumo.append(f"Energia Compensada (GD): {energia_compensada:,.2f} kWh")
    resumo.append("\n")

    # Salvando resumo
    os.makedirs('outputs', exist_ok=True)
    with open('outputs/resumo_samp.txt', 'w', encoding='utf-8') as f:
        f.write("\n".join(resumo))

    # --- VISUALIZAÇÕES ---
    os.makedirs('visualizacoes', exist_ok=True)
    sns.set_theme(style="whitegrid")

    # Gráfico 1: Evolução da Energia Consumida
    plt.figure(figsize=(12, 6))
    df_consumo.plot(kind='line', marker='o', color='orange')
    plt.title('Evolução do Consumo de Energia - Amazonas Energia (SAMP)')
    plt.ylabel('Energia (kWh)')
    plt.xlabel('Mês de Competência')
    plt.savefig('visualizacoes/samp_evolucao_consumo.png')
    plt.close()

    # Gráfico 2: Composição de Receita (Energia vs Demanda vs Outros)
    receitas = df[df['DscDetalheMercado'].str.contains('Receita', case=False)].groupby('DscDetalheMercado')['VlrMercado'].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 8))
    receitas.head(10).plot(kind='barh', color='salmon')
    plt.title('Top 10 Componentes de Receita (Amazonas Energia)')
    plt.xlabel('Valor (R$)')
    plt.tight_layout()
    plt.savefig('visualizacoes/samp_receitas.png')
    plt.close()

    print("Análise SAMP concluída! Arquivos gerados em outputs/ e visualizacoes/")

if __name__ == "__main__":
    analisar_samp('data/samp_amazonas_limpos.csv')
