# Prompt Engineering  
Tout prompt efficace joue sur 4 dimensions:
- **Rôle/personae**: active un registre de connaissance et un style de réponse. Eviter une personae vague.
- **Contexte**: élimine l'ambiguïté, réduit les suppositions du modèles.
- **Contrainte**: délimite l'espace de réponses valides (format, longueur, ton, etc.). Eviter les contraintes contradictoires ou implicites
- **Format de sortie**: impose une structure parseable (JSON, markdown, liste, etc.). Demander un format et donner un exemple en même temps.


# Chatbot et amélioration  

## Persona  
Ingénieur IA dans un startup qui développe un chatbot basé sur des modèles de type OpenAI API et Groq.

## Contexte  
Un prototype de chatbot déjà développé (archive\app.py):
- il répind aux questions des utilisateurs
- il utilise un LLM via API
- il fonctionne mais n'est pas prêt pour un usage réel
Mission: transformer ce prototype en application "robuste" et déployable.

## Objectifs pédagogiques  
Cas d'étude Master 2 du BOC-Learn IT
- Améliorer la qualité des réponses (température)
- Gérer les limites d'API (rate limiting)
- Rendre le système robuste (gestion d'erreurs)
- Mesurer les performances (monitoring)
- Déployer une application IA simple

## créer un repo git
```bash
git init
git add .
git commit -m "add app.py only chatbot with streamlit"
git remote add origin https://github.com/rui202212/chatbot-streamlit.git
git branch -M main
git push -u origin main

git commit -m "add rh_app and doc_app"
```

## créer un environnement virtuel  
L’environnement virtuel Python ainsi que les fichiers contenant des clés API sont exclus du dépôt Git à l’aide du fichier .gitignore. Cela permet de garantir la sécurité des secrets, la portabilité du projet et la compatibilité avec le déploiement sur Streamlit Cloud.  

```bash
python -m venv .venv

.\.venv\Scripts\Activate

python -m pip install --upgrade pip
python -m pip install streamlit openai python-dotenv

python -m pip freeze > requirements.txt
# après activation venv
python -m pip install -r requirements.txt

streamlit run app.py
```

## Architecture  
Chatbot-Streamlit/
│
├── .gitignore
├── README.md
├── requirements.txt
├── .env
│
├── apps/
│   ├── logs/
│   │   ├── rh_app.log
│   │   └── doc_app.log
│   ├── rh_app.py
│   └── doc_app.py
│
├── archive/
│   ├── app.py
│   └── rh_app_draft.py
│
└── .streamlit/
    └── config.toml

### un chatbot pour assistant RH et un chatbot pour assistant documentaliste  

## Fonctionnalités  
- température  
- rate limiting  
- monitoring  
- export conversation  
- reset  
- logs  

## Limites  
- Pas de base de données  
- Pas de RAG  
- Pas d'authentification  

## Améliorations futures  
- RAG  
- Connexion utilisateurs
- Stockage conversations  