# doc_app.py

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time
import logging

# =====================================================
# CONFIGURATION
# =====================================================

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("Clé API GROQ_API_KEY introuvable dans le fichier .env")
    st.stop()

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# =====================================================
# LOGS
# =====================================================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/doc_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =====================================================
# UI
# =====================================================

st.set_page_config(
    page_title="Assistant Documentaliste",
    page_icon="📚"
)

st.title("Assistant Documentaliste IA")

st.caption(
    "Recherche documentaire, synthèse, explication de concepts et aide à la veille."
)

# =====================================================
# SESSION STATE
# =====================================================

if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {
            "role": "system",
            "content": (
                "Tu es un assistant documentaliste professionnel. "
                "Tu aides à rechercher des informations fiables, "
                "résumer des documents, expliquer des concepts "
                "et proposer des sources pertinentes."
            )
        }
    ]

if "request_count" not in st.session_state:
    st.session_state.request_count = 0
    st.session_state.last_request_time = 0

if "questions_count" not in st.session_state:
    st.session_state.questions_count = 0

if "response_times" not in st.session_state:
    st.session_state.response_times = []

if "error_count" not in st.session_state:
    st.session_state.error_count = 0

if "question_types" not in st.session_state:
    st.session_state.question_types = {
        "recherche": 0,
        "resume": 0,
        "source": 0,
        "autres": 0
    }

if "likes" not in st.session_state:
    st.session_state.likes = 0

if "dislikes" not in st.session_state:
    st.session_state.dislikes = 0

if "feedback_given" not in st.session_state:
    st.session_state.feedback_given = {}

# =====================================================
# LIMITES
# =====================================================

MAX_REQUESTS = 5
COOLDOWN = 5

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("⚙️ Paramètres")

temperature = st.sidebar.slider(
    "Température",
    0.0,
    1.0,
    0.5,
    0.1,
    help="0 = très factuel | 1 = plus créatif"
)

model = st.sidebar.selectbox(
    "Modèle",
    [
        "llama-3.1-8b-instant",
        "openai/gpt-oss-20b"
    ]
)

st.sidebar.metric(
    "Questions",
    st.session_state.questions_count
)

st.sidebar.metric(
    "Restantes",
    max(
        0,
        MAX_REQUESTS - st.session_state.request_count
    )
)

if st.session_state.response_times:

    avg_time = (
        sum(st.session_state.response_times)
        /
        len(st.session_state.response_times)
    )

    st.sidebar.metric(
        "Temps moyen",
        f"{avg_time:.2f}s"
    )

st.sidebar.metric(
    "Erreurs",
    st.session_state.error_count
)

st.sidebar.metric(
    "Avis positifs",
    st.session_state.likes
)

st.sidebar.metric(
    "Avis négatifs",
    st.session_state.dislikes
)

st.sidebar.subheader("Types de questions")

for q_type, count in st.session_state.question_types.items():
    st.sidebar.write(f"{q_type} : {count}")

# =====================================================
# FORMULAIRE QUESTION
# =====================================================

with st.form(
    "question_form",
    clear_on_submit=True
):

    user_input = st.text_input(
        "Posez votre question documentaire :"
    )

    submit = st.form_submit_button(
        "Envoyer"
    )

# =====================================================
# TRAITEMENT QUESTION
# =====================================================

if submit:

    if len(user_input.strip()) < 3:

        st.warning(
            "Veuillez saisir une question plus détaillée."
        )
        st.stop()

    current_time = time.time()

    if st.session_state.request_count >= MAX_REQUESTS:

        st.warning(
            "!!! Limite de requêtes atteinte."
        )
        st.stop()

    if (
        current_time
        - st.session_state.last_request_time
        < COOLDOWN
    ):

        st.warning(
            f"=== Attendez {COOLDOWN} secondes avant une nouvelle requête."
        )
        st.stop()

    st.session_state.last_request_time = current_time
    st.session_state.request_count += 1
    st.session_state.questions_count += 1

    st.session_state.conversation.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    try:

        start = time.time()

        response = client.chat.completions.create(
            model=model,
            messages=st.session_state.conversation,
            temperature=temperature
        )

        elapsed = time.time() - start

        st.session_state.response_times.append(
            elapsed
        )

        assistant_msg = (
            response.choices[0]
            .message.content
        )

        if not assistant_msg:
            raise ValueError(
                "Réponse vide"
            )

        st.session_state.conversation.append(
            {
                "role": "assistant",
                "content": assistant_msg
            }
        )

        logging.info(
            f"Question={user_input} | "
            f"Modele={model} | "
            f"Temperature={temperature} | "
            f"Temps={elapsed:.2f}s"
        )

        st.success(
            f"✅ Réponse générée en {elapsed:.2f}s"
        )

        # Typologie simple

        q = user_input.lower()

        if "résumé" in q or "resume" in q:
            st.session_state.question_types["resume"] += 1

        elif "source" in q:
            st.session_state.question_types["source"] += 1

        elif "recherche" in q:
            st.session_state.question_types["recherche"] += 1

        else:
            st.session_state.question_types["autres"] += 1

    except Exception as e:

        st.session_state.error_count += 1

        logging.error(str(e))

        st.error(
            "❌ Une erreur est survenue lors de l'appel API."
        )

# =====================================================
# HISTORIQUE
# =====================================================

st.divider()

conversation_export = ""

for msg in st.session_state.conversation:

    if msg["role"] == "system":
        continue

    role = (
        "👤 Vous"
        if msg["role"] == "user"
        else "📚 Assistant"
    )

    st.markdown(
        f"**{role} :** {msg['content']}"
    )

    conversation_export += (
        f"{role} : {msg['content']}\n\n"
    )

# =====================================================
# FEEDBACK
# =====================================================

if len(st.session_state.conversation) > 1:

    feedback_key = (
        f"feedback_"
        f"{st.session_state.questions_count}"
    )

    satisfaction = st.radio(
        "Cette réponse vous a-t-elle aidé ?",
        [
            "Choisir...",
            "👍 Oui",
            "👎 Non"
        ],
        key=feedback_key
    )

    if (
        satisfaction != "Choisir..."
        and feedback_key
        not in st.session_state.feedback_given
    ):

        if satisfaction == "👍 Oui":
            st.session_state.likes += 1
        else:
            st.session_state.dislikes += 1

        st.session_state.feedback_given[
            feedback_key
        ] = True

# =====================================================
# ACTIONS
# =====================================================

st.divider()

col1, col2 = st.columns(2)

with col1:

    if st.button("🔄 Reset"):

        st.session_state.clear()

        st.rerun()

with col2:

    st.download_button(
        "💾 Export conversation",
        conversation_export,
        file_name="conversation_documentaliste.txt",
        mime="text/plain"
    )