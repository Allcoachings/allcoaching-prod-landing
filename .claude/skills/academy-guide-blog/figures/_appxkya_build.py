"""Cover for appx-classplus-teachmint-kya-hai (Hinglish explainer, 5 Dec 2026).

Only a cover: the post uses shared library figures in the body. No competitor logos,
no prices inside the image.
Run from the skill folder:  python3 figures/_appxkya_build.py
"""
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
SLUG = 'appx-classplus-teachmint-kya-hai'
P = f'figures/{SLUG}.json'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Explainer · coaching platforms", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "AppX, Classplus, Teachmint <span class=bl>asal mein kya hain?</span>", "x": 56, "y": 92, "size": 36,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Teen naam, teen alag kaam. Aur apni academy khud banane ka chautha raasta.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/app-build-steps", "crop": [240, 30, 900, 640], "x": 400, "y": 60, "w": 440,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 372, "y": 178, "w": 170, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(P, 'w'), indent=1, ensure_ascii=False)
print('wrote', P, [f['name'] for f in F])
