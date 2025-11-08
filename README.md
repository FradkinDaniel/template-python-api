# Template Python API (Flask)

Minimal, production-ready Flask template:
- ✅ Flask app factory
- ✅ Tests (pytest)
- ✅ Lint (ruff) & Format (black)
- ✅ Docker & docker-compose
- ✅ GitHub Actions CI
- ✅ .env management

## Quickstart

```bash
# 1) Clone
git clone <this-repo> my-api && cd my-api

# 2) Create env
cp .env.example .env
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3) Install & run
pip install -r requirements.txt
python src/app.py

# Visit: http://localhost:8000/health
