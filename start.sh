
#!/usr/bin/env bash
set -euo pipefail

if [ ! -f ".env" ]; then
  echo ".env not found. Copying from .env.example..."
  cp .env.example .env
fi

echo "Installing dependencies..."
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Starting app with Uvicorn (dev)..."
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
