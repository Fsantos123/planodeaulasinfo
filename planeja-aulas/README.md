# Planeja Aulas 📘

Aplicação web para planejamento de aulas. Front-end em **HTML5 + CSS3**, back-end em **Python (Flask)** com banco **SQLite**.

CRUD completo de aulas: título, disciplina, turma, data, duração, objetivos, conteúdo, recursos e avaliação.

## Rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
# abra http://localhost:5000
```

## Publicar (deploy) no Render — passo a passo

1. Crie uma conta gratuita em https://render.com
2. Suba este projeto para um repositório no GitHub (público ou privado).
3. No Render, clique em **New +** → **Web Service** → conecte o repositório.
4. Preencha:
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: `Free`
5. Clique em **Create Web Service**. Em 2–3 min sua aplicação estará online em uma URL pública tipo `https://planeja-aulas.onrender.com`.

> Dica: o arquivo `render.yaml` incluso permite criar o serviço como **Blueprint** automaticamente.

## Alternativa rápida: Railway

1. https://railway.app → **New Project** → **Deploy from GitHub repo**
2. Railway detecta o `Procfile` e usa `gunicorn app:app` automaticamente.
3. Em **Settings → Networking**, gere um **Public Domain**.

## Estrutura

```
planeja-aulas/
├── app.py              # back-end Flask (rotas + SQLite)
├── requirements.txt    # dependências Python
├── Procfile            # comando de start (gunicorn)
├── render.yaml         # blueprint do Render
├── runtime.txt         # versão do Python
├── templates/          # HTML5 (Jinja2)
│   ├── base.html
│   ├── index.html
│   ├── form.html
│   └── detalhe.html
└── static/
    └── style.css       # CSS3
```
