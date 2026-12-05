"""Covers for course-leaked-on-telegram-what-to-do (English) and
course-leak-telegram-par-kya-kare (Hinglish), premium system, 5 Dec 2026.

Run from .claude/skills/academy-guide-blog:  python3 figures/_leak_build.py
Then:  python3 scripts/premium_figures.py figures/<slug>.json cover   (for each slug)
In-article figures come from the shared _library. No plan, price, fee, seat count or iOS rule inside the image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DARKSB = '.ph .sb{color:#fff}.ph .sb .ic i{background:#fff}'


def cover(eyebrow, title, line, size=34, line_y=250, title_w=330):
    return {"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
        {"type": "text", "font": "mono", "html": eyebrow, "x": 56, "y": 64, "size": 11, "ls": "0.16em",
         "color": "rgba(255,255,255,.6)", "w": 340, "style": "text-transform:uppercase"},
        {"type": "text", "html": title, "x": 56, "y": 92, "size": size, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": title_w},
        {"type": "text", "html": line, "x": 56, "y": line_y, "size": 14, "weight": 300, "lh": 1.45,
         "color": "rgba(255,255,255,.72)", "w": 290},
        {"type": "window", "src": "studio/pdfs-upload-watermark", "crop": [330, 338, 950, 410], "x": 425, "y": 70, "w": 350,
         "url": "studio.allcoaching.in"},
        {"type": "phone", "src": "student/pdf-viewer-m", "crop": [0, 430], "x": 385, "y": 205, "w": 165, "z": 3},
    ], "css": DARKSB}


SETS = {
    'course-leaked-on-telegram-what-to-do': cover(
        "Course leaked · the first day",
        "Course leaked on Telegram? <span class=bl>What to do today.</span>",
        "Evidence, the official report forms, Indian law, and how to trace the next leak."),
    'course-leak-telegram-par-kya-kare': cover(
        "Course leak · pehla din",
        "Course Telegram par leak ho gaya? <span class=bl>Aaj kya karein.</span>",
        "Saboot, official report form, Indian kanoon, aur agla leak kaise pakdein.", size=32, line_y=262),
}

for slug, f in SETS.items():
    json.dump({"slug": slug, "figures": [f]}, open(os.path.join(HERE, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', slug)
