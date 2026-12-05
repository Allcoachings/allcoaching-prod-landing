"""Cover for coaching-ka-naam-kya-rakhe (Hinglish, premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_naam_build.py
Then:  python3 scripts/premium_figures.py figures/coaching-ka-naam-kya-rakhe.json cover
No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'coaching-ka-naam-kya-rakhe'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Coaching name list · 2026", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Coaching ka naam <span class=bl>aisa rakhiye jo yaad rahe.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Hindi, Sanskrit aur English naam, formulas, aur domain, trade mark aur Google ke checks.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/app-build-steps", "crop": [432, 94, 660, 300], "x": 410, "y": 64, "w": 380,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 372, "y": 200, "w": 165, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
