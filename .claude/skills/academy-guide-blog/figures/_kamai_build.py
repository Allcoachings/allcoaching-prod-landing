"""Cover for online-padhakar-kitna-kama-sakte-hain (Hinglish earnings maths, 5 Dec 2026).

Only a cover: the post uses shared library figures in the body. No plan prices inside the image.
Run from the skill folder:  python3 figures/_kamai_build.py
"""
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
SLUG = 'online-padhakar-kitna-kama-sakte-hain'
P = f'figures/{SLUG}.json'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Kamai ka hisaab · udaharan", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Online padhakar <span class=bl>kitna kama sakte hain?</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Students × fees − platform − gateway − GST. Koi average nahi, asli hisaab.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/transactions-detail", "crop": [250, 40, 900, 640], "x": 400, "y": 60, "w": 440,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 372, "y": 178, "w": 170, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(P, 'w'), indent=1, ensure_ascii=False)
print('wrote', P, [f['name'] for f in F])
