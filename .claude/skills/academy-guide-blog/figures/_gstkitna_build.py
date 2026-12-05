"""Cover for coaching-par-gst-kitna-lagta-hai (Hinglish, premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_gstkitna_build.py
Then:  python3 scripts/premium_figures.py figures/coaching-par-gst-kitna-lagta-hai.json cover
No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'coaching-par-gst-kitna-lagta-hai'

F = [{"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "GST on coaching · SAC 999293", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Coaching fees par GST: <span class=bl>kitna, kab, kaise.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "18% rate, registration ki limit, invoice me kya likhna hai, aur online course par GST.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [284, 186, 760, 420], "x": 410, "y": 64, "w": 380,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/course-buy-m", "crop": [0, 400], "x": 372, "y": 200, "w": 165, "z": 3},
]}]

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
