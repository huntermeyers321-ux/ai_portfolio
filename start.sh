#!/usr/bin/env bash
set -e
python manage.py migrate --noinput
python manage.py seed_portfolio
python manage.py ensure_admin
gunicorn ai_portfolio.wsgi:application --bind 0.0.0.0:${PORT:-8000}
