"""Cover for up-pcs-j-judiciary-coaching-own-app, premium system, 9 Dec 2026.
Run from .claude/skills/academy-guide-blog:  python3 figures/_sebi_build.py
Then:  python3 scripts/premium_figures.py figures/up-pcs-j-judiciary-coaching-own-app.json cover
In-article figures come from the shared _library. No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
DARKSB = '.ph .sb{color:#fff}.ph .sb .ic i{background:#fff}'
slug = 'up-pcs-j-judiciary-coaching-own-app'
cover = {"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Judiciary faculty · UP PCS-J", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 340, "style": "text-transform:uppercase"},
    {"type": "text", "html": "PCS-J coaching.<br><span class=bl>On your own app.</span>", "x": 56, "y": 92, "size": 33, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 330},
    {"type": "text", "html": "Law and GK mocks with negative marking, bare-act notes and live answer writing.", "x": 56, "y": 192, "size": 14, "weight": 300, "lh": 1.45,
     "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/pdfs-library", "crop": [300, 50, 1000, 450], "x": 425, "y": 70, "w": 350, "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/test-leaderboard-m", "crop": [0, 760], "x": 372, "y": 180, "w": 208, "z": 3, "frame": "pro"},
]}
json.dump({"slug": slug, "figures": [cover]}, open(os.path.join(HERE, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', slug)
