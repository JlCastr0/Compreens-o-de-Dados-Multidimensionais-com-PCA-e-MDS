# Análise de Dados Energéticos do Amazonas 🌳⚡

Este projeto realiza uma análise exploratória profunda dos dados de consumo de energia elétrica no estado do Amazonas, utilizando técnicas de Ciência de Dados e Redução de Dimensionalidade (PCA e MDS).

## 📂 Estrutura do Projeto

A organização das pastas facilita a manutenção e a clareza do fluxo de trabalho:

- **`data/`**: Contém o dataset original (`Dados brutos.csv`) e o dataset filtrado e limpo (`Dados_amazonas_limpos.csv`).
- **`scripts/`**: Códigos Python para processamento e análise.
  - `limpar_dados.py`: Filtra e padroniza os dados históricos.
  - `analisar_dados.py`: Gera estatísticas descritivas históricas.
  - `limpar_samp.py`: Processa o dataset detalhado de 2025 (SAMP).
  - `analisar_samp.py`: Extrai métricas de receita, impostos e GD para 2025.
  - `atividade_pca_mds.py`: Executa a análise multidimensional.
- **`outputs/`**: Relatórios e Apresentações.
  - `apresentacao_amazonas_v2_final.pptx`: Slide Deck acadêmico completo com João Lucas e Eduarda.
  - `relatorio_final_amazonas.txt`: Documento consolidado com análise visual e estratégica.
  - `resumo_analise.txt`: Sumário executivo histórico.
  - `relatorio_pca_mds.txt`: Detalhes técnicos da redução de dimensionalidade.
- **`visualizacoes/`**: Gráficos e visualizações geradas (`.png`).

---

## 🚀 Como Executar

Os scripts devem ser executados a partir da **raiz do projeto**:

1. **Processamento Histórico (2011-2024):**
   - `python scripts/limpar_dados.py`
   - `python scripts/analisar_dados.py`

2. **Processamento Detalhado (SAMP 2025):**
   - `python scripts/limpar_samp.py`
   - `python scripts/analisar_samp.py`

3. **Análise Multidimensional:**
   - `python scripts/atividade_pca_mds.py`

---

## 📊 Resultados e Insights

### 1. Perfil Histórico (2011-2024)
*   **Total Histórico:** ~87,7 Milhões de MWh.
*   **Setores Dominantes:** Residencial (33,18%) e Industrial (28,53%).
*   **Dualidade Regional:** O Amazonas possui uma dependência massiva de **Sistemas Isolados (31,43%)**.

### 2. Visão Detalhada 2025 (SAMP - Amazonas Energia)
A análise do arquivo `samp-2025.csv` revelou dados financeiros e técnicos cruciais para o ano de 2025:
*   **Consumo Anual:** ~402 GWh.
*   **Força da Geração Distribuída (GD):** Foram compensados **190 GWh** via GD, evidenciando a rápida adoção de energia solar na região Norte.
*   **Carga Tributária:** Arrecadação expressiva de **ICMS (R$ 33,9M)** e **COFINS (R$ 23,4M)** através da fatura de energia.
*   **Base de Clientes:** Média de **1,05 milhão** de consumidores ativos por mês.

### 3. PCA e MDS (95,09% de Variância Explicada)
*   **PCA:** Mostrou que o consumo Comercial e Industrial (PC1) explica a maior parte da variação, enquanto o consumo Rural e a expansão da rede (PC2) formam a segunda dimensão mais importante.
*   **MDS:** Confirmou que a "assinatura energética" de Manaus é estatisticamente distinta das cidades do interior.

---

## 📝 Respostas às Perguntas Roteadoras

**1. Qual é o problema investigado no projeto?**
Investigamos a dinâmica do consumo de energia no Amazonas, focando em entender as diferenças estruturais entre o Sistema Interligado Nacional (que atende Manaus e arredores) e os Sistemas Isolados (que atendem o interior através de térmicas locais).

**2. Quais features foram selecionadas?**
Selecionamos 6 variáveis numéricas: Consumo Residencial, Industrial, Comercial, Poder Público, Rural e o Total de Consumidores.

**3. Que padrões vocês esperavam encontrar antes da análise?**
Esperávamos que houvesse uma separação clara baseada no volume de consumo (escala), onde o SIN estaria isolado devido à presença do Polo Industrial de Manaus.

**4. O PCA revelou agrupamentos, tendências ou outliers?**
Sim, o PCA revelou dois agrupamentos distintos baseados no 'Sistema'. Também mostrou uma tendência de crescimento ao longo do tempo (pontos se movendo ao longo dos eixos conforme os anos passam).

**5. Quais variáveis mais influenciaram os primeiros componentes principais?**
O **PC1** foi dominado pelo consumo Comercial e Industrial (atividade econômica urbana). O **PC2** foi dominado pelo consumo Rural e pelo número total de consumidores (expansão da rede).

**6. A variância explicada pelos dois primeiros componentes foi suficiente para uma boa visualização?**
Sim, extraordinária. Alcançamos **95,09%** de variância explicada, o que significa que quase nenhuma informação relevante foi perdida ao reduzir de 6 para 2 dimensões.

**7. O MDS revelou registros semelhantes ou grupos de registros?**
Sim, o MDS agrupou registros por Sistema. Os registros do SIN ficaram mais compactos, enquanto os Sistemas Isolados mostraram maior dispersão, indicando que o perfil de consumo no interior varia mais mês a mês.

**8. Os padrões do MDS foram parecidos com os padrões do PCA?**
Sim, ambos os métodos validaram a separação por Sistema, confirmando que a diferença entre capital e interior é o fator estrutural mais forte no dataset.

**9. Alguma categoria ficou visualmente separada no gráfico?**
Sim, os 'Sistemas Isolados' e o 'Norte Interligado' formam nuvens de pontos completamente distintas nos dois gráficos.

**10. Foram encontrados outliers? O que explica esses outliers nos dados originais?**
Sim, picos de consumo em meses de calor extremo (Verão Amazônico) aparecem como pontos afastados da massa principal, especialmente no Sistema Interligado onde o uso de ar-condicionado é massivo.

**11. Os padrões observados fazem sentido no contexto do projeto?**
Totalmente. Eles refletem a realidade geográfica do Amazonas: uma capital industrializada e populosa versus um interior com grande dispersão e peso relevante do setor rural.

**12. Existe algum risco de interpretar incorretamente os gráficos?**
Sim, o risco é achar que a distância vertical e horizontal têm o mesmo peso. No PCA, o eixo X (PC1) explica 83% da variância, sendo muito mais "importante" que o eixo Y (PC2).

**13. O PCA poderia ser usado para reduzir features em um modelo?**
Sim. Poderíamos substituir as 6 variáveis originais pelos 2 componentes principais em um modelo de regressão ou previsão de demanda sem perder precisão.

**14. O MDS seria mais adequado para visualização ou para redução de features?**
O MDS é mais adequado para **visualização**, pois foca em preservar as distâncias e semelhanças, enquanto o PCA é tecnicamente superior para redução de features em modelos matemáticos.

**15. O que foi aprendido sobre o dataset após aplicar os dois métodos?**
Aprendemos que o Amazonas possui dois perfis energéticos distintos que não podem ser analisados como uma média única. Modelos de previsão para o estado devem considerar o SIN e os Sistemas Isolados como entidades separadas.

---
**Desenvolvido para a disciplina de Ciência de Dados.**
