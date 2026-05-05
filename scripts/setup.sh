#!/usr/bin/env bash
set -euo pipefail

echo "🚀 Setting up market-microstructure-analyzer..."

# Python backend
echo "📦 Installing Python dependencies..."
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd ..

# Node frontend
echo "📦 Installing Node dependencies..."
cd frontend
npm install
cd ..

# Environment
if [ ! -f .env ]; then
    cp .env.example .env
    echo "📝 Created .env from .env.example — please fill in your secrets."
fi

echo "✅ Setup complete! Run 'docker compose up' to start all services."
