import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Charger les variables d'environnement depuis le fichier .env

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.title("Chatbot RH Entreprise")
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = [
        {"role": "system", 
         "content": "Tu es un assistant RH d'entreprise qui répond aux questions des employés sur les politiques de l'entreprise, les avantages sociaux, les procédures internes, etc. Sois professionnel, clair et concis dans tes réponses."
         }]
    
    
user_input = st.text_input("Posez votre question à l'assistant RH :")

if user_input:
    st.session_state.conversation_history.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=st.session_state.conversation_history
    )
    
    assistant_response = response.choices[0].message.content
    st.session_state.conversation_history.append({"role": "assistant", "content": assistant_response})
    
#    st.write("Assistant RH :", assistant_response)

# Afficher toute la conversation
for message in st.session_state.conversation_history:
    if message["role"] == "system":
        continue  # Ne pas afficher les messages système
    if message["role"] == "user":
        st.write("Vous :", message["content"])
    else:
        st.write("Assistant RH :", message["content"])

