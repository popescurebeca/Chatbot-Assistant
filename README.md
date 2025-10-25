#  Chatbot Agent — FastAPI + Streamlit + OpenAI GPT

Acest proiect este un **chatbot modular** care folosește:
-  **FastAPI** pentru backend  
-  **Streamlit** pentru frontend  
-  **OpenAI API** pentru modele GPT (ex: `gpt-4`, `gpt-3.5-turbo`)  
-  O arhitectură extensibilă bazată pe agenți (`agents/`) și servicii (`app/`)

---

##  Structura proiectului

```bash
CHATBOT_AGENT/
│
├── agents/
│   ├── ai_agents.py       # definiții pentru agenți inteligenți
│   ├── llm_provider.py    # logica de conectare la OpenAI API
│   ├── tools.py           # funcții auxiliare folosite de agenți
│
├── app/
│   ├── config.py          # configurare aplicație (OpenAI key, setări etc.)
│   ├── model.py           # modele Pydantic (request / response)
│   ├── route.py           # rutele FastAPI
│
├── frontend/
│   ├── app.py             # interfața Streamlit (frontend-ul)
│   ├── .env               # variabile de mediu (de ex. URL-ul backend-ului)
│
├── main.py                # entry point pentru FastAPI (backend-ul)
├── requirements.txt       # dependențe generale
└── README.md

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

##  Pornirea aplicației
1.  Porniți backend-ul FastAPI:
	```bash
	uvicorn main:app --reload
	```

2.  Porniți frontend-ul Streamlit într-un alt terminal:
	```bash
	streamlit run frontend/app.py
