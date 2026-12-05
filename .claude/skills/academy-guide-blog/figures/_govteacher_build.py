"""Covers for can-government-teachers-do-online-coaching (English) and
sarkari-teacher-online-coaching-kar-sakta-hai (Hinglish), premium system, 5 Dec 2026.

Run from .claude/skills/academy-guide-blog:  python3 figures/_govteacher_build.py
Then:  python3 scripts/premium_figures.py figures/<slug>.json cover   (for each slug)
No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def cover(eyebrow, title, line, title_w=330, size=34, line_y=250):
    return {"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
        {"type": "text", "font": "mono", "html": eyebrow, "x": 56, "y": 64, "size": 11, "ls": "0.16em",
         "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
        {"type": "text", "html": title, "x": 56, "y": 92, "size": size, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": title_w},
        {"type": "text", "html": line, "x": 56, "y": line_y, "size": 14, "weight": 300, "lh": 1.45,
         "color": "rgba(255,255,255,.72)", "w": 290},
        {"type": "window", "src": "studio/live-classes", "crop": [284, 150, 950, 560], "x": 410, "y": 64, "w": 380,
         "url": "studio.allcoaching.in"},
        {"type": "phone", "src": "student/course-modules-m", "crop": [0, 420], "x": 372, "y": 200, "w": 165, "z": 3},
    ]}


SETS = {
    'can-government-teachers-do-online-coaching': cover(
        "Government teachers · the rules",
        "Can a government teacher <span class=bl>teach online for money?</span>",
        "RTE Section 28, CCS Rule 15 and your state's rules, quoted from the official text."),
    'sarkari-teacher-online-coaching-kar-sakta-hai': cover(
        "Sarkari teacher · niyam",
        "Sarkari teacher aur online coaching: <span class=bl>niyam kya kehte hain?</span>",
        "RTE Section 28, CCS Rule 15 aur state ke niyam, asli sarkari text se.", size=32, line_y=262),
}

for slug, f in SETS.items():
    json.dump({"slug": slug, "figures": [f]}, open(os.path.join(HERE, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', slug)
