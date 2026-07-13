# **Chatbot Streamlit – Assistant RH et Assistant Documentaliste**  

## URLs  
Chatbot Assistant RH : [https://chatbot-rh-app.streamlit.app/](https://chatbot-rh-app.streamlit.app/)  
Chatbot Assistant Documentaliste : [https://chatbot-documentaliste-app.streamlit.app/](https://chatbot-documentaliste-app.streamlit.app/)  
Repository : [https://github.com/rui202212/chatbot-streamlit.git](https://github.com/rui202212/chatbot-streamlit.git)

## Présentation du projet  

### Persona  
Ingénieur IA dans un startup qui développe un chatbot basé sur des modèles de type OpenAI API et Groq.

### Contexte  
Un prototype de chatbot déjà développé (archive\app.py):
- il répind aux questions des utilisateurs
- il utilise un LLM via API
- il fonctionne mais n'est pas prêt pour un usage réel
Mission: transformer ce prototype de chatbot basé sur un Large Language Model (LLM) en une application robuste et déployable.  

Deux assistants spécialisés ont été développés :  
- Assistant RH  
- Assistant Documentaliste  

Le projet utilise l'API Groq compatible OpenAI.

## Prompt Engineering  

Tout prompt efficace joue sur 4 dimensions :

### Rôle / Persona  
Active un registre de connaissance et un style de réponse adapté.  
Exemples :  
- Assistant RH d'entreprise  
- Assistant documentaliste professionnel  

### Contexte  
Permet de réduire l'ambiguïté et les hypothèses du modèle.  
Exemple :  
- Tu aides les employés à répondre à leurs questions RH.  

### Contraintes  
Délimitent l'espace de réponses possibles.  
Exemples :  
- réponse concise  
- ton professionnel  
- réponses factuelles  

### Format de sortie  
Permet d'obtenir des réponses structurées.  
Exemples :  
- Markdown  
- JSON  
- liste à puces  

## Contexte du TP  
Prototype de départ : archive/app.py  

Fonctionnalités du prototype :  
- répond aux questions utilisateurs  
- utilise un LLM via API  
- fonctionne mais n'est pas prêt pour un usage réel  

Mission : Transformer ce prototype en application robuste et déployable.  

## Objectifs pédagogiques  
- améliorer la qualité des réponses (température)  
- gérer les limites d'API (rate limiting)  
- rendre le système robuste (gestion des erreurs)  
- mesurer les performances (monitoring)  
- déployer une application IA simple  

## Création du dépôt Git  
```sh  
git init
git add .
git commit -m "add app.py only chatbot with streamlit"
git remote add origin https://github.com/rui202212/chatbot-streamlit.git
git branch -M main
git push -u origin main
```  
Ajout des deux assistants :  
```sh
git commit -m "add rh_app and doc_app"
git push
```  

## Environnement virtuel  
L’environnement virtuel Python ainsi que les fichiers contenant des clés API sont exclus du dépôt Git à l’aide du fichier .gitignore.  
Cela garantit :  
- la sécurité des secrets  
- la reproductibilité du projet  
- la compatibilité avec Streamlit Cloud  

Installation :  
```sh 
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install streamlit openai python-dotenv
pip freeze > requirements.txt
# après re-activation venv
python -m pip install -r requirements.txt
```  
Lancement :  
```sh  
streamlit run rh_app.py
```  
ou  
```sh  
streamlit run doc_app.py
```  

## Architecture du projet
```text  
Chatbot-Streamlit/  
│  
├── .streamlit/  
│   └── config.toml  
│  
├── .gitignore  
├── README.md  
├── requirements.txt  
│  
├── apps/  
│   ├── rh_app.py  
│   └── doc_app.py  
│  
├── archive/  
│   └── app.py  
│  
├── example_logs/  
│   ├── doc_app.log.txt  
│   └── rh_app.log.txt  
│  
├── screenshots/  
│   ├── assistantDocumentalisteIA_bottom&dark-mode.png  
│   ├── assistantDocumentalisteIA.png  
│   ├── assistantRH_feedback_statistiques.png  
│   ├── assistantRH_limite-atteinte.png  
│   ├── assistantDocumentaliste_deploy_ok.png  
│   └── assistantRH_deploy_ok.png    
│  
├── logs/  
│  
└── .env  
```  

## Assistant RH  

L'assistant RH répond notamment aux questions portant sur :  
- les congés  
- les salaires  
- les avantages sociaux  
- les formations  
- les procédures internes  
- etc.  

Fonctionnalités :  
- température configurable  
- choix du modèle  
- monitoring  
- statistiques  
- feedback utilisateur  
- export conversation  

## Assistant Documentaliste  
L'assistant documentaliste aide à :  
- rechercher des informations  
- résumer des contenus  
- expliquer des concepts  
- identifier des sources pertinentes  
- structurer une veille documentaire  

Fonctionnalités :  
- température configurable  
- choix du modèle  
- monitoring  
- catégorisation des questions  
- export conversation  

## Fonctionnalités implémentées  

### Gestion de la température  
Trois niveaux ont été testés :  
#### Température = 0  
- réponses déterministes  
- forte cohérence  
- faible créativité  
#### Température = 0.5  
- compromis précision / créativité  
#### Température = 1  
- réponses plus variées  
- créativité plus importante  
- risque d'imprécisions  

### Rate Limiting  
Afin de respecter les limitations des API :
- compteur de requêtes  
- délai entre requêtes  
- message d'avertissement en cas de dépassement  

### Gestion des erreurs  
Les erreurs gérées sont :  
- clé API manquante  
- réponse vide  
- erreur API  
- timeout  
- saisie utilisateur invalide  

Des messages clairs sont affichés à l'utilisateur.

### Monitoring et métriques  
#### Métriques techniques  
- nombre de requêtes  
- temps de réponse moyen  
- nombre d'erreurs  
#### Métriques métier  
- nombre de questions  
- type de question  
- satisfaction utilisateur  

### Amélioration UX
Fonctionnalités ajoutées :  
- formulaire sécurisé avec st.form()  
- historique de conversation  
- bouton Reset  
- export des conversations  
- statistiques en sidebar  
- feedback utilisateur  
- choix dynamique du modèle  

## Exemple de logs  
Les journaux générés par les applications sont volontairement exclus du dépôt Git
via `.gitignore`.
Afin d'illustrer le monitoring mis en place, quelques exemples anonymisés sont
fournis dans :
```text
example_logs/
```  

Exemple :  
```log  
2026-04-20 15:42:10 INFO
Question=Quels sont mes congés ?
Modele=llama-3.1-8b-instant
Temperature=0.5
Temps=1.32s
```  

## Captures d'écran  
Des captures d'écran des apps sont fournis dans :  
```text
screenshots/
```  

## Déploiement  
Le projet est déployé sur Streamlit Community Cloud.  

Applications :  
- Assistant RH = https://chatbot-rh-app.streamlit.app/   
- Assistant Documentaliste = https://chatbot-documentaliste-app.streamlit.app/  

Configuration des secrets :  
```py      
GROQ_API_KEY = "my_api_key"
```  

## Limites actuelles  
Le projet ne gère pas :  
- l'authentification utilisateur  
- une base de données  
- le stockage persistant des conversations  
- le téléchargement et l'analyse de documents PDF  
- le RAG (Retrieval Augmented Generation)  

## Pistes d'amélioration  
- intégration d'un moteur RAG  
- recherche documentaire sur PDF  
- connexion utilisateurs  
- stockage des échanges en base de données  
- tableau de bord d'administration  
- statistiques avancées  
- déploiement Docker  
- monitoring avec Prometheus / Grafana  

## Auteur
Projet réalisé dans le cadre du Master 2 Learn IT – TP2 IA Conversationnelle.  
Auteur : rui202212.  
