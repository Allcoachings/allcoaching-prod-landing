"""Figures for how-to-stop-cheating-in-online-coaching-tests (premium system, 5 Dec 2026).

Run from .claude/skills/academy-guide-blog:  python3 figures/_cheat_build.py
Then:  python3 scripts/premium_figures.py figures/how-to-stop-cheating-in-online-coaching-tests.json
No plan, price, fee, seat count or iOS rule inside any image.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'how-to-stop-cheating-in-online-coaching-tests'

CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
X = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center">'
     '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" '
     'stroke-linecap="round"/></svg></span>')
ARROW = ('<svg width="14" height="14" viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="#2B44FF" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def row(icon, t, col='#151515', last=False):
    return (f'<div style="display:flex;gap:9px;align-items:center;font:500 12px/1.3 Inter;color:{col};'
            f'margin:0 0 {0 if last else 11}px">{icon}<span>{t}</span></div>')


def ey(text, x, y, color='#6B7080', w=260):
    return {"type": "text", "font": "mono", "html": text, "x": x, "y": y, "size": 9.5, "ls": "0.1em",
            "color": color, "w": w, "style": "text-transform:uppercase"}


F = []

# cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Online tests · coaching", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Make copying in home tests <span class=bl>slow and not worth it.</span>",
     "x": 56, "y": 92, "size": 36, "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Random order, a tight timer, one attempt, and time taken next to every score.",
     "x": 56, "y": 236, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/tests-results-rank", "crop": [340, 462, 602, 428], "x": 400, "y": 64, "w": 440,
     "url": "studio.allcoaching.in"},
    {"type": "phone", "src": "student/test-runner-m", "crop": [0, 700], "x": 372, "y": 178, "w": 170, "z": 3},
]})

# 1 how they copy -> what works against it (illustration)
routes = [("Screenshots in the group", "Tight timer, your own numbers"),
          ("Same answers, same order", "Random question order"),
          ("A second phone", "Classroom test for what counts"),
          ("The early finisher", "One short, fixed window"),
          ("Another tab", "Two-step questions, screen lock in the app")]
L = [ey("How students copy", 34, 26), ey("What works against it", 330, 26, '#2B44FF')]
for i, (a, b) in enumerate(routes):
    y = 54 + i * 70
    L.append({"type": "card", "x": 28, "y": y, "w": 262, "h": 56, "pad": 0, "html":
              f'<div style="display:flex;align-items:center;gap:12px;height:100%;padding:0 16px">'
              f'<span style="font:500 10px/1 JetBrains Mono;color:#8A8F9E">{i+1:02d}</span>'
              f'<span style="font:700 13.5px/1.2 Inter;letter-spacing:-.01em">{a}</span></div>'})
    L.append({"type": "html", "x": 296, "y": y + 21, "html": ARROW})
    L.append({"type": "card", "x": 322, "y": y, "w": 262, "h": 56, "pad": 0, "html":
              f'<div style="display:flex;align-items:center;gap:10px;height:100%;padding:0 16px">{CK}'
              f'<span style="font:600 12.5px/1.25 Inter;color:#151515">{b}</span></div>'})
F.append({"name": "how-they-copy", "h": 420, "glows": [[75, 50, 0.16, 420]], "layers": L})

# 2 eight methods (blue = needs no software)
items = [("Random question order", "A different sequence per student"), ("Shuffled options or two sets", "Breaks “the answer is C”"),
         ("Tight time limit", "No slack to ask or search"), ("One attempt", "No trial run to see the paper"),
         ("Short test window", "Everyone starts together"), ("Late answer release", "Key hidden until all finish"),
         ("Paper design", "Own numbers, two-step questions"), ("Low stakes", "Practice at home, selection in class")]
L = []
for i, (t, s) in enumerate(items):
    c, r = i % 2, i // 2
    blue = i >= 6
    num_col = '#fff' if blue else '#2B44FF'
    sub_col = 'rgba(255,255,255,.78)' if blue else '#6B7080'
    L.append({"type": "card", "tone": "blue" if blue else "", "x": 28 + c * 284, "y": 26 + r * 84, "w": 270, "h": 72, "pad": 0,
              "html": f'<div style="display:flex;align-items:center;gap:14px;height:100%;padding:0 18px">'
                      f'<span style="font:500 11px/1 JetBrains Mono;color:{num_col};letter-spacing:.06em">{i+1:02d}</span>'
                      f'<span><span style="display:block;font:700 14px/1.2 Inter;letter-spacing:-.01em;margin-bottom:4px">{t}</span>'
                      f'<span style="display:block;font:400 11px/1.3 Inter;color:{sub_col}">{s}</span></span></div>'})
L.append({"type": "html", "x": 30, "y": 372, "html":
          '<div style="display:flex;align-items:center;gap:8px;font:500 11px/1 Inter;color:#6B7080">'
          '<span style="width:12px;height:12px;border-radius:4px;background:#2B44FF;display:block"></span>Needs no software at all</div>'})
F.append({"name": "eight-methods", "h": 400, "glows": [[50, 50, 0.14, 520]], "layers": L})

# 3 can reduce vs cannot stop, around the real test screen
F.append({"name": "can-cannot", "h": 410, "glows": [[50, 50, 0.2, 380]], "layers": [
    ey("On the test screen · reduced", 22, 26, '#2B44FF', 190),
    ey("In the room · no tool stops", 404, 26, '#6B7080', 190),
    {"type": "card", "x": 18, "y": 104, "w": 196, "pad": 16, "html":
     row(CK, "Answer strings shared by question number") + row(CK, "The key leaking while the test is open") +
     row(CK, "Searching in another tab", last=True)},
    {"type": "phone", "src": "student/test-runner-m", "crop": [0, 590], "x": 220, "y": 52, "w": 170, "z": 2},
    {"type": "card", "x": 396, "y": 104, "w": 196, "pad": 16, "html":
     row(X, "A second phone on the desk", '#6B7080') + row(X, "A helper sitting in the room", '#6B7080') +
     row(X, "A photo of the screen", '#6B7080', last=True)},
    {"type": "pill", "text": "Home for practice, classroom for selection", "x": 150, "y": 348, "tone": "blue", "icon": "check", "z": 3},
]})

# 4 rules: question list + Rules card
F.append({"name": "rules", "h": 430, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/tests-editor-rules", "crop": [340, 106, 602, 440], "x": 22, "y": 56, "w": 400},
    {"type": "window", "src": "studio/tests-editor-rules", "crop": [976, 106, 300, 266], "chrome": False,
     "x": 380, "y": 130, "w": 210, "z": 2},
    {"type": "pill", "text": "Time, marks, wrong answer, attempts", "x": 330, "y": 16, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Correct option on every question", "x": 40, "y": 392, "icon": "check", "z": 3},
]})

# 5 second set: drop zone + Organisation card
F.append({"name": "second-set", "h": 400, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/tests-new-test", "crop": [324, 424, 634, 300], "x": 22, "y": 40, "w": 410},
    {"type": "window", "src": "studio/tests-new-test", "crop": [976, 330, 300, 326], "chrome": False,
     "x": 384, "y": 120, "w": 206, "z": 2},
    {"type": "pill", "text": "Word or CSV paper, a second set in minutes", "x": 40, "y": 340, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Type, level, language", "x": 420, "y": 80, "icon": "check", "z": 3},
]})

# 6 window: published test, its courses, Results tab
F.append({"name": "window", "h": 400, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/tests-editor-questions", "crop": [324, 110, 634, 380], "x": 22, "y": 34, "w": 410},
    {"type": "window", "src": "studio/tests-editor-questions", "crop": [976, 196, 300, 228], "chrome": False,
     "x": 384, "y": 150, "w": 206, "z": 2},
    {"type": "pill", "text": "Status decides who can take it", "x": 384, "y": 108, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Published inside your course", "x": 40, "y": 350, "icon": "check", "z": 3},
]})

# 7 results signals: rank table + After the test switches
F.append({"name": "results-signals", "h": 480, "glows": [[60, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/tests-results-rank", "crop": [340, 462, 602, 428], "x": 22, "y": 30, "w": 420},
    {"type": "window", "src": "studio/tests-results-rank", "crop": [976, 452, 300, 166], "chrome": False,
     "x": 380, "y": 346, "w": 210, "z": 2},
    {"type": "pill", "text": "Time taken next to every score", "x": 40, "y": 400, "tone": "blue", "icon": "check", "z": 3},
]})

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
