import streamlit as st
import requests

st.title("Test Chat")

# L'URL locale de ton API FastAPI (port 8000 par défaut)
API_URL = "https://tuto-api.onrender.com"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Afficher l'historique
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrée utilisateur
if user_input := st.chat_input("Veuillez entrer votre message..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Requête vers l'API locale
    with st.chat_message("assistant"):
        try:
            response = requests.post(f"{API_URL}/chat", json={"message": user_input})
            if response.status_code == 200:
                bot_reply = response.json()["response"]
            else:
                bot_reply = f"Erreur API locale (Code {response.status_code})"
        except Exception as e:
            bot_reply = f"Impossible de joindre FastAPI. Es-tu sûr qu'il est lancé ? Erreur: {e}"
        
        st.markdown(bot_reply)
        st.session_state.messages.append({"role": "assistant", "content": bot_reply})
