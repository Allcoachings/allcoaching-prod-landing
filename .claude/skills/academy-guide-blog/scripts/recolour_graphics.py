"""Give the hand-drawn SVG infographics the colourful look (owner, 2026-12-24) and export WebP.

Usage: python recolour_graphics.py <slug>[/<name>] ...        (brand_graphics.py output, any slug)

Works on the finished SVG, so the words and numbers in a graphic never change. Per graphic:
background wash in one of the studio's card hues, icon tiles and sticky notes in cycling colours,
current studio and student screens in place of the retired mock dashboard. Blue stays the accent
for ticks, highlighted words and buttons. Running it twice is safe: a done SVG is only re-exported.
"""
import base64, hashlib, io, os, re, subprocess, sys, tempfile, zlib
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium_figures import HUES, PATCH, ROOT
from export_graphics import FONTS, JS

SH = os.path.join(ROOT, 'assets', 'x', 'shots')
ORDER = ['blue', 'course', 'pay', 'coupon', 'batch', 'live', 'pdf', 'link', 'tests', 'data']
TILES = ['#2B44FF', '#7C3AED', '#0EA5E9', '#E11D48', '#EA7A0B', '#0D9488', '#DB2777', '#16A34A']
NOTES = ['#FFE59A', '#FFCBDC', '#BDEFD6', '#C3E3FF', '#DDD0FF', '#FFD3B0']
# md5 of the retired screenshot -> (current shot, size)
SWAP = {'1481b568': ('studio/dashboard-home', (1440, 900)), '2f07e28d': ('studio/courses-list', (1440, 900)),
        '028c1869': ('studio/courses-list', (1440, 900)), '1e15edb4': ('studio/domain-dns-records', (1440, 900)),
        '4a6ed3f3': ('studio/integrations', (1440, 900)), 'b97d4da9': ('studio/theme-editor', (1440, 900)),
        '06d7e89a': ('student/home-m', (585, 1266))}
_c = {}


def mix(h, k, base=(255, 255, 255)):
    c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x * k + y * (1 - k)) for x, y in zip(c, base))


def shot(key):
    if key not in _c:
        src, size = SWAP[key]
        im = Image.open(os.path.join(SH, src + '.webp')).convert('RGB')
        k = im.width / 1600
        for c, x, y, w, h in PATCH.get(src, []) if src.startswith('studio/') else []:
            if c[0] != '#':
                im.paste(Image.open(os.path.join(SH, 'covers', c + '.webp')).resize((round(w * k), round(h * k))), (round(x * k), round(y * k)))
        im = im.resize((size[0], round(im.height * size[0] / im.width))).crop((0, 0, *size))
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=88)
        _c[key] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return _c[key]


def recolour(t, slug, name, idx):
    if 'data-look="2027"' in t:
        return t
    hue = ORDER[(zlib.crc32(slug.encode()) + idx) % len(ORDER)]
    a, b = HUES[hue]
    n = zlib.crc32((slug + name).encode())
    t = re.sub(r'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)', lambda m: shot(k) if (k := hashlib.md5(m.group(1).encode()).hexdigest()[:8]) in SWAP else m.group(0), t)
    t = t.replace('<svg ', '<svg data-look="2027" ', 1)
    # washes
    t = t.replace('stop-color="#FBFBFE"', f'stop-color="{mix(b, .26)}"').replace('<stop offset=".55" stop-color="#F3F4FC"/>', f'<stop offset=".5" stop-color="{mix(a, .10)}"/>')
    t = t.replace('stop-color="#E8EBFF"', f'stop-color="{mix(a, .42)}"')
    t = t.replace('stop-color="#F2F2F4"', f'stop-color="{mix(b, .50)}"').replace('stop-color="#E6E6EA"', f'stop-color="{mix(b, .22)}"')
    t = t.replace('<stop offset="0" stop-color="#2B44FF" stop-opacity=".10"/><stop offset="1" stop-color="#2B44FF" stop-opacity="0"/>',
                  f'<stop offset="0" stop-color="{b}" stop-opacity=".50"/><stop offset="1" stop-color="{b}" stop-opacity="0"/>')
    # small icon tiles cycle, big dark panels take a deep shade of the hue
    cnt = [n]

    def rect(m):
        s = m.group(0)
        w = float(re.search(r'\bwidth="([\d.]+)"', s).group(1))
        if '"#1B1E2E"' in s:
            if w <= 110:
                cnt[0] += 1
                return s.replace('#1B1E2E', TILES[cnt[0] % len(TILES)])
            r, g, bl = (int(a[i:i + 2], 16) for i in (1, 3, 5))
            return s.replace('#1B1E2E', '#2A2170' if r > bl else mix(a, .42, (14, 14, 40)))   # warm hues would turn brown
        if '"#EFE6D2"' in s:
            cnt[0] += 1
            return s.replace('#EFE6D2', NOTES[cnt[0] % len(NOTES)])
        return s
    t = re.sub(r'<rect\b[^>]*>', rect, t)

    def tint(m):   # pale tile with a blue icon -> pastel tile, icon in the same hue
        cnt[0] += 1
        c = TILES[cnt[0] % len(TILES)]
        return m.group(1).replace('#E8ECFF', mix(c, .17)) + m.group(2) + m.group(3).replace('#2B44FF', c)
    t = re.sub(r'(<rect\b[^>]*fill="#E8ECFF"[^>]*>)((?:</g>)?)(<g\b[^>]*stroke="#2B44FF"[^>]*>)', tint, t)
    return t.replace('fill="#5B6070"', 'fill="#3B4056"')   # muted text: darker on the wash


def main():
    jobs, tmp = {}, tempfile.mkdtemp(prefix='rc-')
    for arg in sys.argv[1:]:
        slug, _, only = arg.partition('/')
        d = os.path.join(ROOT, 'assets', 'blog', slug)
        names = sorted(f[:-4] for f in os.listdir(d) if f.endswith('.svg') and f != 'cover.svg')
        for i, name in enumerate(names):
            if only and name != only or not os.path.exists(f'{d}/{name}.webp'):
                continue
            p = f'{d}/{name}.svg'
            t = recolour(open(p, encoding='utf-8').read(), slug, name, i)
            open(p, 'w', encoding='utf-8', newline='\n').write(t)
            key = f'{slug}__{name}'
            open(f'{tmp}/{key}.svg', 'w', encoding='utf-8').write(t)
            jobs[key] = f'{d}/{name}.webp'
    open(tmp + '/r.js', 'w').write(JS)
    root = subprocess.run('npm root -g', shell=True, capture_output=True, text=True).stdout.strip()
    os.makedirs(tmp + '/o')
    subprocess.run(['node', tmp + '/r.js', tmp, tmp + '/o', '', FONTS], check=True, env={**os.environ, 'NODE_PATH': root}, stdout=subprocess.DEVNULL)
    for k, dst in jobs.items():
        Image.open(f'{tmp}/o/{k}.png').convert('RGB').save(dst, 'WEBP', quality=86, method=5)
    print(len(jobs), 'exported')


if __name__ == '__main__':
    main()
