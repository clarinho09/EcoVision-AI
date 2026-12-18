
import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="EcoVisionAI",
    page_icon="🌱",
    layout="wide"
)

# Estilo visual
st.markdown("""
<style>
.stButton > button {
    background-color: #3F8F5B;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}

.stButton > button:hover {
    background-color: #153D2B;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Menu lateral
with st.sidebar:
    st.title("🌱 EcoVisionAI")
    st.caption("Inteligência Artificial para um planeta melhor")

    pagina = st.radio(
        "Navegação",
        ["Início", "Analisar imagem", "Histórico", "Sobre"]
    )

# Página inicial
if pagina == "Início":

    st.title("Bem-vindo ao EcoVisionAI 🌍")

    st.write(
        "Identifica resíduos através de inteligência artificial "
        "e descobre como os deves reciclar."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("♻️ Reciclagem inteligente")
        st.write(
            "Utiliza inteligência artificial para ajudar "
            "na identificação e separação de resíduos."
        )

    with col2:
        st.subheader("🤖 Inteligência Artificial")
        st.write(
            "Analisa imagens e apresenta recomendações "
            "para uma reciclagem mais consciente."
        )

elif pagina == "Analisar imagem":

    st.title("Analisar resíduo ♻️")

    imagem = st.file_uploader(
        "Carrega uma fotografia do objeto",
        type=["jpg", "jpeg", "png"]
    )

    if imagem is not None:
        st.image(imagem, caption="Imagem selecionada")

        if st.button("Analisar imagem"):
            st.info(
                "A funcionalidade de inteligência artificial "
                "será integrada nesta etapa."
            )

elif pagina == "Histórico":

    st.title("Histórico de análises")
    st.info("Ainda não existem análises guardadas.")

elif pagina == "Sobre":

    st.title("Sobre o EcoVisionAI")
    st.write(
        "O EcoVisionAI é um projeto que utiliza "
        "inteligência artificial para facilitar "
        "a identificação e reciclagem de resíduos."
    )
