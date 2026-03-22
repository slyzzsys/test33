import streamlit as st
import time

# Configuração da página
st.set_page_config(page_title="Product Dashboard", layout="wide")

# --- SIDEBAR ---
st.sidebar.title("Navegação")
selection = st.sidebar.radio("Ir para:", ["Product 1", "Product 2", "Product 3"])

# --- CONTEÚDO PRINCIPAL ---
st.title(f"Detalhes do {selection}")

# Simulação de um Loader / Barra de Carregamento
st.write(f"Carregando informações do {selection}...")

# Criando a barra de progresso
progress_bar = st.progress(0)
status_text = st.empty()

for percent_complete in range(100):
    time.sleep(0.02)  # Simula uma tarefa demorada
    progress_bar.progress(percent_complete + 1)
    status_text.text(f"Progresso: {percent_complete + 1}%")

st.success(f"Dados do {selection} carregados com sucesso!")

# Exemplo de conteúdo dinâmico baseado na escolha
if selection == "Product 1":
    st.info("Exibindo métricas do Produto 1: Alta performance e baixo custo.")
elif selection == "Product 2":
    st.info("Exibindo métricas do Produto 2: Focado em escalabilidade.")
else:
    st.info("Exibindo métricas do Produto 3: Versão Enterprise com suporte total.")
