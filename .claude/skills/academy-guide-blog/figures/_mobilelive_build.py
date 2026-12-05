"""Cover for online-class-kaise-le-mobile-se (Hinglish, premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_mobilelive_build.py
Then:  python3 scripts/premium_figures.py figures/online-class-kaise-le-mobile-se.json cover
No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'online-class-kaise-le-mobile-se'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Live class · mobile se", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Phone se online class, <span class=bl>bina tension ke.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "YouTube Live, Zoom aur Google Meet ki limits, simple setup, aur apna live room kab.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/live-new-class", "crop": [440, 356, 360, 280], "x": 470, "y": 70, "w": 300,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/live-class-m", "crop": [0, 700], "x": 372, "y": 218, "w": 165, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
