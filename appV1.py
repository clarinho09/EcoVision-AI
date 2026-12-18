
import streamlit as st  # streamlit = interface gráfica
from PIL import Image # PIL/pillow serve para abrir e processar imagens

# Configuração da página (aba de cima do navegador)
st.set_page_config(
    page_title="EcoVisionAI",
    page_icon="🌱",
    layout="wide"
)

# Título e apresentação
st.title("🌱 EcoVisionAI")

st.subheader(
    "Inteligência Artificial ao serviço do ambiente"
)

st.write(
    """
    O EcoVisionAI é uma aplicação que pretende utilizar
    Inteligência Artificial para identificar possíveis
    problemas ambientais através de imagens.
    """
)

st.divider() # separador visual

# Secção de carregamento    
st.header("📷 Analisar uma imagem")

st.write(
    "Carrega uma fotografia de uma zona que pretendes analisar."
)

imagem = st.file_uploader(
    "Escolhe uma imagem",
    type=["jpg", "jpeg", "png"]
)

# Seleção do ambiente
ambiente = st.selectbox(
    "Qual é o ambiente representado?",
    [
        "Praia",
        "Floresta",
        "Espaço urbano",
        "Parque natural",
        "Rio ou lago",
        "Outro"
    ]
)

# Mostrar imagem
if imagem is not None: # Se o utilizador carregou uma imagem, então mostra a imagem

    foto = Image.open(imagem)

    st.image(
        foto,
        caption="Imagem selecionada",
        use_container_width=True
    )

    st.success("Imagem carregada com sucesso!")

    st.info(
        f"Ambiente selecionado: {ambiente}"
    )

    st.warning(
        "A análise por Inteligência Artificial "
        "ainda não está implementada nesta versão."
    )

else:

    st.info(
        "Carrega uma imagem para começar."
    )

st.divider() # separador visual

# Informação adicional
st.header("Sobre o projeto")

st.write(
    """
    O objetivo do EcoVisionAI é explorar o potencial
    da Inteligência Artificial na identificação de
    problemas ambientais e na sensibilização para
    a proteção do ambiente.
    """
)

st.caption("EcoVisionAI | Projeto Pessoal")
