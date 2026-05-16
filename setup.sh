#!/usr/bin/env bash
# AI Expense Tracker - Mac/Linux setup automation
# Run: chmod +x setup.sh && ./setup.sh

set -e
cd "$(dirname "$0")"

echo "=== AI Expense Tracker Setup ==="

if [ ! -d "venv" ]; then
  echo "Creating virtual environment..."
  python3 -m venv venv
else
  echo "Virtual environment already exists."
fi

echo "Activating virtual environment..."
# shellcheck source=/dev/null
source venv/bin/activate

echo "Installing requirements..."
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Creating project folders and logo..."
python scripts/create_logo.py

echo ""
echo "Setup complete!"
echo "Run the app with: streamlit run app.py"
