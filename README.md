## créer un repo git
```bash
git init
git add .
git commit -m "add app.py only chatbot with streamlit"
git remote add origin https://github.com/rui202212/chatbot-streamlit.git
git branch -M main
git push -u origin main
```

## créer un environnement virtuel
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




git commit -m "add rh_app and doc_app"

