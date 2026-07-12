# rh_app.py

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
    filename="logs/rh_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =====================================================
# INTERFACE
# =====================================================

st.set_page_config(
    page_title="Assistant RH",
    page_icon="✅"
)

st.title("Assistant RH Entreprise")

st.caption(
    "Questions sur les congés, salaires, avantages sociaux, formation et procédures RH."
)

# =====================================================
# SESSION STATE
# =====================================================

if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {
            "role": "system",
            "content": (
                "Tu es un assistant RH d'entreprise. "
                "Tu réponds de manière professionnelle, "
                "claire et concise aux questions des employés."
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
        "salaire": 0,
        "avantages sociaux": 0,
        "conges": 0,
        "formation": 0,
        "autres": 0
    }

if "likes" not in st.session_state:
    st.session_state.likes = 0

if "dislikes" not in st.session_state:
    st.session_state.dislikes = 0

if "feedback_given" not in st.session_state:
    st.session_state.feedback_given = {}

# =====================================================
# RATE LIMITING
# =====================================================

MAX_REQUESTS = 3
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
    help="0 = très précis | 1 = plus créatif"
)

model = st.sidebar.selectbox(
    "Modèle",
    [
        "llama-3.1-8b-instant",
        "openai/gpt-oss-20b"
    ]
)

st.sidebar.metric(
    "Questions posées",
    st.session_state.questions_count
)

st.sidebar.metric(
    "Questions restantes",
    max(0, MAX_REQUESTS - st.session_state.request_count)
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
    st.sidebar.write(f"{q_type.capitalize()} : {count}")

# =====================================================
# FORMULAIRE
# =====================================================

with st.form(
    "question_form",
    clear_on_submit=True
):

    user_input = st.text_input(
        "Posez votre question RH :"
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
            raise ValueError("Réponse vide")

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
            f"Réponse générée en {elapsed:.2f}s"
        )

        # Catégorisation simple

        q = user_input.lower()

        if "salaire" in q:
            st.session_state.question_types["salaire"] += 1

        elif (
            "avantage" in q
            or "mutuelle" in q
            or "ticket restaurant" in q
        ):
            st.session_state.question_types["avantages sociaux"] += 1

        elif (
            "congé" in q
            or "conges" in q
            or "vacances" in q
        ):
            st.session_state.question_types["conges"] += 1

        elif "formation" in q:
            st.session_state.question_types["formation"] += 1

        else:
            st.session_state.question_types["autres"] += 1

    except Exception as e:

        st.session_state.error_count += 1

        logging.error(str(e))

        st.error(
            "Une erreur est survenue lors de l'appel API."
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
        else "🤖 Assistant RH"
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
        file_name="conversation_rh.txt",
        mime="text/plain"
    )