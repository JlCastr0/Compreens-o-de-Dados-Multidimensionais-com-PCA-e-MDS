import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.manifold import MDS
from sklearn.preprocessing import StandardScaler
import os

def preparar_dados_multidimensionais(input_file):
    df = pd.read_csv(input_file, sep=';')
    df['Data'] = pd.to_datetime(df['Data'])
    
    pivot_df = df.pivot_table(
        index=['Data', 'Sistema'], 
        columns='Setor Econômico - N1', 
        values='Consumo', 
        aggfunc='sum'
    ).fillna(0)
    
    consumidores_total = df.groupby(['Data', 'Sistema'])['Consumidores'].sum()
    pivot_df['Total_Consumidores'] = consumidores_total
    
    pivot_df = pivot_df.reset_index()
    
    features = [
        'Residencial', 'Industrial', 'Comercial', 
        'Poder Público', 'Rural', 'Total_Consumidores'
    ]
    
    return pivot_df, features

def executar_analise_pca_mds(df_pivot, features):
    X = df_pivot[features]
    y = df_pivot['Sistema']
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    variancia_explicada = pca.explained_variance_ratio_
    componentes_loadings = pd.DataFrame(
        pca.components_.T, 
        columns=['PC1', 'PC2'], 
        index=features
    )
    
    mds = MDS(n_components=2, random_state=42, normalized_stress='auto')
    X_mds = mds.fit_transform(X_scaled)
    
    os.makedirs('visualizacoes', exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    sns.scatterplot(x=X_pca[:, 0], y=X_pca[:, 1], hue=y, ax=ax1, palette='viridis', alpha=0.7)
    ax1.set_title(f'PCA - Variância Explicada: {sum(variancia_explicada)*100:.2f}%')
    ax1.set_xlabel(f'PC1 ({variancia_explicada[0]*100:.1f}%)')
    ax1.set_ylabel(f'PC2 ({variancia_explicada[1]*100:.1f}%)')
    
    sns.scatterplot(x=X_mds[:, 0], y=X_mds[:, 1], hue=y, ax=ax2, palette='viridis', alpha=0.7)
    ax2.set_title(f'MDS (Stress: {mds.stress_:.2f})')
    ax2.set_xlabel('Dimensão 1')
    ax2.set_ylabel('Dimensão 2')
    
    plt.tight_layout()
    plt.savefig('visualizacoes/pca_mds_comparison.png')
    
    os.makedirs('outputs', exist_ok=True)
    with open('outputs/relatorio_pca_mds.txt', 'w', encoding='utf-8') as f:
        f.write("=== RESULTADOS PCA ===\n")
        f.write(f"Variância PC1: {variancia_explicada[0]*100:.2f}%\n")
        f.write(f"Variância PC2: {variancia_explicada[1]*100:.2f}%\n")
        f.write(f"Total Explicado: {sum(variancia_explicada)*100:.2f}%\n\n")
        f.write("Contribuição das Variáveis (Loadings):\n")
        f.write(componentes_loadings.to_string())
        f.write("\n\n=== RESULTADOS MDS ===\n")
        f.write(f"Stress final: {mds.stress_:.2f}\n")

    print("Análise PCA/MDS concluída!")

if __name__ == "__main__":
    df_pivoteado, colunas_num = preparar_dados_multidimensionais('data/Dados_amazonas_limpos.csv')
    executar_analise_pca_mds(df_pivoteado, colunas_num)
