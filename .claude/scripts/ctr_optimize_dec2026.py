"""CTR batch from the GSC export of 2026-12-05 (last 28 days: ~115,900 impressions, ~1,135 clicks).
77% of impressions are navigational Classplus DIY/login queries; the rest are fixed here where the query list
shows a clear mismatch between what people type and the title. Query evidence in the comments."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ctr_optimize_nov2026 as base
base.CHANGES = [
    # 41,724 impr, 0.06%, pos 5.2. "classplus diy" 25,895, "diy classplus" 3,604, "classplus diy login" 3,310: people want the Classplus login.
    # Login URL re-checked in a browser on 5 Dec 2026 (classplusapp.com/diy redirects to /diy/login). Title now also names the alternative.
    ('blog/classplus-diy-alternative.html', 'Classplus DIY: Login, Price and Own-App Alternative (2026)',
     'Classplus DIY login is at classplusapp.com/diy/login (checked 5 Dec 2026). Listed price ₹29,999 a year, what is not stated, and an option from ₹3,999 a month at 0%.'),
    # 5,969 impr, 0.42%, pos 5.0. "999293" 456, "999293 sac" 253, "sac 999293" 135, "hsn 999293" 102, "gst on coaching fees" 82: 4 clicks.
    ('blog/gst-for-coaching-institutes-india.html', 'SAC Code 999293 for Coaching: 18% GST, Rules and ITC (2026)',
     'SAC 999293 covers commercial training and coaching: 18% GST as CGST plus SGST or IGST, registration above ₹20 lakh, tax invoices, ITC and reverse charge. Not tax advice.'),
    # 8,918 impr, 0.5%, pos 7.0. Devanagari queries: "ट्यूशन" 398, "ऑनलाइन ट्यूशन कैसे पढ़ाएं" 75, "ट्यूशन क्लास" 37; "online tuition kaise padhaye" 63 + 57.
    ('blogs/hinglish/online-tuition-class-kaise-shuru-kare-aur-paise-kamaye.html', 'Online Tuition Kaise Padhaye | ऑनलाइन ट्यूशन कैसे पढ़ाएं',
     'Online tuition kaise padhaye aur ghar se kaise start kare? ऑनलाइन ट्यूशन का 2026 roadmap: setup, fees, pehle 10 paying students aur pehli kamai.'),
    # 3,585 impr, 1.34%. "screen recording tool ... free plan" (8 variants, ~370 impr, 0 clicks), "how to record video lecture on laptop for free" 57.
    ('blog/best-free-tools-for-teachers-to-record-lectures.html', 'Free Screen Recording Software for Teachers: 6 Tools (2026)',
     'Free screen recording software to record lectures and tutorials on a laptop: OBS Studio, Loom, ScreenPal, DaVinci Resolve, CapCut and Descript, with free-plan limits.'),
    # 3,813 impr, 2.28%. "coaching name" 60, "coaching name ideas" 54, "1000 coaching name ideas" 34, "best coaching name list" 33, "coaching ka name list" 12.
    ('blog/coaching-institute-name-ideas.html', 'Coaching Name Ideas: 80 Coaching Centre Names List (2026)',
     'Coaching name ideas: a list of 80 coaching centre and institute names by exam and skill, Hindi and Sanskrit options, naming formulas, and domain and trade mark checks.'),
    # 1,439 impr, 1.53%. "digital board software for teaching" 13, "note software for digital board" 15, "best software for teaching with pen tablet" 11.
    ('blog/best-software-for-live-teaching-on-digital-board.html', 'Digital Board Software for Teaching: Free Options (2026)',
     'Digital board software for teaching live in 2026: free options compared for students who watch on a phone, the hardware you need, and turning each board into notes.'),
    # 870 impr, 1.15%. "graphy pricing" 153 @4.3, 0 clicks: the title already gave the full answer.
    ('vs/graphy.html', 'Graphy Pricing 2026: Plans, 5–10% Fee and Real Yearly Cost',
     'Graphy pricing in 2026: ₹24,999, ₹49,999 or ₹99,999 a year, plus a 10%, 7.5% or 5% fee on every sale. What you pay in total, next to AllCoaching at 0% from ₹3,999 a month.'),
]
if __name__ == '__main__':
    base.run('--dry-run' in sys.argv)
