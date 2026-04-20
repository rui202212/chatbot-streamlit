import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time
import logging

# ================== CONFIG ==================
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# ================== LOGGING ==================
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ================== UI CONFIG ==================
st.set_page_config(page_title="Chatbot RH", page_icon="🤖")
st.title("🤖 Chatbot RH Entreprise")

# ================== SESSION STATE ==================
if "conversation" not in st.session_state:
    st.session_state.conversation = [{
        "role": "system",
        "content": (
            "Tu es un assistant RH d'entreprise. "
            "Tu réponds de manière professionnelle, claire et concise."
        )
    }]

if "request_count" not in st.session_state:
    st.session_state.request_count = 0
    st.session_state.last_request_time = 0

if "questions_count" not in st.session_state:
    st.session_state.questions_count = 0

# ================== RATE LIMITING ==================
MAX_REQUESTS = 3
COOLDOWN = 5  # secondes

# ================== SIDEBAR ==================
st.sidebar.header("Paramètres")

temperature = st.sidebar.slider(
    "Température",
    0.0, 1.0, 0.5, 0.1,
    help="0 = très précis / 1 = créatif"
)

model = st.sidebar.selectbox(
    "Modèle",
    ["llama-3.1-8b-instant", "openai/gpt-oss-20b"]
)

st.sidebar.metric(
    "Questions posées",
    st.session_state.questions_count,
    help="Nombre total de questions posées à l'assistant"
)

st.sidebar.metric(
    "Questions restantes",
    MAX_REQUESTS - st.session_state.request_count,
    help="Nombre de questions restantes avant atteinte de la limite"
)

# ================== INPUT ==================
user_input = st.text_input("Posez votre question RH :")

if user_input:
    current_time = time.time()

    if st.session_state.request_count >= MAX_REQUESTS:
        st.warning("!!! Limite de requêtes atteinte.")
        st.stop()

    if current_time - st.session_state.last_request_time < COOLDOWN:
        st.warning("=== Attendez quelques secondes avant une autre question.")
        st.stop()

    st.session_state.last_request_time = current_time
    st.session_state.request_count += 1
    st.session_state.questions_count += 1

    st.session_state.conversation.append(
        {"role": "user", "content": user_input}
    )

    try:
        start = time.time()
        response = client.chat.completions.create(
            model=model,
            messages=st.session_state.conversation,
            temperature=temperature
        )
        elapsed = time.time() - start

        assistant_msg = response.choices[0].message.content

        if not assistant_msg:
            raise ValueError("Réponse vide")

        st.session_state.conversation.append({
            "role": "assistant",
            "content": assistant_msg
        })

        logging.info(f"Réponse en {elapsed:.2f}s")

        st.success(f"Réponse générée en {elapsed:.2f}s")

    except Exception as e:
        logging.error(str(e))
        st.error("Une erreur est survenue. Réessayez plus tard.")

# ================== AFFICHAGE ==================
for msg in st.session_state.conversation:
    if msg["role"] == "system":
        continue
    if msg["role"] == "user":
        st.markdown(f"**Vous :** {msg['content']}")
    else:
        st.markdown(f"**Assistant RH :** {msg['content']}")

# ================== ACTIONS ==================
col1, col2 = st.columns(2)

with col1:
    if st.button("Reset"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


with col2:
    st.download_button(
        "Export conversation",
        str(st.session_state.conversation),
        file_name="conversation.txt"
    )

