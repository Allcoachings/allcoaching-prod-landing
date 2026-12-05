"""Cover for coaching-centre-chalane-ke-niyam (Hinglish, premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_niyam_build.py
Then:  python3 scripts/premium_figures.py figures/coaching-centre-chalane-ke-niyam.json cover
No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'coaching-centre-chalane-ke-niyam'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Coaching Centre Guidelines 2024", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Coaching centre ke niyam, <span class=bl>seedhi bhasha me.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Registration, 16 saal ki umr, fees refund, infrastructure aur counselling: ek practical checklist.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/batches-create-timetable", "crop": [250, 40, 1000, 470], "x": 410, "y": 64, "w": 380,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/course-buy-m", "crop": [0, 400], "x": 372, "y": 200, "w": 165, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
