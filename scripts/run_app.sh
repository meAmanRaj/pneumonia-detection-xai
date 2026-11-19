#!/usr/bin/env bash
# Script to launch the Streamlit Diagnostic Web Application

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "Activating virtual environment: venv..."
    source venv/bin/activate
fi

echo "=========================================================="
echo "Starting AI-Assisted Pneumonia Detection Web Application..."
echo "=========================================================="
streamlit run app.py
