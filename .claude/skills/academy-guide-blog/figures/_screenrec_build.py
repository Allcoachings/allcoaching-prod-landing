"""Cover for best-screen-recorder-for-software-tutorials (premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_screenrec_build.py
Then:  python3 scripts/premium_figures.py figures/best-screen-recorder-for-software-tutorials.json cover
In-article figures come from the shared _library. No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'best-screen-recorder-for-software-tutorials'
DARKSB = '.ph .sb{color:#fff}.ph .sb .ic i{background:#fff}'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Screen recording · software tutorials", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 330, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Record Excel, Tally and code <span class=bl>so every click is readable.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Cursor, zoom, clean audio and a small file, then sell it from your own academy.",
     "x": 56, "y": 240, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/videos-library", "crop": [284, 196, 620, 470], "x": 400, "y": 60, "w": 440,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/video-player-m", "crop": [36, 450], "x": 386, "y": 200, "w": 172, "z": 3, "sb": "#000"},
], "css": DARKSB}]

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figure')
