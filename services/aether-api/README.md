# AETHER API (FastAPI) — MVP

**Endpoints**
- `GET /health`
- `POST /brand/preview` → returns `{ lottie_json, poster_png_b64 }`

**Run**
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8021
```
