import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as pl
from main import ia   # Importa a função ia do seu arquivo main.py

# Configurações da página
st.set_page_config(page_title="GoodWe", layout="wide")
st.title("GOODWE")

# Cria abas no app
tab1, tab2, tab3, tab4 = st.tabs([
    "Goodwe Assistent - MVP", 
    "Preferencias", 
    "Acesso de dados", 
    "GOOD I.A."
])

# ---------------- TAB 1 ----------------
with tab1:
    st.title("Goodwe Assistent - MVP")

# ---------------- TAB 2 ----------------
with tab2:
    st.write("Digite os itens que você usa em casa e classifique em importância.")

    # Usuário digita os itens separados por vírgula
    itens_input = st.text_input("Itens (separe por vírgula)", "Geladeira, TV, Computador")

    # Transforma o texto digitado em uma lista de itens
    itens = [i.strip() for i in itens_input.split(",") if i.strip()]

    if itens:
        st.write("Agora classifique os itens")

        # Usuário escolhe os itens mais importantes
        importantes = st.multiselect("Importante", itens, default=[itens[0]])

        # Remove da lista os que já foram escolhidos como importantes
        restantes = [i for i in itens if i not in importantes]

        # Usuário escolhe os itens médios
        medios = st.multiselect("Médio", restantes)

        # Remove da lista os que já foram escolhidos como médios
        restantes = [i for i in restantes if i not in medios]
        
        # Os itens restantes vão automaticamente para "menos importante"
        menos_importantes = restantes

        # Exibe um multiselect também para "menos importante"
        menos_importantes = st.multiselect("Menos importante", menos_importantes)


# ---------------- TAB 3 ----------------
with tab3:
    st.title("Acesso de dados")


# ---------------- TAB 4 ----------------
with tab4:
    st.subheader("GOOD I.A.")
    st.markdown(
        "<h3 style='text-align: center;'>Tudo pronto quando você também estiver.</h3>",
        unsafe_allow_html=True
    )

    # Inicializa o histórico de mensagens se ainda não existir
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Mostra o histórico de mensagens na tela
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):  # Pode ser "user" ou "assistant"
            st.markdown(message["content"])

    # Input do usuário (chat)
    if msg := st.chat_input("Digite sua pergunta aqui..."):
        # Mostra a mensagem do usuário no chat
        st.chat_message("user").markdown(msg)

        # Salva no histórico
        st.session_state.messages.append({"role": "user", "content": msg})

        # Gera resposta usando sua função ia()
        resposta = ia(msg)

        # Mostra a resposta do assistente no chat
        st.chat_message("assistant").markdown(resposta)

        # Salva a resposta no histórico
        st.session_state.messages.append({"role": "assistant", "content": resposta})