# Setup Guide

## Requirements

- Python 3.10 or newer
- A computer for installing dependencies and running the application

No market-data account or AI API key is required for this starter.

## Create and activate a virtual environment

From the project directory:

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

## Install, test, and run

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
streamlit run app/main.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. This starter has a risk calculator but no market feed.

## Secrets

Do not put API keys in source files, issues, or chat. Later, enter credentials in a local `.env` file or GitHub Actions secrets. `.env` is excluded from Git.

## Phone-friendly workflow

Use GitHub mobile or a mobile browser to review progress, files, issues, and proposed changes. Installing packages and debugging is intended for a computer; the mobile app is not a full development environment.
