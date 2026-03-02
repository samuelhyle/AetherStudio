from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List, Dict
import base64
from io import BytesIO
from PIL import Image, ImageOps

app = FastAPI(title="AETHER API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class Brand(BaseModel):
    name: str = Field("Astro Labs")
    primary: str = Field("#8B5CF6", description="hex")
    secondary: str = Field("#3A86FF", description="hex")
    accent: str = Field("#FF5EA2", description="hex")
    bg: str = Field("#050507", description="hex")

class PreviewRequest(BaseModel):
    brand: Brand
    logo_png_b64: Optional[str] = None  # optional uploaded logo

class PreviewResponse(BaseModel):
    lottie_json: Dict
    poster_png_b64: str

def _hex_to_rgb(h: str):
    h = h.strip().lstrip("#")
    if len(h)==3:
        h = "".join([c*2 for c in h])
    return tuple(int(h[i:i+2], 16) for i in (0,2,4))

def _make_poster(brand: Brand, logo_bytes: Optional[bytes]) -> bytes:
    # simple 1080x1080 poster with gradient-ish blocks
    w = h = 1080
    img = Image.new("RGB", (w,h), _hex_to_rgb(brand.bg))
    # rings
    from PIL import ImageDraw, ImageFilter
    draw = ImageDraw.Draw(img, "RGBA")
    cx, cy = w//2, h//2
    colors = [brand.secondary, brand.primary, brand.accent]
    radii = [420, 300, 180]
    for r, col in zip(radii, colors):
        c = _hex_to_rgb(col) + (140,)
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=c, width=10)
    # logo center if provided
    if logo_bytes:
        try:
            logo = Image.open(BytesIO(logo_bytes)).convert("RGBA")
            logo = ImageOps.contain(logo, (360,360))
            lw, lh = logo.size
            img.alpha_composite(logo, (cx-lw//2, cy-lh//2))
        except Exception:
            pass
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    buf = BytesIO(); img.save(buf, format="PNG")
    return buf.getvalue()

def _make_lottie(brand: Brand) -> Dict:
    # Minimal Lottie: pulsating ring + rotating accent dashed arc
    # 1080x1080, 4 seconds at 30fps (120 frames)
    w, h, fr, ip, op = 1080, 1080, 30, 0, 120
    primary = _hex_to_rgb(brand.primary)
    secondary = _hex_to_rgb(brand.secondary)
    accent = _hex_to_rgb(brand.accent)
    def rgbf(c): return [round(c[0]/255,4), round(c[1]/255,4), round(c[2]/255,4)]
    return {
      "v":"5.7.4","fr":fr,"ip":ip,"op":op,"w":w,"h":h,"nm":f"AETHER Intro — {brand.name}","ddd":0,
      "assets": [],
      "layers":[
        { # BG solid
          "ddd":0,"ind":1,"ty":1,"nm":"BG","sr":1,"ks":{"o":{"a":0,"k":100},"r":{"a":0,"k":0},"p":{"a":0,"k":[w/2,h/2,0]},"a":{"a":0,"k":[w/2,h/2,0]},"s":{"a":0,"k":[100,100,100]}},
          "sw":w,"sh":h,"sc":"#{:02X}{:02X}{:02X}".format(*_hex_to_rgb(brand.bg)),"ip":0,"op":op,"st":0,"bm":0
        },
        { # Primary ring scale pulse
          "ddd":0,"ind":2,"ty":4,"nm":"Primary Ring","sr":1,
          "ks":{"o":{"a":0,"k":100},"r":{"a":0,"k":0},
                "p":{"a":0,"k":[w/2,h/2,0]},"a":{"a":0,"k":[0,0,0]},
                "s":{"a":1,"k":[{"i":{"x":[0.667,0.667,0.667],"y":[1,1,1]},"o":{"x":[0.333,0.333,0.333],"y":[0,0,0]},"t":0,"s":[95,95,100]},{"t":60,"s":[105,105,100]},{"t":120,"s":[95,95,100]}]}},
          "shapes":[
            {"ty":"el","p":{"a":0,"k":[0,0]},"s":{"a":0,"k":[800,800]},"nm":"Ellipse Path 1","mn":"ADBE Vector Shape - Ellipse"},
            {"ty":"st","c":{"a":0,"k":rgbf(primary)},"o":{"a":0,"k":100},"w":{"a":0,"k":18},"lc":2,"lj":2,"nm":"Stroke 1","mn":"ADBE Vector Graphic - Stroke"},
            {"ty":"tr","p":{"a":0,"k":[0,0]},"a":{"a":0,"k":[0,0]},"s":{"a":0,"k":[100,100]},"r":{"a":0,"k":0},"o":{"a":0,"k":100},"sk":{"a":0,"k":0},"sa":{"a":0,"k":0},"nm":"Transform"}
          ],
          "ip":0,"op":op,"st":0,"bm":0
        },
        { # Accent rotating arc (dash)
          "ddd":0,"ind":3,"ty":4,"nm":"Accent Arc","sr":1,
          "ks":{"o":{"a":0,"k":100},"r":{"a":1,"k":[{"t":0,"s":0},{"t":120,"s":360}]},
                "p":{"a":0,"k":[w/2,h/2,0]},"a":{"a":0,"k":[0,0,0]},"s":{"a":0,"k":[100,100,100]}},
          "shapes":[
            {"ty":"el","p":{"a":0,"k":[0,0]},"s":{"a":0,"k":[920,920]},"nm":"Ellipse Path 1","mn":"ADBE Vector Shape - Ellipse"},
            {"ty":"st","c":{"a":0,"k":rgbf(accent)},"o":{"a":0,"k":100},"w":{"a":0,"k":10},"lc":2,"lj":2,"d":[{"n":"d","v":{"a":0,"k":20}},{"n":"g","v":{"a":0,"k":30}}],"nm":"Stroke 1","mn":"ADBE Vector Graphic - Stroke"},
            {"ty":"tr","p":{"a":0,"k":[0,0]},"a":{"a":0,"k":[0,0]},"s":{"a":0,"k":[100,100]},"r":{"a":0,"k":0},"o":{"a":0,"k":100},"sk":{"a":0,"k":0},"sa":{"a":0,"k":0},"nm":"Transform"}
          ],
          "ip":0,"op":op,"st":0,"bm":0
        }
      ]
    }

@app.get("/health")
def health():
    return {"ok": True, "version": "0.1.0"}

@app.post("/brand/preview", response_model=PreviewResponse)
def brand_preview(req: PreviewRequest):
    logo_bytes = base64.b64decode(req.logo_png_b64) if req.logo_png_b64 else None
    poster = _make_poster(req.brand, logo_bytes)
    lottie = _make_lottie(req.brand)
    return PreviewResponse(
        lottie_json=lottie,
        poster_png_b64=base64.b64encode(poster).decode()
    )
