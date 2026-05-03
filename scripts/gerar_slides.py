from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import os

def adicionar_slide_titulo(prs, titulo, subtitulo):
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = titulo
    slide.placeholders[1].text = subtitulo

def adicionar_slide_texto(prs, titulo, lista_pontos):
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = titulo
    tf = slide.placeholders[1].text_frame
    tf.word_wrap = True
    for i, ponto in enumerate(lista_pontos):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = ponto
        p.level = 0

def adicionar_slide_imagem(prs, titulo, imagem_path, analise):
    slide_layout = prs.slide_layouts[5] # Layout apenas título
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = titulo
    
    if os.path.exists(imagem_path):
        # Largura total slide é 10 polegadas
        width = Inches(6)
        left = (Inches(10) - width) / 2
        top = Inches(1.5)
        slide.shapes.add_picture(imagem_path, left, top, width=width)
        
        # Adicionar análise abaixo da imagem
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(1.5))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = analise
        p.font.size = Pt(16)
        p.alignment = PP_ALIGN.CENTER

def criar_apresentacao_completa():
    prs = Presentation()

    # 1. Capa
    adicionar_slide_titulo(prs, "Análise Energética do Amazonas", 
                         "Alunos: João Lucas Noronha de Castro e Eduarda Souza da Silva\nDisciplina: Ciência de Dados")

    # 2. Definição do Problema
    adicionar_slide_texto(prs, "Definição do Problema", [
        "O Amazonas possui uma matriz energética complexa e dual.",
        "O desafio é compreender a diferença estrutural entre a capital (SIN) e o interior (Sistemas Isolados).",
        "Analisar como fatores econômicos, sazonais e novas tecnologias (Solar) impactam o estado.",
        "Investigar se é possível simplificar as variáveis de consumo mantendo a fidelidade dos dados."
    ])

    # 3. Origem dos Dados
    adicionar_slide_texto(prs, "Metodologia e Origem dos Dados", [
        "Dataset Histórico: Dados de consumo por classe (2011-2024).",
        "Dataset SAMP 2025: Dados detalhados da Amazonas Energia (Receitas, GD, Impostos).",
        "Ferramentas: Python (Pandas, Scikit-learn, Matplotlib)."
    ])

    # 4. Definições Teóricas
    adicionar_slide_texto(prs, "Fundamentação Teórica", [
        "PCA (Principal Component Analysis): Reduz dimensionalidade criando variáveis que capturam a maior variância.",
        "MDS (Multidimensional Scaling): Projeta dados em baixa dimensão preservando distâncias e similaridades."
    ])

    # 5. Limpeza e Processamento
    adicionar_slide_texto(prs, "Limpeza e Preparação dos Dados", [
        "Tratamento de Encodings e separadores decimais (vírgula).",
        "Filtragem específica para a UF 'AM' e Distribuidora 'AME'.",
        "Padronização via StandardScaler: Essencial para PCA e MDS.",
        "Snippet: df_am = df[df['UF'] == 'AM'].copy()"
    ])

    # 6. Análises Gráficas (Centralizadas)
    adicionar_slide_imagem(prs, "Evolução Histórica do Consumo", 'visualizacoes/evolucao_consumo.png', 
                          "Análise: Crescimento contínuo atingindo 87,7M MWh. Reflete a expansão da rede e o aumento populacional no estado.")
    
    adicionar_slide_imagem(prs, "Consumo por Setor", 'visualizacoes/consumo_setores.png', 
                          "Análise: O setor Residencial (33%) e Industrial (28%) são os motores do consumo. O setor Rural ainda possui baixa representatividade em MWh.")
    
    adicionar_slide_imagem(prs, "PCA vs MDS", 'visualizacoes/pca_mds_comparison.png', 
                          "Análise: Com 95% de variância explicada, os gráficos provam que o SIN e os Sistemas Isolados são realidades estatísticas distintas.")

    adicionar_slide_imagem(prs, "Impacto Financeiro e Solar (2025)", 'visualizacoes/samp_receitas.png', 
                          "Análise: A Geração Solar (GD) já compensa 190 GWh, indicando uma mudança de paradigma energético no estado.")

    # 7. Atitudes e Recomendações
    adicionar_slide_texto(prs, "Atitudes Baseadas nos Dados", [
        "1. Priorizar Mini-redes Solares no Interior.",
        "2. Incentivar Eficiência Térmica em Manaus para mitigar picos no Verão Amazônico.",
        "3. Aplicar Planejamento de Rede Diferenciado (Smart Grid vs Off-grid).",
        "4. Utilizar PCA para simplificar modelos de previsão de carga."
    ])

    # Salvar
    os.makedirs('outputs', exist_ok=True)
    prs.save('outputs/apresentacao_amazonas_v2_final.pptx')
    print("Apresentação gerada: outputs/apresentacao_amazonas_v2_final.pptx")

if __name__ == "__main__":
    criar_apresentacao_completa()
