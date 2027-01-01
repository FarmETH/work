import json, re, os, sys, html
sys.path.insert(0, '.')
from items import CATS as OLD
from tags import CATS, BRANCHES, TAGS, ADDR, UNION

# local clone of the main page repo (FarmETH/FarmETH.github.io); the short addresses are written there
SITE = os.environ.get('SITE', os.path.expanduser('~/Movies/BuiltImpossible/FarmETH.github.io'))
ALL = {**CATS, **{c: u[:4] for c, u in UNION.items()}}

U = 'https://farmeth.github.io/'
BASE = U + 'work/'
meta = json.load(open('meta.json'))
e = html.escape


def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60]
def url(p): return p if p.startswith('http') else U + p.replace('FarmETH.github.io/', '')


def mmss(d):
    d = int(round(d)); return f'{d//60}:{d % 60:02d}'


# ---------- data ----------
seen, WORKS = set(), []
for c in OLD:
    for k, src, t, d, link in c[3]:
        if src in seen: continue
        seen.add(src)
        m = meta.get(slug(src), {})
        if not m.get('ok'): print('SKIPPED (not live yet, or no thumbnail):', src); continue
        w, h = m.get('w', 16), m.get('h', 10)
        WORKS.append(dict(id=slug(src), kind=k, src=src, title=t, note=d, link=link,
                          w=w, h=h, dur=m.get('dur', 0), vertical=h > w,
                          tags=TAGS[src].split(), new=src.startswith('concepts/')))
json.dump(WORKS, open('works.json', 'w'), indent=1, ensure_ascii=False)
ORDER = {'y': 0, 'v': 1, 'p': 2}


def in_cat(cid):  # new samples first (in the order of samples.py), then pieces where this is the main category
    if cid in UNION:
        ids = UNION[cid][4]
        ws = [w for w in WORKS if w['kind'] == 'v' and set(ids) & set(w['tags'])]
        return sorted(ws, key=lambda w: (not w['new'], min(w['tags'].index(c) for c in ids if c in w['tags']) > 0))
    ws = [w for w in WORKS if cid in w['tags']]
    if cid in ('shorts', 'youtube', 'web'):
        return sorted(ws, key=lambda w: (not w['new'], ORDER[w['kind']], w['tags'].index(cid) > 0))
    return sorted(ws, key=lambda w: (w['kind'] == 'p', not w['new'], w['tags'].index(cid) > 0))


FEAT = {'shorts': 'vexora-one-way-doors/vexora_one_way_doors.mp4', 'youtube': 'tosco-showreel/videos/why-musk-spacex-shares.mp4',
        'talking-head': 'tosco042/founder-shorts/3-40000-messages.mp4', 'ads': 'concepts/zyke-band/film.mp4',
        'ai-video': 'the-bride-asked-for-me/film.mp4', 'motion': 'concepts/parga-japon/film.mp4',
        'animation': 'tosco-showreel/videos/lumi-the-last-letter.mp4', 'saas': 'video-samples/saas-explainers/cashlane.mp4',
        'apps': 'tosco042/qisma/v2_s2_en_916.mp4', '3d': 'tosco-showreel/videos/maple-street.mp4',
        'hardware': 'concepts/coprod/film.mp4', 'web': 'concepts/sfs/', 'trailers': 'concepts/polden-trailer/film.mp4',
        'lessons': 'concepts/mynd/film.mp4', 'maps': 'concepts/parga-japon/film.mp4', 'product-films': 'concepts/circuit-ninja/film.mp4',
        'ecommerce': 'pharma-vial-sample/img/turntable.mp4', 'brand': 'vexora-logo/media/Vexora_logo_rotating.mp4'}


def stats(ws):
    vids = [w for w in ws if w['kind'] == 'v']
    mins = sum(w['dur'] for w in vids) / 60
    return dict(n=len(ws), vids=len(vids), mins=mins,
                vert=sum(1 for w in vids + [x for x in ws if x['kind'] == 'y'] if w['vertical']),
                horiz=sum(1 for w in vids if w['w'] > w['h'] * 1.1),
                pages=sum(1 for w in ws if w['kind'] == 'p'),
                live=sum(1 for w in ws if w['kind'] == 'y'))


def ratio(w):
    r = w['h'] / w['w']
    return '9:16' if r > 1.5 else '4:5' if r > 1.1 else '1:1' if r > 0.9 else '16:9'


def fmt_min(m): return f'{m:.0f}' if m >= 10 else f'{m:.1f}'


# ---------- shared pieces ----------
CSS = open('style.css').read()
JS = open('app.js').read()
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600;700&display=swap" rel="stylesheet">'
HONEST = ('<p class="honest"><b>Honest label.</b> Everything here is self-made: spec samples, concepts and practice re-cuts, '
          'unless a card says it is live on my own channel. A brand name only shows who a sample was made for.</p>')
PLAY = '<span class="play" aria-hidden="true"><svg width="18" height="20" viewBox="0 0 18 20"><path d="M0 0l18 10L0 20z" fill="#111"/></svg></span>'

SHORT = {'shorts': 'Shorts & Reels', 'youtube': 'YouTube', 'talking-head': 'Talking-head', 'ads': 'Ads', 'ai-video': 'AI video',
         'motion': 'Motion graphics', 'animation': '2D animation', 'saas': 'SaaS films', 'apps': 'App teasers',
         '3d': '3D & Blender', 'hardware': 'Hardware', 'trailers': 'Trailers', 'lessons': 'Lessons', 'maps': 'Maps & travel',
         'product-films': 'Product films', 'web': 'Websites', 'ecommerce': 'Shopify & SEO', 'brand': 'Brand & icons'}
def short(cid): return SHORT[cid]
def to(up, cid): return f'/{ADDR[cid]}/' if up == '/work/' or cid in UNION else f'{up}{cid}/'  # short pages link to short pages


def head(title, desc, og, path, up, base=BASE, extra=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}{og}"><meta property="og:url" content="{base}{path}">{extra}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23111'/%3E%3Ccircle cx='16' cy='16' r='6' fill='%23ffb84a'/%3E%3C/svg%3E">
{FONT}<style>{CSS}</style></head><body>'''


def topbar(cur, up):
    chips = ''
    for b in BRANCHES:
        chips += f'<span class="navb">{e(b)}</span>'
        for cid, c in CATS.items():
            if c[1] == b:
                chips += f'<a href="{to(up, cid)}"{" class=on aria-current=page" if cid == cur else ""}>{e(short(cid))}</a>'
    return f'<header class="top"><div class="wrap bar"><a class="logo" href="{up}">Tosco<i>.</i></a><nav aria-label="Categories">{chips}</nav></div></header>'


def note(name, up, alt, cls=''):
    return f'<img class="hand {cls}" data-src="{up}notes/{name}.svg" alt="{e(alt)}" width="420" height="60">'


def cta(up):
    return f'''<section class="cta reveal"><div><h2>Want one made for you?</h2>
<p>Send me your brief or raw footage. I make a rough first version <em>free</em>. If you like it, I finish it properly within 24 hours with free revisions, and you pay then. If not, you owe nothing.</p></div>
{note("first-free", up, "First one free, pay only if you like it")}</section>'''


def foot(up):
    return f'<footer class="wrap"><span>Self-made, spec and concept work by Tosco</span><span><a href="{up}">The map</a> · <a href="{U}">farmeth.github.io</a></span></footer>'


LB = '<div class="lb" role="dialog" aria-modal="true" aria-label="Video player"><button class="x" aria-label="Close">×</button><video controls playsinline preload="none"></video><div class="cap"></div></div>'


def card(w, up, cur):
    k, t = w['kind'], w['title']
    ar = f"aspect-ratio:{w['w']}/{w['h']}"
    img = f'<img src="{up}thumbs/{w["id"]}.jpg" alt="" loading="lazy" decoding="async" width="{w["w"]}" height="{w["h"]}">'
    if k == 'v':
        shot = (f'<button class="shot" style="{ar}" data-v="{url(w["src"])}" data-t="{e(t)}" aria-label="Play {e(t)}, {mmss(w["dur"])}">'
                f'{img}{PLAY}<span class="time">{mmss(w["dur"])}</span><span class="fmt">{ratio(w)}</span></button>')
        more = f'<a class="go" href="{url(w["link"])}" target="_blank" rel="noopener">{"Channel" if "youtube" in w["link"] else "Case page"} ↗</a>' if w['link'] else ''
    elif k == 'y':
        shot = f'<a class="shot" style="{ar}" href="{w["link"]}" target="_blank" rel="noopener" aria-label="Watch {e(t)} on YouTube">{img}{PLAY}<span class="tag live">● Live on YouTube</span></a>'
        more = f'<a class="go" href="{w["link"]}" target="_blank" rel="noopener">Watch on YouTube ↗</a>'
    else:
        shot = f'<a class="shot" style="{ar}" href="{url(w["link"])}" target="_blank" rel="noopener" aria-label="Open {e(t)}">{img}<span class="tag">Page ↗</span></a>'
        more = f'<a class="go" href="{url(w["link"])}" target="_blank" rel="noopener">Open the page ↗</a>'
    also = [x for x in w['tags'] if x != cur]
    chips = ''.join(f'<a href="{to(up, x)}">{e(short(x))}</a>' for x in also)
    alsohtml = f'<div class="also"><span>Also in</span>{chips}</div>' if also else ''
    return f'<article class="card reveal">{shot}<div class="meta"><h3>{e(t)}</h3><p>{e(w["note"])}</p>{more}{alsohtml}</div></article>'


def scale_strip(s):
    parts = [f'<div><b data-count="{s["n"]}">{s["n"]}</b><span>pieces</span></div>']
    if s['mins'] >= 1: parts.append(f'<div><b data-count="{fmt_min(s["mins"])}">{fmt_min(s["mins"])}</b><span>min of finished video</span></div>')
    elif s['vids']: parts.append(f'<div><b data-count="{s["vids"]}">{s["vids"]}</b><span>{"video" if s["vids"]==1 else "videos"}</span></div>')
    if s['vert']: parts.append(f'<div><b data-count="{s["vert"]}">{s["vert"]}</b><span>vertical 9:16</span></div>')
    if s['horiz']: parts.append(f'<div><b data-count="{s["horiz"]}">{s["horiz"]}</b><span>horizontal 16:9</span></div>')
    if s['pages']: parts.append(f'<div><b data-count="{s["pages"]}">{s["pages"]}</b><span>live pages and sites</span></div>')
    if s['live']: parts.append(f'<div><b data-count="{s["live"]}">{s["live"]}</b><span>live on my YouTube</span></div>')
    return '<div class="scale">' + ''.join(parts) + '</div>'


# ---------- category pages ----------
def page(cid, up, path, base=BASE, extra=''):
    title, branch, job, lede = ALL[cid]
    ws = in_cat(cid)
    s = stats(ws)
    sibs = ([cid] if cid in UNION else []) + [x for x, c in CATS.items() if c[1] == branch]
    crumb = (f'<div class="crumb" data-map><a class="node root" href="{up}">Tosco</a>'
             f'<span class="node br">{e(branch)}</span><div class="sibs">'
             + ''.join(f'<a class="node leaf{" on" if x == cid else ""}" href="{to(up, x)}">{e(short(x))} <small>{len(in_cat(x))}</small></a>' for x in sibs)
             + '</div><svg class="wires" aria-hidden="true"></svg></div>')
    feat = next((w for w in ws if w['src'] == FEAT.get(cid)), None) or next((w for w in ws if w['kind'] == 'v'), None)
    featured = ''
    if feat:
        featured = (f'<section class="feat reveal"><div class="fshot">{card(feat, up, cid)}</div>'
                    f'<div class="ftext"><span class="kicker">Start with this one</span><h2>{e(feat["title"])}</h2><p>{e(feat["note"])}</p>'
                    f'{note("tap-to-play", up, "Tap any piece to play it") if feat["kind"] == "v" else ""}</div></section>')
    rest = [w for w in ws if w is not feat]
    steps = ('<ol class="steps reveal">'
             '<li><b>1</b><span>You send the brief, the footage or a link.</span></li>'
             '<li><b>2</b><span>I make a rough version for free, so you see it before you pay.</span></li>'
             '<li><b>3</b><span>I finish it properly within 24 hours, with free revisions. You pay only if you like it.</span></li></ol>')
    og = f'og/{cid}.jpg'
    h = head(f'{title} · work by Tosco', f'{s["n"]} pieces. {lede}', og, path, up, base, extra) + topbar(cid, up)
    h += (f'<main class="wrap"><section class="hero cat">{crumb}<span class="kicker">{e(branch)} · for {e(job)}</span>'
          f'<h1>{e(title)}</h1><p class="lede">{e(lede)}</p>{scale_strip(s)}{HONEST}</section>'
          f'{featured}<h2 class="sec reveal">All {s["n"]} pieces</h2><section class="grid">'
          + ''.join(card(w, up, cid) for w in rest) +
          f'</section><h2 class="sec reveal">How it works</h2>{steps}{cta(up)}</main>{foot(up)}{LB}<script>{JS}</script></body></html>')
    return h


def put(folder, h):
    os.makedirs(folder, exist_ok=True)
    open(f'{folder}/index.html', 'w').write(h)


MARK = '<meta name="generator" content="FarmETH/work build.py">'
for cid in CATS: put(cid, page(cid, '../', cid + '/'))
if os.path.isdir(SITE + '/.git'):  # the same lists at farmeth.github.io/<address>/
    for cid, addr in ADDR.items():
        f = f'{SITE}/{addr}/index.html'
        if os.path.exists(f) and MARK not in open(f).read(): sys.exit(f'{f} was not made by this script, not touching it')
        put(f'{SITE}/{addr}', page(cid, '/work/', addr + '/', U, MARK + '<meta name="robots" content="noindex">'))
    print('short addresses:', ' '.join(f'/{x}/' for x in ADDR.values()))
else: print('NO SHORT ADDRESSES WRITTEN: clone FarmETH/FarmETH.github.io and run with SITE=<folder>')

# ---------- hub ----------
WORD = {14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen', 18: 'eighteen', 19: 'nineteen', 20: 'twenty'}.get(len(CATS), str(len(CATS)))
up = './'
S = stats(WORKS)
USED = set()
cols = ''
for b in BRANCHES:
    leaves = ''
    for cid, c in CATS.items():
        if c[1] != b: continue
        ws = in_cat(cid); st = stats(ws)
        pick = [w for w in ws if w['id'] not in USED][:3]
        pick += [w for w in ws if w not in pick][:3 - len(pick)]
        USED.update(w['id'] for w in pick)
        thumbs = ''.join(f'<img src="thumbs/{w["id"]}.jpg" alt="" loading="lazy" decoding="async">' for w in pick)
        sub = f'{st["n"]} pieces' + (f' · {fmt_min(st["mins"])} min of video' if st['mins'] >= 1 else (f' · {st["vids"]} videos' if st['vids'] > 1 else ''))
        leaves += (f'<a class="node leaf" href="{cid}/" data-branch="{e(b)}"><span class="lt">{e(c[0])}</span>'
                   f'<span class="ls">{sub}</span><span class="lj">for {e(c[2])}</span><span class="lth">{thumbs}</span></a>')
    bws = [w for w in WORKS if any(CATS[t][1] == b for t in w['tags'])]
    cols += (f'<div class="col"><div class="node br" data-branch="{e(b)}"><span class="bt">{e(b)}</span>'
             f'<span class="ls">{len(bws)} pieces</span></div>{leaves}</div>')
multi = sorted(WORKS, key=lambda w: -len(w['tags']))[:3]
overlap = ''.join(
    f'<div class="ov reveal"><div class="ovimg"><img src="thumbs/{w["id"]}.jpg" alt="" loading="lazy"></div><div><h3>{e(w["title"])}</h3>'
    f'<p>One piece, {len(w["tags"])} uses:</p><div class="also">' + ''.join(f'<a href="{t}/">{e(short(t))}</a>' for t in w['tags']) + '</div></div></div>'
    for w in multi)
h = head('Work by Tosco: the map', f'{S["n"]} pieces in {len(CATS)} categories: Shorts, YouTube, motion, animation, SaaS films, 3D, ads, AI video, websites, Shopify and brand.', 'og/index.jpg', '', up) + topbar('', up)
h += (f'<main class="wrap"><section class="hero hub"><span class="kicker">Motion designer · video editor · web builder</span>'
      f'<h1>One person,<br><em>{WORD}</em> kinds of work.</h1>'
      f'<p class="lede">Each branch below is one craft. Each leaf is one kind of job, with its own link you can open on its own. Find yours, open it, and press play.</p>'
      f'{scale_strip(S)}{note("counted", up, "Every number here is counted, not guessed")}{HONEST}</section>'
      f'<section class="map reveal" data-map aria-label="Map of the work">{note("pick-your-job", up, "Pick the branch that matches your job", "maphand")}'
      f'<div class="rootrow"><div class="node root"><span class="bt">Tosco</span><span class="ls">{S["n"]} pieces</span>{note("start-here", up, "Start here", "sh")}</div></div>'
      f'<div class="cols">{cols}</div><svg class="wires" aria-hidden="true"></svg></section>'
      f'<h2 class="sec reveal">Why a piece shows up twice</h2><p class="lede small reveal">Most pieces fit more than one job, so they live on every page they fit. These three travel the most.</p>'
      f'<section class="ovs">{overlap}</section>{cta(up)}</main>{foot(up)}<script>{JS}</script></body></html>')
open('index.html', 'w').write(h)

# ---------- og image sources ----------
os.makedirs('og', exist_ok=True)
for cid, c in list(ALL.items()) + [('index', ('Work by Tosco: the map', '', '', ''))]:
    ws = in_cat(cid) if cid != 'index' else WORKS
    vids = [w for w in ws if w['kind'] != 'p']
    vert = sum(w['vertical'] for w in vids) > len(vids) / 2
    pool = [w for w in vids if w['vertical'] == vert] if vids else []
    if cid in FEAT and not vert: pool = sorted(pool, key=lambda w: w['src'] != FEAT[cid])
    land, links = [], set()
    for w in pool + [w for w in ws if w not in pool and not w['vertical']]:
        if w['link'] and w['link'] in links: continue
        links.add(w['link']); land.append(w)
    land = land[:4]
    gridcols = '1fr 1fr 1fr 1fr' if vert else '1fr 1fr'
    imgs = ''.join(f'<img src="../thumbs/{w["id"]}.jpg">' for w in land)
    n = len(ws)
    open(f'og/{cid}.html', 'w').write(f'''<html><head>{FONT}<style>body{{margin:0;width:1200px;height:630px;background:#0d0e10;color:#f3efe6;font-family:"Inter Tight";display:grid;grid-template-columns:520px 1fr;overflow:hidden}}
.t{{padding:56px 40px 48px 56px;display:flex;flex-direction:column;justify-content:space-between}}.k{{color:#ffb84a;letter-spacing:.16em;text-transform:uppercase;font-size:18px}}
h1{{font-family:"Instrument Serif";font-weight:400;font-size:70px;line-height:1.02;margin:18px 0 0}}.n{{font-size:24px;color:#cfd3da}}
.m{{display:grid;grid-template-columns:{gridcols};gap:4px}}.m img{{width:100%;height:100%;object-fit:cover;min-height:0}}</style></head>
<body><div class="t"><div><div class="k">Work by Tosco</div><h1>{e(c[0])}</h1></div><div class="n">{n} pieces · self-made and spec work</div></div><div class="m">{imgs}</div></body></html>''')
print('built', len(WORKS), 'works;', {c: len(in_cat(c)) for c in CATS})
