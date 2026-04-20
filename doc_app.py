import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time
import logging

# =====================================================
# CONFIGURATION GÉNÉRALE
# =====================================================
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# =====================================================
# LOGGING
# =====================================================
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =====================================================
# INTERFACE STREAMLIT
# =====================================================
st.set_page_config(
    page_title="Assistant Documentaliste",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Assistant Documentaliste IA")
st.caption("Aide à la recherche, à la synthèse et à l'organisation documentaire")

# =====================================================
# INITIALISATION DES SESSIONS
# =====================================================
if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {
            "role": "system",
            "content": (
                "Tu es un assistant documentaliste professionnel. "
                "Tu aides à rechercher des informations fiables, "
                "résumer des documents, expliquer des concepts, "
                "proposer des sources pertinentes et structurer l'information. "
                "Sois clair, précis et pédagogique."
            ),
        }
    ]

if "request_count" not in st.session_state:
    st.session_state.request_count = 0
    st.session_state.last_request_time = 0

if "questions_count" not in st.session_state:
    st.session_state.questions_count = 0

# =====================================================
# SIDEBAR - PARAMÈTRES
# =====================================================
st.sidebar.header("⚙️ Paramètres")

temperature = st.sidebar.slider(
    "Température",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.1,
    help="0 = très factuel | 1 = plus créatif"
)

model = st.sidebar.selectbox(
    "Modèle",
    ["llama-3.1-8b-instant", "mixtral-8x7b"]
)

st.sidebar.metric(
    "📊 Questions posées",
    st.session_state.questions_count
)

# =====================================================
# RATE LIMITING
# =====================================================
MAX_REQUESTS = 5
COOLDOWN_SECONDS = 5

# =====================================================
# INPUT UTILISATEUR
# =====================================================
user_input = st.text_input(
    "💬 Posez votre question documentaire:",
    key="user_input"
)

if user_input:
    current_time = time.time()

    # ---- Limite de requêtes ----
    if st.session_state.request_count >= MAX_REQUESTS:
        st.warning("⛔ Limite de requêtes atteinte pour cette session.")
        st.stop()

    if current_time - st.session_state.last_request_time < COOLDOWN_SECONDS:
        st.warning("⏳ Veuillez attendre quelques secondes avant une nouvelle question.")
        st.stop()

    st.session_state.last_request_time = current_time
    st.session_state.request_count += 1
    st.session_state.questions_count += 1

    st.session_state.conversation.append(
        {"role": "user", "content": user_input}
    )

    # =================================================
    # APPEL AU LLM AVEC GESTION DES ERREURS
    # =================================================
    try:
        start_time = time.time()

        response = client.chat.completions.create(
            model=model,
            messages=st.session_state.conversation,
            temperature=temperature
        )

        response_time = time.time() - start_time
        assistant_reply = response.choices[0].message.content

        if not assistant_reply:
            raise ValueError("Réponse vide du modèle")

        st.session_state.conversation.append(
            {"role": "assistant", "content": assistant_reply}
        )

        logging.info(
            f"Réponse générée en {response_time:.2f} secondes"
        )

        st.success(f"✅ Réponse générée en {response_time:.2f} s")

    except Exception as e:
        logging.error(str(e))
        st.error(
            "❌ Une erreur est survenue lors de la génération de la réponse. "
            "Veuillez réessayer plus tard."
        )

# =====================================================
# AFFICHAGE DE LA CONVERSATION
# =====================================================
st.divider()

for message in st.session_state.conversation:
    if message["role"] == "system":
        continue
    elif message["role"] == "user":
        st.markdown(f"**👤 Vous :** {message['content']}")
    else:
        st.markdown(f"**📚 Assistant :** {message['content']}")

# =====================================================
# ACTIONS UTILISATEUR
# =====================================================
st.divider()
col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 Réinitialiser la conversation"):
        st.session_state.clear()
        st.rerun()

with col2:
    st.download_button(
        label="💾 Exporter la conversation",
        data=str(st.session_state.conversation),
        file_name="conversation_documentaliste.txt",
        mime="text/plain"
    )
``