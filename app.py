import streamlit as st
from PIL import Image

st.set_page_config(page_title="Blazer Double Analyzer", page_icon="🔴", layout="centered")

st.title("🔴 Blazer Double Vision Analyzer")
st.subheader("Faça o upload do seu print para analisar as cores")

arquivo_upload = st.file_uploader("Selecione o print da tela do Double", type=["jpg", "jpeg", "png"])

if arquivo_upload is not None:
    imagem = Image.open(arquivo_upload)
    st.image(imagem, caption="Print carregado!", use_container_width=True)
    
    largura, altura = imagem.size
    rgb_img = imagem.convert('RGB')
    
    # Coordenadas baseadas no formato padrão do print
    x_alvo = int(largura * 0.11)
    y_alvo = int(altura * 0.23)
    
    r, g, b = rgb_img.getpixel((x_alvo, y_alvo))
    
    st.write("---")
    st.subheader("📊 Resultado da Análise")
    
    cor_detectada = "Inconclusiva"
    sinal_g1 = "Aguardar"
    
    if r > 180 and g < 60 and b < 60:
        cor_detectada = "Vermelho 🔴"
        sinal_g1 = "Preto ⚫"
    elif r < 60 and g < 60 and b < 75:
        cor_detectada = "Preto ⚫"
        sinal_g1 = "Vermelho 🔴"
    elif r > 210 and g > 210 and b > 210:
        cor_detectada = "Branco ⚪"
        sinal_g1 = "Aguardar ⏳"
    
    st.metric(label="Última Cor Identificada", value=cor_detectada)
    st.success(f"🎯 **Sugestão de Entrada (Até G1):** {sinal_g1}")
    st.warning("⚠️ **Aviso:** Resultados passados não garantem resultados futuros devido à aleatoriedade do sistema.")
