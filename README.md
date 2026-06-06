# 🎬 Diashow — Live Photo Slideshow

Gäste laden Fotos per QR-Code hoch, die sofort in der Diashow erscheinen.

**Stack:** Python/Flask · Cloudinary · Render

---

## Setup

### 1. Cloudinary (kostenlos)
1. [cloudinary.com](https://cloudinary.com) → Sign Up
2. Dashboard → API Keys → notiere:
   - `Cloud Name`
   - `API Key`
   - `API Secret`

### 2. GitHub Repo
```bash
git init
git add .
git commit -m "init"
git remote add origin https://github.com/BW2030/show.git
git push -u origin main
```

### 3. Render deployen
1. [render.com](https://render.com) → New Web Service → GitHub Repo verbinden
2. Einstellungen:
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn server:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120`
   - **Instance Type:** Free

3. Environment Variables:
   | Key | Value |
   |-----|-------|
   | `CLOUDINARY_CLOUD_NAME` | dein Cloud Name |
   | `CLOUDINARY_API_KEY` | dein API Key |
   | `CLOUDINARY_API_SECRET` | dein API Secret |

4. **Deploy** → warten bis Live ✓

---

## URLs

| | URL |
|--|--|
| 🎬 Diashow | `https://deine-app.onrender.com` |
| 📱 Upload | `https://deine-app.onrender.com/upload` |

---

## Tasten

| Taste | Funktion |
|-------|----------|
| `F` | Fullscreen |
| `Q` | QR-Code einblenden |
| Doppelklick | Fullscreen |

---

## Einstellungen

In `static/slideshow.html` oben im Script:

```js
const SLIDE_DURATION = 5000;  // ms pro Bild
const QR_SHOW_EVERY  = 5;     // alle N Folien QR einblenden
const QR_DURATION    = 7000;  // ms QR sichtbar
```

---

## Hinweis

Render Free Tier schläft nach 15 Min. Inaktivität ein.  
Vor dem Event einmal die Seite aufrufen → dann läuft sie durch.
