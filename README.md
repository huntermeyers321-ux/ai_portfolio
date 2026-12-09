# AI Portfolio Website (MIS 4357, Django Project III)

Hunter Meyers' portfolio of the AI projects built in MIS 4357 (Baylor, Fall 2026): Chatbase chatbot, n8n multi-agent workflow, LangChain agent, AI movie trailer, scikit-learn machine learning, and Django web apps.

## Stack
Django 4.2, SQLite, Bootstrap 5, WhiteNoise, Gunicorn, deployed on Render.

## Pages
Home, About, Projects, Project detail (one per project), Skills, Resume, Contact (stores messages in the database, visible in the Django admin).

## Models
`Project` (title, summary, business problem, tools, features, role, challenge, lessons, image, links, category), `Skill`, `Experience`, `ContactMessage`.

## Run locally
```
py -3.11 -m venv pf_venv
pf_venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver
```

## Deploy (Render)
Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
Start command: `bash start.sh` (migrates, re-seeds content, creates the admin from env vars, starts gunicorn).
Env vars: `PYTHON_VERSION=3.11.9`, `DEBUG=0`, `SECRET_KEY`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`.
