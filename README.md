# ToneFixer AI — Rewrite with Clarity

ToneFixer is a smart text rewriting tool that transforms sentences into various tones such as polite, professional, friendly, corporate, assertive, etc. It uses Groq LLaMA API for fast responses and provides a clean UI with structured rewrite history.

## Features
✔ Multiple tone styles  
✔ Real-time streaming AI responses  
✔ Copy rewritten text  
✔ Collapsible history grouped by original text  
✔ Fast response (llama-3.1-8b-instant)  
✔ Clean UI design

## Backend (FastAPI)
Located in: `/backend`

### Install requirements
pip install -r requirements.txt


### Run backend
uvicorn main:app --host 0.0.0.0 --port 8000


## Frontend (React)
Located in: `/frontend`

### Install dependencies
npm install

### Run frontend
npm start


## Environment Variables
Create `.env` in backend:
GROQ_API_KEY=your_api_key_here


## Deployment
- Backend → Render.com / Railway.app  
- Frontend → Vercel / Netlify

---

# License
MIT — free to use and modify.

