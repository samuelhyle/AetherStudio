# AETHER — Brand Motion MVP (Astro Labs)

Generate on-brand motion intros/outros and social posters from a logo + color palette.
- **Backend**: FastAPI endpoint `/brand/preview` → Lottie JSON + PNG poster
- **Frontend**: Next.js studio with live **lottie-web** preview and JSON export

## Run locally
1) API
```
cd services/aether-api
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8021
```
2) Web
```
cd apps/web
npm install
AETHER_API_URL=http://localhost:8021 npm run dev
```
Visit http://localhost:3002/studio

## Next Up
- Export MP4 (via ffmpeg on server) & Lottie-to-Video service
- Text layers and logo mask reveal
- Social pack presets (1:1, 9:16, 16:9) with auto-layout
- AE/Lottie plugin export hooks
