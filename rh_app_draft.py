import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time
import logging

# ========== CONFIG ==========
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# ========== LOGGING ==========
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/rh_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

st.set_page_config(page_title="Chatbot RH", page_icon="🤖")
st.title("Chatbot RH Entreprise")

# ========== TEMPERATURE SELECTOR ==========
temperature = st.slider(
    "Température du modèle",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.1
)

# injection dans l'appel de l'API
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=st.session_state.conversation_history,
    temperature=temperature
)

