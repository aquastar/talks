# Draft 1 of the BIBM 2026 keynote "The Music That Plays the Brain".
# Starts from the RIT CS colloquium deck (graph-inside/2026-11-19-cs-colloquium): its head, CSS, scripts
# and the music slides are reused as built, new slides are written here in the same markup.
# Run: python3 -I src/compose.py  (writes index.html next to src/)
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from secs import top_sections, title

COL = os.path.join(DECK, '..', '..', 'graph-inside', '2026-11-19-cs-colloquium', 'index.html')
src = open(COL).read()
i0 = src.find('<div class="slides">') + len('<div class="slides">')
i1 = src.find('<div id="rail">')
head, tail = src[:i0], src[i1:]

head = re.sub(r'<title>.*?</title>', '<title>The Music That Plays the Brain</title>', head, count=1, flags=re.S)
tail = tail.replace("var CH=[['0','Overview'],['1','1 Language'],['2','2 Music'],['4','Close']];",
                    "var CH=[['0','Opening'],['2','Read'],['3','Model'],['4','Write'],['5','Close']];")
tail = re.sub(r"var NAMES=\{[^}]*\}", "var NAMES={'0':'Opening','1':'Why now','2':'Read','3':'Model','4':'Write','5':'Close'}", tail, count=1)

# ---------- pick slides from the colloquium, flattening its vertical stacks ----------
flat = []
for t in top_sections(src):
    if t.count('<section') > 1:
        inner = t[t.find('>') + 1:]
        flat += top_sections('<div class="slides">' + inner)
    else:
        flat.append(t)
def pick(start, ch, notes_add=''):
    hits = [x for x in flat if title(x).startswith(start)]
    assert len(hits) >= 1, start
    x = hits[0]
    x = re.sub(r'class="backup\s*', 'class="', x, count=1)
    x = x.replace('<span class="status plan">Backup</span>', '')
    x = re.sub(r'data-ch="[^"]*"', f'data-ch="{ch}"', x, count=1) if 'data-ch=' in x[:200] else x.replace('<section', f'<section data-ch="{ch}"', 1)
    if notes_add:
        x = x.replace('</aside>', ' ' + notes_add + '</aside>', 1) if '</aside>' in x else x.replace('</section>', f'  <aside class="notes">{notes_add}</aside>\n</section>', 1)
    return x
def demo_slide():
    x = [t for t in flat if 'fulldemo' in t[:200]][0]
    return re.sub(r'data-ch="[^"]*"', 'data-ch="3"', x, count=1)

# ---------- helpers for new slides, same look as the colloquium ----------
INK, MUT, LINE, TINT, SLATE = '#1F1E1B', '#5F5D50', '#D7D2CB', '#F1EDE7', '#4C5B66'
def kw(t): return f'<b style="color:#C45200;font-weight:700">{t}</b>'
def keybox(html, idx=None, top='.5em'):
    fr = f' class="fragment" data-fragment-index="{idx}"' if idx is not None else ''
    return (f'<p{fr} style="text-align:center;margin:{top} 1.1em 0"><span style="display:inline-block;background:#FDEFE3;border-left:7px solid #F76902;border-radius:3px;'
            f'padding:.32em 1em;font-family:et-book,Georgia,serif;font-size:.84em;color:{INK};line-height:1.35">{html}</span></p>')
def status(kind):
    cls = {'In progress': 'prog', 'Vision': 'open', 'Published': 'published', 'Under review': 'review'}[kind]
    return f'<span class="status {cls}">{kind}</span>'
def ref(*items):
    return '<div class="ref">' + '<span class="rsep" aria-hidden="true"></span>'.join(items) + '</div>' if items else ''
def a(text, url): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
def btn(label, audio, clip):
    return (f'<button class="playclip" data-clip="{clip}" data-audio="figs/audio/{audio}" style="min-width:200px;height:40px;border-radius:3px;border:2px solid {MUT};'
            f'background:#fff;color:{MUT};font:600 15px et-book,sans-serif;cursor:pointer;margin:4px 6px">&#9654; {label}</button>')
def pbtn(label, audio, clip, w=420):
    return (f'<button class="playclip" data-prog="1" data-clip="{clip}" data-audio="figs/audio/{audio}" style="position:relative;overflow:hidden;width:{w}px;height:48px;border-radius:4px;border:2px solid {MUT};'
            f'background:#fff;color:{INK};font:600 18px et-book,sans-serif;cursor:pointer;margin:6px 0;text-align:left;padding:0 16px">'
            f'<span class="pfill" style="position:absolute;left:0;top:0;bottom:0;width:0;background:#FBC9A2;transition:width .12s linear"></span>'
            f'<span style="position:relative">&#9654;&nbsp; {label}</span><span class="ptime" style="position:absolute;right:14px;top:13px;font-size:15px;color:{MUT}"></span></button>')
def card(head, big, sub, frag=None, w=250, dim=False):
    fr = f' class="fragment" data-fragment-index="{frag}"' if frag is not None else ''
    col = MUT if dim else INK
    return (f'<div{fr} style="flex:1 1 {w}px;max-width:{w + 40}px;background:{TINT};border-radius:4px;padding:20px 22px;margin:8px;text-align:left">'
            f'<div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:{SLATE};text-transform:uppercase">{head}</div>'
            f'<div style="font-family:et-book,Georgia,serif;font-size:46px;line-height:1.1;color:{col};margin:10px 0 8px">{big}</div>'
            f'<div style="font-family:et-book,Georgia,serif;font-size:21px;line-height:1.3;color:{MUT}">{sub}</div></div>')
def ptile(src, alt, w=250, h=170):
    return f'<div style="flex:1 1 {w}px;max-width:{w + 40}px;margin:8px"><img src="figs/{src}" alt="{alt}" style="width:100%;height:{h}px;object-fit:cover;border-radius:4px;display:block"></div>'
def techtag(name, what, cost, w=190):
    return (f'<div style="width:{w}px;background:#FDEFE3;border-left:6px solid #F76902;border-radius:4px;padding:5px 12px;text-align:left;font-family:et-book,Georgia,serif;box-sizing:border-box">'
            f'<div style="font-size:36px;font-weight:700;color:#C45200;line-height:1">{name}</div>'
            f'<div style="font-size:16px;color:#1F1E1B;line-height:1.25;margin-top:3px">{what}</div><div style="font-size:15px;color:#5F5D50;line-height:1.25">{cost}</div></div>')
def row(*cards, top=40):
    return f'<div style="display:flex;justify-content:center;flex-wrap:wrap;margin:{top}px 30px 0">{"".join(cards)}</div>'
def two(left, right, lw=560):
    return (f'<div style="display:flex;gap:34px;align-items:center;justify-content:center;margin:14px 40px 0">'
            f'<div style="flex:0 0 {lw}px">{left}</div><div style="flex:1 1 auto;text-align:left">{right}</div></div>')
def line(t, size=22, col=INK, top=10):
    return f'<p style="font-family:et-book,Georgia,serif;font-size:{size}px;line-height:1.35;color:{col};margin:{top}px 0 0;text-align:left">{t}</p>'
def img(src, w, alt=''):
    return f'<img src="figs/{src}" alt="{alt}" style="width:{w}px;max-width:100%;max-height:340px;object-fit:cover;border-radius:3px;display:block">'
def sec(ch, h, body, refs='', notes='', st=None, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<section data-ch="{ch}"{c}>\n  <h2>{h}</h2>{status(st) if st else ""}\n  {body}\n  {refs}\n'
            f'  <aside class="notes">{notes}</aside>\n</section>')


# ---------- slides from the earlier keynote draft (2026-12-01-bibm-dallas), kept with their own look ----------
OLDHTML = open(os.path.join(DECK, '..', '2026-12-01-bibm-dallas', 'index.html')).read()
OLDS = top_sections(OLDHTML)
_css = open(os.path.join(DECK, '..', 'shared', 'style.css')).read()
_keep = ('.mark', '.ink2', '.cols', '.big', '.thesis', '.fp', '.key', '.tldr', '.p ', '.cap', '.photos', '.audio-row', '.people', '.illus', 'svg.fig', 'button.play', 'p,.reveal li', 'b{')
KSCSS = ['.reveal section.ks{--bg:#FBFAF7;--ink:#1F1E1B;--ink2:#5F5D50;--line:#7C878E;--axis:#ACA39A;--rule:#D7D2CB;--group:#EFEBE5;--accent:#F76902;--accent-tint:#FAD6BA;--accent-text:#C45200;--lang:#4C5B66;--music:#4C5B66;--music-tint:#E4E7E9;--fail:#DA291C;--refc:#A39E93}',
         '.reveal section.ks .ksw{zoom:.84;text-align:left}', '.reveal section.ks .mark{display:none}']
for rule in re.findall(r'\.reveal [^{]+\{[^}]*\}', _css):
    sel = rule[:rule.index('{')]
    if any(k in sel for k in _keep) and 'section.cover' not in sel and '.forecast' not in sel:
        KSCSS.append(re.sub(r'\.reveal ', '.reveal section.ks ', rule))
def padvb(t, d=22):
    def f(m):
        a, b, w, h = [float(v) for v in m.group(1).split()]
        return f'<svg class="fig" viewBox="{a - d:g} {b - d:g} {w + 2 * d:g} {h + 2 * d:g}"'
    return re.sub(r'<svg class="fig[^"]*" viewBox="([^"]+)"', f, t)
_n = [0]
def oldk(start, ch):
    t = [x for x in OLDS if title(x).startswith(start)][0]
    t = re.sub(r'<section[^>]*>', f'<section data-ch="{ch}" class="ks">', t, count=1)
    t = re.sub(r'\s*<span class="mark">.*?</span>', '', t, count=1, flags=re.S)
    t = t.replace('class="status prog"', 'class="status prog"').replace('class="status rev"', 'class="status review"')
    def _btn(m):
        _n[0] += 1
        return f'<button class="playclip" data-clip="ok{_n[0]}" data-audio="{m.group(1)}" style="min-width:90px;height:36px;border-radius:3px;border:2px solid {MUT};background:#fff;color:{MUT};font:600 15px et-book,sans-serif;cursor:pointer;margin-right:8px">&#9654; play</button>'
    t = re.sub(r'<button class="play" data-audio="([^"]+)">play</button>', _btn, t)
    t = t.replace('class="embed" data-src=', 'class="fe-frame" data-src=')
    for c0, c1 in (('#7D55C7', SLATE), ('#7d55c7', SLATE), ('#DCD1EB', '#E4E7E9'), ('#dcd1eb', '#E4E7E9'), ('#009CBD', SLATE)):
        t = t.replace(c0, c1)
    # move a status label out of the h2, wrap the body so it fits the 660 px slide
    st = re.search(r'\s*(<span class="status[^"]*">[^<]*</span>)', t[:t.find('</h2>') + 5])
    if st:
        t = t.replace(st.group(0), '', 1)
        t = t.replace('</h2>', '</h2>' + st.group(1), 1)
    h_end = t.find('</h2>') + 5
    if st: h_end = t.find(st.group(1)) + len(st.group(1))
    r_at = t.find('<div class="ref">'); a_at = t.find('<aside')
    cut = min(x for x in (r_at, a_at, t.rfind('</section>')) if x > 0)
    t = padvb(t)
    return t[:h_end] + '\n  <div class="ksw">' + t[h_end:cut] + '</div>\n  ' + t[cut:]
def colk(start, ch, add=''):
    x = pick(start, ch, add)
    return re.sub(r'(<span class="status [^"]*">)Backup, ', r'\1', x)

# ---------- figures drawn for this deck ----------
BRAIN = open(os.path.join(DECK, 'figs', 'brain-lateral-inner.svgfrag')).read()
def T(x, y, s, size=18, col=INK, anchor='start', weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{weight}" font-family="et-book,Georgia,serif">{s}</text>'
def svgfig(w, h, inner, width=None):
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" style="width:{width or w}px;max-width:100%;height:auto;display:block;margin:4px auto 0">'
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4C5B66"/></marker>'
            '<marker id="aho" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#F76902"/></marker></defs>'
            + inner + '</svg>')
ACC = '#F76902'
def mapfig(active=None, notes3=False):
    """Music on the left, the brain on the right. Model goes over the top, Read under the bottom, Write is the dial on the music."""
    c = lambda k: ACC if active == k else SLATE
    m = lambda k: 'aho' if active == k else 'ah'
    g = ''
    g += f'<rect x="90" y="110" width="250" height="150" rx="6" fill="#fff" stroke="{TINT}" stroke-width="3"/><image href="figs/fur_elise_opening.png" x="98" y="128" width="234" height="80" preserveAspectRatio="xMidYMid meet"/>' + T(215, 236, 'Music: a score, a sound, a song', 17, MUT, 'middle')
    g += f'<g transform="translate(640,92) scale(.29)">{BRAIN}</g>' + T(770, 300, 'Brain', 26, INK, 'middle') + T(770, 326, 'EEG, MEG, fMRI, ECoG', 18, MUT, 'middle')
    g += f'<path d="M340,165 C470,105 560,105 650,145" fill="none" stroke="{c("model")}" stroke-width="3" marker-end="url(#{m("model")})"/>' + T(495, 72, 'Model', 22, c('model'), 'middle', 600) + T(495, 96, 'predict the brain from the music', 17, MUT, 'middle')
    g += f'<path d="M660,270 C560,340 450,340 340,240" fill="none" stroke="{c("read")}" stroke-width="3" marker-end="url(#{m("read")})"/>' + T(500, 352, 'Read', 22, c('read'), 'middle', 600) + T(500, 376, 'decode the music from the brain', 17, MUT, 'middle')
    wc = c('write'); dash = '' if active == 'write' else ' stroke-dasharray="7 6"'
    g += f'<circle cx="215" cy="62" r="26" fill="#fff" stroke="{wc}" stroke-width="3"{dash}/><line x1="215" y1="62" x2="232" y2="44" stroke="{wc}" stroke-width="3"/>'
    g += f'<path d="M246,56 C320,20 600,10 690,95" fill="none" stroke="{wc}" stroke-width="2.5"{dash} marker-start="url(#{m("write")})"/>'
    g += T(60, 40, 'Write', 22, wc, 'start', 600) + T(60, 64, 'set the dial for a', 17, MUT) + T(60, 86, 'brain response', 17, MUT)
    if notes3:
        g += f'<g class="fragment" data-fragment-index="1">{T(965, 150, "1. Sound moves the brain,", 19, INK)}{T(965, 174, "but the music was never set", 19, MUT)}</g>'
        g += f'<g class="fragment" data-fragment-index="2">{T(965, 220, "2. A small graph of notes", 19, INK)}{T(965, 244, "tracks the listening brain", 19, MUT)}</g>'
        g += f'<g class="fragment" data-fragment-index="3">{T(965, 290, "3. A dial, and the brain", 19, INK)}{T(965, 314, "as the judge", 19, MUT)}</g>'
    return svgfig(1240 if notes3 else 1000, 400, g, 1120 if notes3 else 900)
def hbars(rows, maxv, w=620, lab_w=330, bh=34, gap=16, unit='', top=10, chance=None, size=19):
    """rows: (label, value, highlight, value text)"""
    g = ''; y = top
    for lab, v, hi, vt in rows:
        L = max(3, v / maxv * w)
        g += T(lab_w - 12, y + bh * .68, lab, size, INK if hi else MUT, 'end')
        g += f'<rect x="{lab_w}" y="{y}" width="{L:.1f}" height="{bh}" rx="2" fill="{ACC if hi else "#ACA39A"}"/>'
        g += T(lab_w + L + 10, y + bh * .68, vt, size, INK if hi else MUT, 'start', 600 if hi else 400)
        y += bh + gap
    if chance is not None:
        x = lab_w + chance / maxv * w
        g += f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{y - gap + 6}" stroke="#1F1E1B" stroke-width="1.5" stroke-dasharray="5 5"/>' + T(x, y + 14, 'chance', 16, MUT, 'middle')
    return g, y + 24
def dots(n, k, x0, y0, cols=10, r=11, gap=27, col=None):
    g = ''
    for i in range(n):
        x = x0 + (i % cols) * gap; y = y0 + (i // cols) * gap
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{(col or SLATE) if i < k else "#fff"}" stroke="{col or SLATE}" stroke-width="2"/>'
    return g

def stack(main, *backs):
    ch = re.search(r'data-ch="([^"]*)"', main).group(1)
    bk = [re.sub(r'<section([^>]*)>', lambda m: '<section' + (m.group(1).replace('class="', 'class="backup ') if 'class="' in m.group(1) else m.group(1) + ' class="backup"') + '>', b, count=1) for b in backs]
    return f'<section data-ch="{ch}">\n' + main + '\n' + '\n'.join(bk) + '\n</section>'
def table(cols, rows, widths, top=36, rh=62, size=17):
    g = ''; x = 10; xs = []
    for w_ in widths: xs.append(x); x += w_
    for c, h in enumerate(cols): g += T(xs[c], top - 10, h, 16, MUT, 'start', 600)
    g += f'<line x1="10" y1="{top}" x2="{x}" y2="{top}" stroke="#ACA39A" stroke-width="1.2"/>'
    for r, row in enumerate(rows):
        y = top + 26 + r * rh
        for c, cell in enumerate(row):
            for k, ln in enumerate(cell if isinstance(cell, list) else [cell]):
                g += T(xs[c], y + k * 22, ln, size, INK if (c == 0 or k == 0) else MUT, 'start', 600 if c == 0 else 400)
        g += f'<line x1="10" y1="{y + rh - 26}" x2="{x}" y2="{y + rh - 26}" stroke="#E4E0D9" stroke-width="1"/>'
    return g, top + 26 + len(rows) * rh - 10, x + 10
def landmark(ch, step, h, question, notes):
    return sec(ch, h, mapfig(step) + keybox(question, None, '.2em'), '', notes)

# ---------- the slides ----------
S = []
def cover_art():
    import math, random
    random.seed(11)
    BL = '#2F5F8A'
    W, H = 760, 470
    g = '<defs>'
    g += '<linearGradient id="cvfade" x1="0" x2="1"><stop offset="0" stop-color="#FBFAF7" stop-opacity="1"/><stop offset=".18" stop-color="#FBFAF7" stop-opacity="0"/></linearGradient>'
    g += '<clipPath id="cveeg"><rect x="608" y="70" width="137" height="250"/></clipPath>'
    # the staff curves from the lower left into the auditory cortex
    P = 'M -10,420 C 120,430 220,360 330,318'
    for k in range(5):
        dy = (k - 2) * 9
        g += f'<path id="cvst{k}" d="M -10,{420 + dy} C 110,{430 + dy} 200,{350 + dy} 292,{300 + dy}" fill="none" stroke="#B9B4AA" stroke-width="1.3"/>'
    g += '</defs>'
    for k in range(5):
        g += f'<use href="#cvst{k}"/>'
    g += '<text x="2" y="440" font-size="58" fill="#5F5D50" font-family="FreeSerif,Apple Symbols,serif">\U0001D11E</text>'
    # brain
    g += f'<g transform="translate(150,52) scale(.42)">{BRAIN}</g>'
    # notes travelling along the staff into the brain, one every 0.5 s
    lines = [0, 1, 2, 3, 4, 2, 1, 3]
    for i, ln in enumerate(lines):
        col = '#F76902' if i in (3, 7) else '#1F1E1B'
        g += (f'<g opacity="0"><ellipse cx="0" cy="0" rx="7.5" ry="5.5" transform="rotate(-22)" fill="{col}"/>'
              f'<line x1="6.5" y1="-1" x2="6.5" y2="-30" stroke="{col}" stroke-width="1.8"/>'
              f'<animateMotion dur="4s" begin="{i * 0.5}s" repeatCount="indefinite" rotate="0"><mpath href="#cvst{ln}"/></animateMotion>'
              f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.85;1" dur="4s" begin="{i * 0.5}s" repeatCount="indefinite"/></g>')
    # arrival: ripples in the auditory cortex
    for k in range(2):
        g += (f'<circle cx="300" cy="292" r="6" fill="none" stroke="#F76902" stroke-width="2.5" opacity="0">'
              f'<animate attributeName="r" values="6;46" dur="1s" begin="{k * 0.5}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values=".9;0" dur="1s" begin="{k * 0.5}s" repeatCount="indefinite"/></circle>')
    g += '<circle cx="300" cy="292" r="7" fill="#F76902"><animate attributeName="r" values="6;10;6" dur="0.5s" repeatCount="indefinite"/></circle>'
    # signal leaves the brain to an EEG panel
    g += f'<path d="M 330,110 C 420,60 520,70 576,92" fill="none" stroke="{BL}" stroke-width="1.6" stroke-dasharray="4 5"><animate attributeName="stroke-dashoffset" values="18;0" dur="0.6s" repeatCount="indefinite"/></path>'
    g += f'<rect x="580" y="70" width="165" height="250" rx="10" fill="#fff" stroke="#E4E0D9"/>'
    per = 38
    chans = [('Fz', 1.0, 0.0), ('FCz', 1.25, 0.06), ('Cz', 0.9, 0.12), ('Pz', 0.55, 0.2), ('Oz', 0.3, 0.3)]
    g += '<g clip-path="url(#cveeg)">'
    for c, (name, amp, lag) in enumerate(chans):
        y0 = 105 + c * 46
        noise = [random.uniform(-2.5, 2.5) for _ in range(per // 2)]
        pts = []
        for i in range(0, 190 + 2 * per, 2):
            ph = ((i % per) / per - lag) % 1
            v = amp * (13 * math.exp(-((ph - 0.35) / 0.08) ** 2) - 6 * math.exp(-((ph - 0.2) / 0.06) ** 2)) + noise[(i % per) // 2]
            pts.append(f'{612 + i},{y0 - v:.1f}')
        col = '#F76902' if name == 'FCz' else BL
        g += (f'<g><polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{2 if name == "FCz" else 1.5}"/>'
              f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{per} 0" dur="0.5s" repeatCount="indefinite"/></g>')
    g += '</g>'
    for c, (name, amp, lag) in enumerate(chans):
        g += f'<text x="586" y="{109 + c * 46}" font-size="12" fill="{"#C45200" if name == "FCz" else "#8A8577"}" text-anchor="start" font-family="Fira Sans,sans-serif" font-weight="600">{name}</text>'
    g += '<text x="662" y="342" font-size="14" fill="#5F5D50" text-anchor="middle" font-family="et-book,Georgia,serif">EEG, one response per note</text>'
    g += f'<rect x="-10" y="0" width="{W}" height="{H}" fill="url(#cvfade)" pointer-events="none"/>'
    return f'<svg viewBox="-10 0 {W} {H}" style="width:100%;height:auto;display:block" aria-label="Notes flow along a staff into the brain, and EEG responds to each note">{g}</svg>'

import base64 as _b64
_brain_uri = 'data:image/svg+xml;base64,' + _b64.b64encode(open(os.path.join(DECK, 'figs', 'brain-lateral.svg'), 'rb').read()).decode()
S.append(f'''<section class="title full" data-ch="0" data-background-color="#FBFAF7">
  <div style="position:relative;height:660px">
  <div style="position:absolute;left:24px;top:84px;width:560px;text-align:left">
    <p style="font:400 14px/1 et-book,Georgia,serif;letter-spacing:.16em;color:{MUT};text-transform:uppercase;margin:0 0 26px">Keynote · AI4BioSig Workshop · IEEE BIBM 2026 · Dallas</p>
    <h1 style="font-family:et-book,Georgia,serif;font-weight:400;margin:0;text-transform:none;letter-spacing:0;color:{INK};text-align:left;line-height:1;white-space:nowrap">
      <span style="display:block;line-height:1.02"><span style="font-size:40px">The </span><span style="font-size:118px;color:#F76902">Music</span></span>
      <span style="display:block;line-height:1.02;margin-top:4px"><span style="font-size:40px">That Plays the </span><span style="font-size:118px;color:#2F5F8A">Brain</span></span></h1>
    <div style="width:120px;height:3px;background:#F76902;margin:24px 0 18px"></div>
    <p style="font-family:et-book,Georgia,serif;font-size:24px;color:{INK};margin:0;font-weight:600">Zhiqian Chen</p>
    <p style="font-family:et-book,Georgia,serif;font-size:19px;color:{MUT};margin:4px 0 0;line-height:1.4">Department of Computer Science<br>Golisano College of Computing and Information Sciences</p>
    <img src="figs/rit_logo_full.svg" alt="Rochester Institute of Technology" style="height:36px;display:block;margin:22px 0 0">
  </div>
  <div id="covereeg" style="position:absolute;left:570px;top:30px;width:640px;aspect-ratio:620/600"><canvas style="width:100%;height:100%;display:block"></canvas></div>
  <p style="position:absolute;left:606px;top:640px;width:600px;margin:0;font:400 12px/1.4 et-book,Georgia,serif;color:#B9B4AA;text-align:left">Real EEG of 19 listeners hearing Home on the Range, averaged.<br>Scalp map at each moment: orange more positive, blue more negative.</p>
  </div>
  <script type="application/json" id="covereegdata">''' + open(os.path.join(DECK, 'figs', 'cover-eeg.json')).read() + f'''</script>
  <aside class="notes">Open with sound, not with me. The picture on the right is real: the EEG of 19 listeners hearing Home on the Range, averaged, from the OpenNeuro song familiarity data. The scalp map follows the song, the playhead runs along the melody, orange notes are the ones MusicGen found surprising, and the trace at the bottom is FCz, the spot that comes back later in the talk. Go straight to the next slide.</aside>
</section>''')


def _hbstaff():
    mel=[(67,.75),(67,.25),(69,1),(67,1),(72,1),(71,2),(67,.75),(67,.25),(69,1),(67,1),(74,1),(72,2)]
    LET=[0,0,1,1,2,3,3,4,4,5,5,6]
    LB, SP, x0 = 230, 18, 150
    g = ''.join(f'<line x1="40" y1="{LB - k * SP}" x2="1120" y2="{LB - k * SP}" stroke="#8A8577" stroke-width="1.4"/>' for k in range(5))
    g += f'<text x="44" y="{LB + 22}" font-size="118" fill="#1F1E1B" font-family="FreeSerif,Apple Symbols,serif">\U0001D11E</text>'
    x = x0
    for i, (m, d) in enumerate(mel):
        st = (m // 12 - 1) * 7 + LET[m % 12] - 30; y = LB - st * SP / 2
        first = i < 4
        grp = '' if first else ' class="fragment" data-fragment-index="1"'
        col = '#F76902' if first else '#1F1E1B'
        hollow = d >= 2
        head = (f'<ellipse cx="{x}" cy="{y}" rx="12" ry="8.5" transform="rotate(-20 {x} {y})" fill="{"#FBFAF7" if hollow else col}" stroke="{col}" stroke-width="{3 if hollow else 0}"/>')
        stem = f'<line x1="{x + 11}" y1="{y - 2}" x2="{x + 11}" y2="{y - 62}" stroke="{col}" stroke-width="2.4"/>'
        flag = (f'<path d="M{x + 11},{y - 62} q 14,10 10,28" fill="none" stroke="{col}" stroke-width="2.4"/>' if d == .25 else '')
        dot = (f'<circle cx="{x + 22}" cy="{y - 4}" r="3" fill="{col}"/>' if d == .75 else '')
        g += f'<g{grp}>{head}{stem}{flag}{dot}</g>'
        x += 34 + d * 44
        if i in (5,): g += f'<line x1="{x - 18}" y1="{LB - 4 * SP}" x2="{x - 18}" y2="{LB}" stroke="#8A8577" stroke-width="1.4" class="fragment" data-fragment-index="1"/>'
    g += f'<text x="{x0 + 40}" y="{LB + 70}" font-size="20" fill="#C45200" font-family="et-book,Georgia,serif">four notes</text>'
    return f'<svg viewBox="30 100 1110 210" style="width:1040px;height:auto;display:block;margin:10px auto 0">{g}</svg>'
S.append(sec(0, 'Name this song from its first four notes',
    _hbstaff()
    + '<div style="display:flex;gap:14px;justify-content:center;margin-top:12px">' + btn('the first four notes', 'hb_four.mp3', 'hb3')
    + '<span class="fragment" data-fragment-index="1">' + btn('the whole line', 'hb_phrase.mp3', 'hbp') + '</span></div>'
    + keybox('Four notes were enough. Your brain was already playing the rest before it arrived.', 2, '.8em'),
    '',
    'Open with the room, not with me. Play the first four notes, only once. Ask: who knows this song? Let the room shout the name, the slide never prints it. Click: the rest of the line appears, play it. Click: four notes were enough, your brain was already playing the rest before it arrived. The point of the slide: hearing is not passive, the brain predicts the next note. That readiness is the thread of the talk: the brain predicts music. Synthesized for the talk, the melody is in the public domain. Next slide: who keeps this when almost everything else is gone.'))
_dem = ('<div id="dembrain" data-brain="' + _brain_uri + '" style="position:relative;width:640px;margin:0 auto;aspect-ratio:760/520"><canvas style="width:100%;height:100%;display:block"></canvas></div>'
        '<span class="fragment demstep" data-fragment-index="1"></span><span class="fragment demstep" data-fragment-index="2"></span>')
S.append(sec(0, 'Long known music is among the last things Alzheimer&#39;s takes',
    '<div style="display:flex;gap:20px;align-items:center;margin-top:-6px">'
    + '<div style="flex:0 0 660px">' + _dem + '</div>'
    + '<div style="flex:1;text-align:left;font-family:et-book,Georgia,serif">'
      '<div class="fragment" data-fragment-index="1" style="font-size:20px;color:#5F5D50;line-height:1.35">Damage spreads out from the temporal lobe.</div>'
      '<div class="fragment" data-fragment-index="2"><img src="figs/elderly_choir.jpg" alt="A choir singing at an elderly care center, residents listening" style="width:100%;max-width:430px;height:190px;object-fit:cover;border-radius:4px;margin:14px 0 0;display:block"><div style="font-size:12px;color:#8A8577;margin-top:3px">Choir at an elderly care center, Spijkenisse. Peter van der Sluijs, CC BY-SA 4.0</div>'
      '<div style="font-size:22px;color:#1F1E1B;line-height:1.35;margin-top:10px">The regions holding long known music shrink less. Many people still sing the songs of their youth.</div></div>'
      '<div class="fragment" data-fragment-index="3" style="font-size:22px;color:#C45200;line-height:1.35;margin-top:16px;font-weight:600">What if we could choose the song for one of them, and watch her brain answer?</div></div></div>',
    ref(a('Jacobsen et al., Brain 2015', 'https://doi.org/10.1093/brain/awv135') + ': regions encoding long known music show relatively little atrophy and lost metabolism in Alzheimer&#39;s'),
    'The dotted brain is healthy. Click: Alzheimer damage spreads, roughly from the medial temporal lobe outward, the dots fade. Click: one patch stays lit. Jacobsen and colleagues, Brain 2015, located where long known music is stored, the caudal anterior cingulate and the ventral pre supplementary motor area, on the inner surface of the brain, so its place on this outside view is only rough. In Alzheimer patients these regions showed relatively little atrophy and loss of glucose metabolism, compared with the rest of the cortex. That fits what families see: people who have lost much of their memory still sing the songs of their youth. Say it as relatively spared, not untouched. The spread animation is a schematic. Click: the question of the talk. What if we could choose the song for one of them, and watch her brain answer?'))
S.append(sec(0, 'People with advanced dementia still sing the hymns of their youth',
    two(img('older_adults_choir.jpg', 520, 'Older adults singing together'),
        line('Music still reaches a brain that has lost so much else.', 26, INK, 0)
        + line('What if we could choose the song for one of them, and watch her brain answer?', 26, MUT, 26)),
    ref(a('Jacobsen et al., Brain 2015', 'https://doi.org/10.1093/brain/awv135') + ': the brain regions that hold long known music show relatively little Alzheimer\'s damage'),
    'Musical memory is among the last to go in Alzheimer disease, Jacobsen 2015 shows the regions that hold it are among the least affected. Pose the question and leave it open: what if we could choose the song, and watch her brain answer? We come back to her at the end. Photo: Peter van der Sluijs, Wikimedia Commons, CC BY-SA 4.0.'))

S.append(oldk('Same notes, same sound', 0))

S.append(sec(0, 'From here to music as medicine takes three steps: read, model, write',
    '@@LOOPMAP@@' + keybox('Each part answers one question. First: can we ' + kw('see') + ' music in the brain?', None, '.1em'),
    '', 'The map of the talk, it comes back at each part. Music on the left, here the opening of Fur Elise, the brain on the right. Read comes back underneath: decode the music from the brain. Model goes over the top: predict the brain from the music. Write is the dial on the music, dashed because it is the open step: set the music for a brain response and check it. We start with Read.'))

# Part 1. Why now
S.append(pick('Part 2. Hearing loss: a quiet epidemic', 1).replace('Part 2. Hearing loss', 'Part 1. Hearing loss', 1))
S.append(stack(pick('Sound acts on the brain', 1), oldk('Music releases dopamine twice', 1), oldk("A steady beat can make a person with Parkinson", 1)))
S.append(stack(pick('Music already acts on the brain, as medicine', 1), oldk('In dementia, music lifts mood slightly', 1)))

_tg, _th, _tw = table(['Trial', 'People', 'Music or sound given', 'Compared with', 'Primary outcome', 'Result'],
    [[['HOPE'], '673', ['40 Hz light and sound,', '1 hour a day, 12 months'], ['sham device'], ['cognition plus', 'daily living'], ['missed', 'CTAD 2026, verify']],
     [['MIDDEL'], '1,021', ['group music therapy or', 'choir, 6 countries'], ['usual care'], ['depression', 'at 6 months'], ['no change', 'β 0.8 [−1.0 to 2.6]']],
     [['ICU trial'], '158', ['slow music, 60 to 80 bpm,', 'twice a day'], ['silent track,', 'same headphones'], ['days without', 'delirium or coma'], ['2.5 vs 3 days', 'p = 0.66']],
     [['LongSTEP'], '206', ['parent singing,', 'preterm infants'], ['standard care'], ['language', 'at 24 months'], ['no effect']]],
    [130, 90, 250, 190, 190, 200], top=34, rh=72, size=18)
S.append(sec(1, 'The biggest, best controlled trials of music and sound came back null',
    line('Expected: music helps. Measured, in the four largest recent trials:', 21, MUT, 0).replace('text-align:left', 'text-align:center')
    + f'<div class="fragment" data-fragment-index="1">{svgfig(_tw, _th, _tg, 1120)}</div>'
    + keybox('The larger the trial and the better the control, the closer the effect to ' + kw('zero') + '.', 2, '.4em'),
    ref(a('Cognito HOPE, NCT05637801', 'https://clinicaltrials.gov/study/NCT05637801'), a('MIDDEL, Lancet Healthy Longevity 2025', 'https://doi.org/10.1016/j.lanhl.2025.100783'),
        a('JAMA Intern Med 2025', 'https://doi.org/10.1001/jamainternmed.2025.5263'), a('LongSTEP, JAMA Netw Open 2024', 'https://doi.org/10.1001/jamanetworkopen.2024.10721')),
    'Ask the room first: hands up if you expect music to help in these trials. Click: the four largest recent trials. HOPE, 40 Hz light and sound for Alzheimer disease, 673 enrolled, one hour a day for a year against a sham device, missed its primary endpoint at CTAD in November 2026 (VERIFY against the CTAD slides, numbers so far from news reports, a mild subgroup looked better but is unadjusted). MIDDEL, 1,021 care home residents in six countries, music therapy 0.8 and choir 0.4 on the depression scale, both intervals include zero, the country predicted more than the intervention. ICU, 158 ventilated older adults, slow music against a silent track through the same headphones, 2.5 against 3 days without delirium or coma. LongSTEP, 206 preterm infants, parent singing, no language effect at 24 months. Click: not that music does nothing, but that music given as a fixed playlist is not a controlled dose.'))

_loop = (f'<rect x="10" y="40" width="170" height="70" rx="6" fill="{TINT}"/>' + T(95, 72, 'a body signal', 20, INK, 'middle') + T(95, 96, 'steps, sensors', 16, MUT, 'middle')
    + f'<path d="M180,75 L270,75" stroke="{SLATE}" stroke-width="3" marker-end="url(#ah)"/>'
    + f'<circle cx="320" cy="75" r="40" fill="#fff" stroke="{ACC}" stroke-width="3"/><line x1="320" y1="75" x2="343" y2="51" stroke="{ACC}" stroke-width="3"/>' + T(320, 140, 'one dial', 18, INK, 'middle')
    + f'<path d="M362,75 L452,75" stroke="{SLATE}" stroke-width="3" marker-end="url(#ah)"/>'
    + f'<rect x="456" y="40" width="170" height="70" rx="6" fill="{TINT}"/>' + T(541, 72, 'the music', 20, INK, 'middle') + T(541, 96, 'or the sound', 16, MUT, 'middle')
    + f'<path d="M541,110 C541,170 95,170 95,115" fill="none" stroke="{SLATE}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah)"/>' + T(318, 178, 'the body answers, the dial moves again', 16, MUT, 'middle'))
_wg, _wh, _ww = table(['Condition, device', 'People', 'The dial', 'Result', 'Status'],
    [[['Stroke walking'], '87', ['music tempo follows', 'the steps, 5 weeks'], ['walking speed', '+0.14 vs +0.06 m/s'], ['FDA cleared,', 'Medicare code 2024']],
     [["Parkinson's"], '41', ['tempo from', 'shoe sensors'], ['more daily steps', 'than brisk walking'], ['RCT, 2025']],
     [['Tinnitus'], '112', ['sound paired with', 'tongue stimulation'], ['58.6% respond', 'single arm'], ['FDA De Novo 2023']]],
    [170, 90, 220, 220, 200], top=30, rh=66, size=18)
S.append(sec(1, 'What works sets the music from a body signal, in a closed loop',
    svgfig(640, 190, _loop, 520) + svgfig(_ww, _wh, _wg, 1060)
    + keybox('The devices that work control ' + kw('one parameter') + ' and read the body back.', 1, '.6em'),
    ref(a('Hutchinson et al., Nat Commun 2024', 'https://www.nature.com/articles/s41467-024-44791-5'), a('CMS HCPCS E3200', 'https://www.cms.gov/files/document/2024-hcpcs-application-summary-biannual-2-2024-non-drug-and-non-biological-items-and-services-pdf.pdf'),
        a('Porciuncula et al., npj Parkinson\'s Dis 2025', 'https://www.nature.com/articles/s41531-025-00952-x'), a('Conlon et al., Nat Commun 2024', 'https://www.nature.com/articles/s41467-024-50473-z')),
    'The contrast. What makes it through trials, FDA and payment is a loop with one dial. InTandem for chronic stroke walking: sensors on the shoes, the music tempo follows the steps, a randomized trial of 87 against an active control, walking speed up 0.14 against 0.06 meters per second (that pair is from the company release, VERIFY against the paper), FDA cleared, Medicare code E3200 in 2024. Parkinson disease: tempo from shoe sensors, 41 patients, more daily steps than brisk walking. Lenire for tinnitus, 112 patients, single arm, 58.6 percent responders among moderate or worse cases, De Novo 2023. Click: one parameter, set from a body signal. That is a biosignal problem, this room\'s problem.'))

# Part 2. Read
S.append(landmark(2, 'read', 'Part 2. Read: can we hear the music in the brain?',
    'Few trials treat the music itself as a variable. Before we set it, can we even ' + kw('see') + ' it in the brain?',
    'Landmark. We are at Read, the bottom arrow: from brain activity back to the music. Start with the most famous example, then the state of the art and the one control everyone should show.'))
_steps = row('<div style="display:flex;flex-direction:column;gap:6px;margin:8px">' + techtag('ECoG', 'on the brain itself', 'needs surgery', 180) + '<img src="figs/ecog_grid_illustration.png" alt="An electrode grid on the brain surface" style="width:180px;height:62px;object-fit:cover;border-radius:4px;display:block"></div>', card('1 · Who', '29 patients', 'with epilepsy, electrodes on the brain surface for surgery planning', w=170),
              card('2 · Listen', 'one song', 'Another Brick in the Wall, Part 1, about 3 minutes', w=170),
              card('3 · Learn', 'brain to sound', 'a model maps electrode activity to the song\'s spectrogram', w=170),
              card('4 · Play back', 'audio', 'the spectrogram is turned back into sound', w=170), top=6).replace('font-size:46px','font-size:30px').replace('font-size:21px','font-size:18px')
S.append(sec(2, 'Pink Floyd, played back from electrodes on the brains of 29 patients',
    _steps + two(img('bellier_spec_orig.png', 420, 'Spectrogram of the song as heard').replace('max-height:340px;object-fit:cover', 'height:auto') + '<div style="height:6px"></div>' + img('bellier_spec_recon.png', 420, 'Spectrogram decoded from the brain').replace('max-height:340px;object-fit:cover', 'height:auto'),
        pbtn('heard', 'bellier_original.mp3', 'pf_heard') + '<br>' + pbtn('decoded from the brain', 'bellier_nonlinear.mp3', 'pf_dec')
        + line('Rhythm and melody survive. The decoder learned only this one song.', 20, MUT, 14), lw=420),
    ref(a('Bellier et al., PLoS Biology 2023', 'https://doi.org/10.1371/journal.pbio.3002176') + ': a song reconstructed from intracranial recordings with nonlinear decoding'),
    'How it was done, left to right. Twenty nine epilepsy patients had electrode grids on the brain surface to plan surgery. They listened to Another Brick in the Wall, Part 1. A model learned to predict the song spectrogram from the electrode activity, and the predicted spectrogram was turned back into audio. Play the heard clip, then the decoded one. Honest line: it was trained and tested on this one song. Spectrograms from Bellier et al. 2023, CC BY.'))
S.append(colk('The brain keeps enough of the music to rebuild it', 2))
S.append(sec(2, 'From fMRI, an AI composer makes music that matches what people heard',
    img('denk2023_fig1.png', 1060, 'Brain2Music pipeline: music, fMRI, linear regression, music embedding, MusicLM, reconstruction').replace('max-height:340px;object-fit:cover', 'max-height:200px;object-fit:contain;margin:0 auto')
    + two('<div style="display:flex;gap:14px;align-items:center">' + techtag('fMRI', 'a brain scanner', 'no surgery, but slow', 160)
          + '<div>' + pbtn('what they heard', 'b2m_heard1.mp3', 'b2a', 290) + '<br>' + pbtn('made from their brain scan', 'b2m_recon1.mp3', 'b2b', 290) + '</div></div>'
          + line('5 people in a scanner, 540 clips across 10 genres.', 19, MUT, 8),
          line('<b>85%</b> of generated clips sit closer to the clip that was heard than to another clip (chance 50%), measured in the music embedding.', 21, INK, 0)
          + line('Genre, instruments and mood carry over. Timing and tempo often do not.', 20, MUT, 10), lw=490)
    + '<div class="fragment" data-fragment-index="1" style="display:grid;grid-template-columns:150px 1fr 1fr;gap:6px 14px;margin:18px 60px 0;font-family:et-book,Georgia,serif;text-align:left;font-size:19px;align-items:center">'
      '<div></div><div style="font:600 14px Fira Sans,sans-serif;letter-spacing:.04em;color:#5F5D50;text-transform:uppercase">Last slide: electrodes on the brain</div><div style="font:600 14px Fira Sans,sans-serif;letter-spacing:.04em;color:#C45200;text-transform:uppercase">This slide: fMRI, no surgery</div>'
      '<div style="color:#5F5D50">What comes back</div><div>the sound itself, blurred</div><div>new music with the same gist</div>'
      '<div style="color:#5F5D50">What is lost</div><div>works only for the one song it learned</div><div>timing, since fMRI takes one image every 1 to 2 s</div></div>'
    + keybox('fMRI reads the ' + kw('gist') + '. To follow music note by note, we need a faster signal.', 2, '.5em'),
    ref(a('Denk, Takagi et al., Nat Commun 2025 (Brain2Music)', 'https://doi.org/10.1038/s41467-025-66731-7') + ': music generated from fMRI matches the heard music in genre and mood'),
    'The pipeline, left to right, is the paper figure: music, the fMRI response, a linear map to a 128 number music embedding (MuLan), and MusicLM turns the embedding into sound. Five people were scanned while listening to 540 clips. Play 5 seconds of each: the authors\' best example. The 85 percent: is the generated clip closer to the true clip than to another clip, judged in the embedding the decoder aims at, chance 50. In a low level audio space it is about 66 percent.'))
S.append(oldk('Your auditory cortex has a population', 2))
_g1, _h1 = hbars([('EEG plus generator', 0.60, True, '0.60'), ('same generator, no EEG', 0.38, False, '0.38'), ('EEG, simple regression', 0.26, False, '0.26')], 0.8, w=300, lab_w=250, bh=34, gap=14, top=50, size=18)
_g2, _h2 = hbars([('fMRI conditioned', 85.4, True, '85.4%'), ('shuffled within category', 73.6, False, '73.6%'), ('shuffled freely', 53.4, False, '53.4%')], 100, w=280, lab_w=250, bh=34, gap=14, top=50, chance=50, size=18)
S.append(sec(2, 'Decoded music sounds right partly because the generator is good',
    '<div style="display:flex;justify-content:center;gap:20px">'
    + svgfig(620, _h1, T(10, 26, 'EEG to music, CLAP similarity', 20, INK, 'start', 600) + _g1, 600)
    + f'<div class="fragment" data-fragment-index="1">{svgfig(620, _h2 + 10, T(10, 26, "7T fMRI to music, pairwise identification", 20, INK, "start", 600) + _g2, 600)}</div></div>'
    + keybox('Always show the ' + kw('shuffled control') + ': a good generator sounds right without the brain.', 2, '.6em'),
    ref(a('Postolache et al., ICASSP 2025', 'https://arxiv.org/abs/2405.09062'), a('MAAS, NeurIPS 2026', 'https://arxiv.org/abs/2611.12603')),
    'Read, state of the art in two plots. Left, EEG to music on the Stanford NMED data with a ControlNet on a music diffusion model: CLAP 0.60 with EEG, but the same generator with no EEG already gets 0.38, and it does not generalize to unseen songs. Click: right, MAAS at NeurIPS 2026 conditions Stable Audio on 7 tesla fMRI from six auditory regions: 85.4 percent pairwise identification, 73.6 when brain and sound are shuffled within category, 53.4 when shuffled freely, chance 50. Click: the lesson for anyone in this room who decodes.'))
S.append(pick('The brain is read as a graph, too', 2))

# Part 3. Model
S.append(landmark(3, 'model', 'Part 3. Model: what does the listening brain expect?',
    'Read works. To ' + kw('set') + ' music for a brain, we first need to predict the brain from the music.',
    'Landmark. We are at Model, the top arrow. The thread of this part: the brain predicts the next note, the prediction is a small graph of notes, music generators learn that graph, and we can watch it live.'))
S.append(sec(3, 'Listeners do not hear which note it is. They hear how far it is from home.',
    '<iframe class="fe-frame ffh" data-src="figs/far-from-home-en.html" width="1240" height="490" style="border:0;display:block;width:1240px !important;height:490px !important;max-width:none !important;max-height:none !important;flex:0 0 auto;position:relative;left:50%;transform:translateX(calc(-50% - 33px))" title="How far from home"></iframe>'
    + ''.join(f'<span class="fragment ffstep" data-fragment-index="{k}"></span>' for k in range(1, 3))
    ,
    ref(a('Bigand and Poulin-Charronnat, Cognition 2006', 'https://doi.org/10.1016/j.cognition.2005.11.007') + ": trained or not, listeners hear each note by its distance from the home key"),
    'Live demo in three steps. The slide opens on step 1, the two songs side by side, play each with its own button. Ask: what sounds wrong? Everyone hears it. Click: step 2, the same songs with the last note changed to do, the note a song calls home, and they sound finished. Click: step 3, Twinkle Twinkle with only the last note changed, si is one step short, sol is halfway, do is home, play each. The point: your ear measures how far each note is from home, nobody studied this, listening taught it. Two fragments drive the demo, the third click goes to the next slide. If asked, the longer version had three more scenes: players by ear hear distance from home, do mi and sol stand while other notes lean toward them, and how to find home by humming the last note. Bigand and Poulin-Charronnat 2006: this sense of finished and unfinished is learned by listening, trained or not. Next: the brain measures it within 200 ms.'))
eran = OLDS and [t for t in OLDS if title(t).startswith('Change one chord')][0]
eran_svg = padvb(re.search(r'<svg class="fig".*?</svg>', eran, re.S).group(0)).replace('>neg</text>', '></text>', 1).replace('>ms after the last chord, right frontal<', '>ms after the last chord, right front, negative is down<', 1)
S.append(sec(3, 'Change one chord, and the brain flags it within 200 ms, trained or not',
    two(eran_svg.replace('<svg class="fig"', '<svg class="fig" style="width:600px;max-width:100%"', 1),
        '<div style="display:flex;gap:16px;align-items:center">' + '<svg viewBox="0 0 150 150" style="width:150px;height:auto;flex:0 0 150px"><path d="M66,22 L75,8 L84,22" fill="#fff" stroke="#1F1E1B" stroke-width="2"/><ellipse cx="18" cy="76" rx="6" ry="15" fill="#fff" stroke="#1F1E1B" stroke-width="2"/><ellipse cx="132" cy="76" rx="6" ry="15" fill="#fff" stroke="#1F1E1B" stroke-width="2"/><circle cx="75" cy="76" r="56" fill="#fff" stroke="#1F1E1B" stroke-width="2"/><ellipse cx="106" cy="46" rx="20" ry="15" fill="#2F5F8A" opacity=".7"/><circle cx="55" cy="34" r="2.2" fill="#8A8577"/><circle cx="95" cy="34" r="2.2" fill="#8A8577"/><circle cx="50" cy="52" r="2.2" fill="#8A8577"/><circle cx="75" cy="52" r="2.2" fill="#8A8577"/><circle cx="100" cy="52" r="2.2" fill="#8A8577"/><circle cx="42" cy="76" r="2.2" fill="#8A8577"/><circle cx="75" cy="76" r="2.2" fill="#8A8577"/><circle cx="108" cy="76" r="2.2" fill="#8A8577"/><circle cx="50" cy="100" r="2.2" fill="#8A8577"/><circle cx="75" cy="100" r="2.2" fill="#8A8577"/><circle cx="100" cy="100" r="2.2" fill="#8A8577"/><circle cx="75" cy="118" r="2.2" fill="#8A8577"/><circle cx="117" cy="52" r="2.2" fill="#8A8577"/><circle cx="33" cy="52" r="2.2" fill="#8A8577"/><circle cx="75" cy="60" r="3.2" fill="#1F1E1B"/><text x="69" y="73" font-size="11" fill="#1F1E1B" text-anchor="end" font-family="Fira Sans,sans-serif" font-weight="600">FCz</text><text x="75" y="146" font-size="11" fill="#5F5D50" text-anchor="middle" font-family="et-book,Georgia,serif">top view, nose up</text></svg>' + '<div>' + btn('a regular ending', 'cadence_regular.mp3', 'cad0') + '<br>' + btn('the same, odd last chord', 'cadence_odd.mp3', 'cad1') + '<div style="font:15px et-book,Georgia,serif;color:#2F5F8A;margin:6px 0 0 6px">blue: where the ERAN is largest, right front</div></div></div>'
        + '<div style="margin-top:16px;font-family:et-book,Georgia,serif;text-align:left">' + ''.join(f'<div style="display:flex;gap:12px;align-items:baseline;padding:6px 0;border-top:1px solid #E4E0D9"><span style="flex:0 0 96px;font:600 14px Fira Sans,sans-serif;letter-spacing:.03em;text-transform:uppercase;color:#C45200">{k}</span><span style="font-size:20px;color:#1F1E1B">{v}</span></div>' for k, v in [('You hear', 'five chords, the last one legal but unexpected'), ('EEG shows', 'a negative dip in voltage, within 200 ms'), ('Its depth', 'the more unexpected the chord, the deeper'), ('Who', 'everyone, musicians a bit more')]) + '</div>', lw=600)
    + keybox('The brain held a ' + kw('prediction') + ' for the next chord, and the odd one broke it.', None, '.6em'),
    ref(a('Koelsch et al., J Cogn Neurosci 2000', 'https://doi.org/10.1162/089892900562183') + ': odd chords evoke it, deeper at the cadence end', a('Koelsch et al., Psychophysiology 2002', 'https://scholar.google.com/scholar?q=Koelsch+Schmidt+Kansok+2002+early+right+anterior+negativity+musical+expertise') + ': deeper in musicians'),
    'Play both. Everyone hears the odd one. What the curve is: EEG averaged over many trials, the voltage at right frontal electrodes after the last chord, an event related potential. Down means more negative voltage, by convention such a component is called a negativity, so the ERAN is a negative dip, largest over the right front of the head, F4 and F8 in the 10-20 system, hence right anterior. It is not the same spot as FCz later in the talk: FCz is top center, where a positive response to surprising notes in melodies peaks about 0.16 s. Both are EEG, two different components. How to read the size: the ERAN is a dip in microvolts, plotted downward. Its latency says how fast the brain flags the chord, about 150 to 200 ms. Its depth says how strongly the chord broke the prediction: Koelsch 2000 found it deeper when the Neapolitan came at the end of the cadence, where the expectation for the home chord is strongest, than in the middle, and Koelsch 2002 found it deeper in musicians, whose predictions are sharper. Koelsch and colleagues 2000: an unexpected chord at the end of a cadence evokes the early right anterior negativity, about 150 to 200 milliseconds after the chord, in nonmusicians too. The drawing is a schematic of the paper\'s finding, not data. Cadences synthesized for the talk in the style of Koelsch 2000. Bridge: expectation is not only for chords, it is for time too.'))
march = [t for t in OLDS if title(t).startswith('Try it: imagine a march')][0]
march_svg = padvb(re.search(r'<svg class="fig".*?</svg>', march, re.S).group(0))
def _beatrows():
    def spec(peaks, last):
        X = lambda f: 20 + f / 3.0 * 440
        g = f'<line x1="20" y1="62" x2="460" y2="62" stroke="#B9B4AA" stroke-width="1.5"/>'
        for f, new in peaks:
            col = ACC if new else SLATE
            g += f'<line x1="{X(f):.0f}" y1="62" x2="{X(f):.0f}" y2="{14 if new else 18}" stroke="{col}" stroke-width="{5 if new else 4}" stroke-linecap="round"/>' + T(X(f), 10, f'{f} Hz', 14, col, 'middle', 700 if new else 400)
        if last:
            for f in (0, 1, 2, 3): g += T(X(f), 82, f'{f}', 13, MUT, 'middle')
            g += T(240, 100, 'EEG frequency, Hz (schematic of the finding)', 13, MUT, 'middle')
        return f'<svg viewBox="0 0 480 {104 if last else 70}" style="width:480px;height:auto;display:block">{g}</svg>'
    rows = [('the beat, 2.4 per second', 'beat_plain.mp3', 'bt0', 'just listen', [(2.4, False)], 'The EEG locks on to the beat: 2.4 Hz.'),
            ('hear it as a march', 'beat_march.mp3', 'bt1', 'one two, one two', [(1.2, True), (2.4, False)], 'A new peak at 1.2 Hz, every second beat.'),
            ('hear it as a waltz', 'beat_waltz.mp3', 'bt2', 'one two three', [(0.8, True), (1.6, True), (2.4, False)], 'New peaks at 0.8 and 1.6 Hz, every third beat.')]
    out = '<div style="display:flex;flex-direction:column;gap:6px;margin:8px 40px 0">'
    for i, (lab, f_, c_, cue, peaks, txt) in enumerate(rows):
        out += ('<div style="display:flex;align-items:flex-start;gap:20px">'
                f'<div style="flex:0 0 230px;text-align:left;padding-top:16px">' + btn(lab, f_, c_).replace('min-width:200px', 'min-width:220px') + f'<div style="font:italic 16px et-book,Georgia,serif;color:#5F5D50;margin:2px 0 0 8px">{cue}</div></div>'
                + spec(peaks, i == 2)
                + f'<div style="flex:1;text-align:left;font:19px/1.35 et-book,Georgia,serif;color:#1F1E1B;padding-top:22px">{txt}</div></div>')
    return out + '<div style="font:18px et-book,Georgia,serif;color:#5F5D50;text-align:center;margin-top:2px">The sound never changed. Try it now, in your head.</div></div>'
S.append(sec(3, 'Imagine a march, and the brain adds a beat the sound does not have',
    _beatrows()
    + keybox('Listening is ' + kw('predicting') + '. To measure it note by note, we need a model of it.', None, '.6em'),
    ref(a('Nozaradan et al., J Neurosci 2011', 'https://doi.org/10.1523/JNEUROSCI.0411-11.2011')),
    'Audience moment, with sound. Play the plain beat and ask the room to hear it as a march, one two, one two. Then play the march version, accents every second beat, and the waltz version, accents every third, to help them feel it, then play the plain beat again and ask them to keep the march in their heads. In the experiment the sound had no accents at all, the accents are only a teaching aid here. Nozaradan and colleagues 2011, frequency tagging: listening to a 2.4 Hz pulse, the EEG spectrum has a peak at 2.4 Hz. Imagining a march adds a peak at 1.2 Hz, a waltz adds 0.8 and 1.6 Hz. The meter exists only in the brain. Schematic of the paper\'s finding. Bridge: the brain predicts. To measure prediction note by note we need a model of it, and the simplest model is a graph.'))
S.append(re.sub(r'<span class="status[^"]*">[^<]*</span>', '', pick('A tiny graph is enough to represent a piece of music', 3)).replace('A tiny graph is enough to represent a piece of music', 'The simplest model of expectation is a graph: which note follows which', 1))
S.append(pick('Fold 88 keys into 12 scale degrees', 3))
S.append(pick("Occam's razor: the simplest graph already names the tradition", 3))
S.append(colk('Richer nodes beat longer memory', 3))
S.append(colk('The longest memory sounds most like the style', 3))
S.append(stack(pick('A note transition graph predicts the listening brain', 3), oldk('Your brain predicts every next note', 3)))
old = OLDS
kern = [t for t in old if title(t).startswith('Past about eight notes')][0]
kern_svg = padvb(re.search(r'<svg class="fig".*?</svg>', kern, re.S).group(0)).replace('style="width:1000px"', 'style="width:900px;display:block;margin:6px auto 0"')
import math as _m
_FE = 'E D♯ E D♯ E B D C A · C E A B · E G♯ B C · E E D♯ E D♯ E B D C'.split()
def _kern():
    C = [1, 2, 3, 5, 8, 12, 25, 50, 100, 200, 400]
    brain = [0.35, 0.62, 0.78, 0.92, 1.0, 0.97, 0.9, 0.82, 0.74, 0.68, 0.66]
    acc = [0.2, 0.45, 0.58, 0.68, 0.75, 0.8, 0.86, 0.9, 0.93, 0.95, 0.96]
    X = lambda c: 60 + _m.log10(c) / _m.log10(400) * 560
    Y = lambda v: 250 - v * 200
    g = f'<line x1="60" y1="250" x2="630" y2="250" stroke="#8A8577"/>'
    for c in (1, 8, 25, 100, 400): g += f'<line x1="{X(c):.0f}" y1="250" x2="{X(c):.0f}" y2="256" stroke="#8A8577"/>' + T(X(c), 274, str(c), 15, MUT, 'middle')
    g += T(345, 298, 'notes of context the model may use', 16, MUT, 'middle')
    g += f'<polyline fill="none" stroke="#5B7F95" stroke-width="3" points="{" ".join(f"{X(c):.1f},{Y(v):.1f}" for c, v in zip(C, acc))}"/>'
    g += f'<polyline fill="none" stroke="{ACC}" stroke-width="3.5" points="{" ".join(f"{X(c):.1f},{Y(v):.1f}" for c, v in zip(C, brain))}"/>'
    g += T(X(400) - 4, Y(0.96) - 12, 'the model guesses the next note better', 15, '#5B7F95', 'end', 600)
    g += T(X(400) - 4, Y(0.66) + 24, 'but fits the brain worse', 15, ACC, 'end', 600)
    g += T(X(8), Y(1.0) - 14, 'brain fit peaks', 15, ACC, 'middle', 600)
    for c in (1, 8, 25):
        i = C.index(c)
        g += (f'<g class="kmark" data-win="{c}" style="opacity:{1 if c == 8 else 0};transition:opacity .3s">'
              f'<line x1="{X(c):.0f}" y1="40" x2="{X(c):.0f}" y2="250" stroke="#1F1E1B" stroke-dasharray="4 4"/>'
              f'<circle cx="{X(c):.0f}" cy="{Y(brain[i]):.0f}" r="7" fill="{ACC}" stroke="#fff" stroke-width="2"/>'
              f'<circle cx="{X(c):.0f}" cy="{Y(acc[i]):.0f}" r="6" fill="#5B7F95" stroke="#fff" stroke-width="2"/></g>')
    g += T(345, 306 + 14, 'redrawn after Kern et al. 2022, approximate, MEG and ECoG', 13, MUT, 'middle')
    return f'<svg viewBox="30 20 620 310" style="width:600px;height:auto;display:block">{g}</svg>'
def _chips():
    out = ''; n = 0
    idx = [i for i, t in enumerate(_FE) if t != '·']
    last = idx[-1]
    for i, t in enumerate(_FE):
        if t == '·': out += '<span style="width:10px;display:inline-block"></span>'; continue
        back = sum(1 for j in idx if i <= j <= last) - 1
        out += (f'<span class="kchip" data-back="{back}" style="display:inline-block;min-width:30px;padding:3px 4px;margin:2px;border-radius:5px;background:#F1EDE7;'
                f'font:600 17px et-book,Georgia,serif;color:#1F1E1B;text-align:center;transition:background .25s">{t}</span>')
    out += '<span style="display:inline-block;min-width:34px;padding:3px 4px;margin:2px 2px 2px 8px;border-radius:5px;border:2px dashed #1F1E1B;font:700 17px et-book,Georgia,serif;text-align:center">?</span>'
    return out
_kbtn = lambda c, lab: (f'<button class="kwin" data-win="{c}" style="height:34px;padding:0 14px;margin-right:8px;border-radius:3px;border:2px solid #5F5D50;'
                        f'background:{"#1F1E1B" if c == 8 else "#fff"};color:{"#fff" if c == 8 else "#5F5D50"};font:600 15px et-book,sans-serif;cursor:pointer">{lab}</button>')
S.append(sec(3, 'How far back does the listener look? About eight notes',
    '<div style="text-align:center;margin-top:2px">' + _chips() + '</div>'
    + '<div style="text-align:center;font:15px et-book,Georgia,serif;color:#5F5D50;margin:2px 0 6px">Für Elise. The model sees the shaded notes and guesses the next one. Each click lets it look further back:</div>'
    + '<div style="display:flex;gap:26px;align-items:flex-start;justify-content:center">'
    + '<div><div style="margin:0 0 4px 30px">' + _kbtn(1, 'last note') + _kbtn(8, 'last 8 notes') + _kbtn(25, 'last 25 notes') + '</div>' + _kern() + '</div>'
    + '<span class="fragment kstep" data-win="8" data-fragment-index="1"></span><span class="fragment kstep" data-win="25" data-fragment-index="2"></span>'
    + '<div class="fragment" data-fragment-index="3" style="flex:0 0 360px;background:#F4F1EC;border-radius:6px;padding:14px 16px;text-align:left;font-family:et-book,Georgia,serif;margin-top:40px">'
      '<div style="font:600 14px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#C45200">our note graphs agree</div>'
      '<div style="font-size:19px;line-height:1.35;margin-top:8px"><b>Style:</b> 1 or 2 notes of memory, each with its length, already name the tradition, 88.7%.</div>'
      '<div style="font-size:19px;line-height:1.35;margin-top:10px"><b>Generation:</b> the longest memory sounds most typical, by copying.</div></div>'
    + '</div>'
    + keybox('Short memory, rich notes: true for the ' + kw('brain') + ', and for musical style.', 4, '.5em'),
    ref(a('Kern et al., eLife 2022', 'https://doi.org/10.7554/eLife.80935') + ': brain fit peaks at short context though the model keeps improving', 'note graph results: Chen et al., in progress'),
    'No need to click the buttons, each click moves the window. On arrival: last note, the model sees only one note, it guesses poorly, and its surprise tracks the brain poorly too. Click, last 8 notes: the brain fit peaks here. Click, last 25 notes: the model guesses the next note even better, the blue line keeps rising, but its surprise fits the brain worse, the orange line falls. Kern and colleagues, eLife 2022, with MEG and intracranial recordings: the listening brain runs on short range predictions, about the last eight notes, even though longer context would predict the music better. The curves are redrawn and approximate, not the paper data. Click: our own note graphs say the same thing for style. One or two notes of memory, with each note carrying its length, already name the tradition at 88.7 percent, and the model with the longest memory sounds most typical only because it copies whole passages from training, the backup slides under Occam show both. Click: short memory, rich notes. This matters for writing music for a brain: the dials that count are local, what the next few notes do.'))
S.append(colk('MusicGen is a next token predictor for sound', 3))
S.append(pick('A music generator is a language model, with a pitch graph inside', 3))
S.append(pick('Do music generation models encode music theory?', 3))
# his note Dec 2: one plain takeaway under each of the three blocks, the closing two lines move down
def _probe_add(x):
    O = '<text x="{x}" y="390" font-size="16.5" font-weight="600" fill="#C45200" text-anchor="middle">{t}</text>'
    for cap, cx, take in (('the smallest MusicGen reads best', 220, 'It already knows chords, intervals and keys'),
                          ('Jukebox and MusicGen large', 600, 'It knows C4 and C5 are the same note'),
                          ('MERT and MusicGen, ISMIR 2026', 980, 'It knows which keys are neighbors')):
        k = x.index('</text>', x.index('>' + cap)) + len('</text>')
        x = x[:k] + O.format(x=cx, t=take) + x[k:]
    x = x.replace('x="590" y="414"', 'x="590" y="436"', 1).replace('x="590" y="446"', 'x="590" y="468"', 1)
    return x
S.append(_probe_add(colk('Inside a music generator, music theory has a shape', 3)))
def _layers():
    BL = '#2F5F8A'
    g = ('<style>@keyframes lyA{0%{opacity:0}4%{opacity:1}42%{opacity:1}48%{opacity:0}100%{opacity:0}}'
         '@keyframes lyB{0%{opacity:0}50%{opacity:0}54%{opacity:1}92%{opacity:1}98%{opacity:0}100%{opacity:0}}'
         '.lyA{opacity:0;animation:lyA 6s infinite}.lyB{opacity:0;animation:lyB 6s infinite}</style>')
    XS = [70 + 34 * k for k in range(13)]
    NY = [70 + 30 * i for i in range(5)]
    for k in range(12):
        for y1 in NY:
            for y2 in NY:
                g += f'<line x1="{XS[k]}" y1="{y1}" x2="{XS[k + 1]}" y2="{y2}" stroke="#E4E0D9" stroke-width=".6"/>'
    for k, x in enumerate(XS):
        for y in NY:
            g += f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{SLATE}" stroke-width="1.8"/>'
        g += T(x, 214, str(k), 13, MUT, 'middle')
    g += T(XS[6], 236, 'music model, layer', 15, MUT, 'middle')
    g += T(XS[0] - 4, 44, 'sound in', 14, MUT, 'start') + T(XS[12] + 4, 44, 'deeper', 14, MUT, 'end')
    # highlights
    def hl(ks, col, cls):
        o = f'<g class="{cls}">' + f'<rect x="{XS[ks[0]] - 16}" y="50" width="{XS[ks[-1]] - XS[ks[0]] + 32}" height="160" rx="10" fill="{col}" opacity=".12"/>'
        for k in ks:
            for y in NY: o += f'<circle cx="{XS[k]}" cy="{y}" r="7" fill="{col}"/>'
        return o
    BX, BY, BW, BH = 650, 40, 380, 260
    A = (BX + 0.53 * BW, BY + 0.56 * BH); Bs = [(BX + 0.34 * BW, BY + 0.62 * BH), (BX + 0.74 * BW, BY + 0.70 * BH)]
    gA = hl([1, 2, 3], BL, 'lyA') + f'<path d="M{XS[2]},48 C{XS[2]},0 {A[0]:.0f},0 {A[0]:.0f},{A[1] - 14:.0f}" fill="none" stroke="{BL}" stroke-width="2.5" stroke-dasharray="6 5"/>'
    gA += f'<circle cx="{A[0]:.0f}" cy="{A[1]:.0f}" r="24" fill="{BL}" opacity=".3"/><circle cx="{A[0]:.0f}" cy="{A[1]:.0f}" r="11" fill="{BL}"/>'
    gA += T(BX + BW / 2, BY + BH + 30, 'early layers  ↔  primary auditory cortex, first stop for sound', 17, BL, 'middle', 700) + '</g>'
    gB = hl([9, 10, 11], ACC, 'lyB')
    for b in Bs:
        gB += f'<path d="M{XS[10]},48 C{XS[10]},0 {b[0]:.0f},0 {b[0]:.0f},{b[1] - 14:.0f}" fill="none" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="6 5"/>'
        gB += f'<circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="24" fill="{ACC}" opacity=".3"/><circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="11" fill="{ACC}"/>'
    gB += T(BX + BW / 2, BY + BH + 30, 'late layers  ↔  areas further out, musical structure', 17, ACC, 'middle', 700) + '</g>'
    g += f'<image href="{_brain_uri}" x="{BX}" y="{BY}" width="{BW}" height="{BH}"/>' + gA + gB
    # curves aligned to the layer columns
    early = [0.42, 0.62, 0.68, 0.72, 0.57, 0.5, 0.37, 0.28, 0.25, 0.26, 0.32, 0.27, 0.37]
    far = [0.08, 0.23, 0.2, 0.23, 0.32, 0.46, 0.65, 0.68, 0.8, 0.86, 0.92, 0.89, 0.88]
    Y = lambda v: 390 - v * 120
    g += f'<line x1="{XS[0]}" y1="{Y(0)}" x2="{XS[12]}" y2="{Y(0)}" stroke="#B9B4AA"/>' + T(XS[0] - 10, Y(0.9), 'fit', 14, MUT, 'end')
    g += f'<polyline points="{" ".join(f"{x},{Y(v):.0f}" for x, v in zip(XS, early))}" fill="none" stroke="{BL}" stroke-width="3"/>'
    g += f'<polyline points="{" ".join(f"{x},{Y(v):.0f}" for x, v in zip(XS, far))}" fill="none" stroke="{ACC}" stroke-width="3"/>'
    g += T(XS[3], Y(0.72) - 10, 'primary auditory cortex', 14, BL, 'middle', 700) + T(XS[12] + 8, Y(0.88) + 4, 'further out', 14, ACC, 'start', 700)
    g += T(XS[6], 412, 'how well each layer predicts the electrodes, redrawn, approximate', 13, MUT, 'middle')
    g += T(BX + BW, BY + BH + 52, 'brain spots: schematic', 12, MUT, 'end')
    return g
S.append(sec(3, "A music AI's layers line up with the auditory cortex, from the ear outward",
    svgfig(1100, 420, _layers(), 1040).replace('viewBox="0 0 1100 420"', 'viewBox="0 -10 1100 430"', 1)
    + keybox('Sound details first, musical structure later: ' + kw('in the model and in the brain') + '.', None, '.2em'),
    ref('Mischler, Li, Bickel, Mehta, Mesgarani, Nat Commun 2025: music model layers map onto the auditory cortex hierarchy, piano music, 20 EEG listeners and 6 intracranial patients'),
    'Mischler and Mesgarani, Nature Communications 2025. People heard classical piano, 20 with EEG and 6 epilepsy patients with electrodes inside the brain, the curves come from the electrodes. The same music went through a music Transformer, and for each electrode they asked which layer predicts it best. The animation pairs them. Blue: the early layers, 1 to 3, best predict electrodes in primary auditory cortex, the first stop for sound from the ear. Orange: the late layers, around 10, best predict electrodes further out. The curves under the network share its layer axis: blue peaks early, orange keeps rising. So the model and the brain both go from sound details to musical structure. The brain spots are schematic. If asked: in our own EEG work the best layer is in the middle, about layer 2 to 3 in small models and layer 8 in MIDI-LLM, with the last layers near zero, so the best depth depends on the model and the measurement. That is why the next slides read the middle layer.'))
S.append(colk('Predict the next word well, and you predict the brain', 3))
S.append(oldk('Averaged over hundreds of notes', 3))
S.append(demo_slide())
def _transfer():
    import math
    BL = '#2F5F8A'
    g = '<style>@keyframes pf{0%{opacity:0}3%{opacity:1}17%{opacity:1}20%{opacity:0}100%{opacity:0}}.pf{opacity:0;animation:pf 6s infinite}</style>'
    # input notes
    g += ''.join(f'<line x1="10" y1="{150 + 9 * k}" x2="130" y2="{150 + 9 * k}" stroke="#B9B4AA" stroke-width="1.2"/>' for k in range(5))
    for k, st in enumerate((3, 5, 4, 7, 6)):
        x, y = 26 + 23 * k, 196 - st * 4.5
        g += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="{INK}" transform="rotate(-20 {x} {y})"/>'
    g += T(70, 232, 'the notes', 15, MUT, 'middle')
    g += f'<path d="M138,170 L170,170" stroke="{SLATE}" stroke-width="2.5"/><path d="M162,163 L172,170 L162,177" fill="none" stroke="{SLATE}" stroke-width="2.5"/>'
    # network
    layers = [(200, 5), (280, 8), (380, 12), (480, 8), (560, 5)]
    pos = []
    for x, n in layers:
        h = 26 * (n - 1); pos.append([(x, 170 - h / 2 + 26 * i) for i in range(n)])
    for L in range(4):
        for (x1, y1) in pos[L]:
            for (x2, y2) in pos[L + 1]:
                g += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#DDD8D0" stroke-width=".8"/>'
    g += f'<rect x="362" y="{pos[2][0][1] - 18}" width="36" height="{pos[2][-1][1] - pos[2][0][1] + 36}" rx="18" fill="none" stroke="{ACC}" stroke-width="2" stroke-dasharray="5 4"/>'
    for L, col in enumerate(pos):
        for (x, y) in col:
            g += f'<circle cx="{x}" cy="{y}" r="{8 if L == 2 else 7}" fill="{SLATE if L != 2 else "#fff"}" stroke="{SLATE}" stroke-width="2"/>'
    g += T(380, 340, 'music model, middle layer', 16, ACC, 'middle', 700)
    # brain
    BX, BY, BW, BH = 720, 70, 330, 226
    g += f'<image href="{_brain_uri}" x="{BX}" y="{BY}" width="{BW}" height="{BH}"/>'
    g += T(BX + BW / 2, 340, 'the listener&#39;s EEG', 16, BL, 'middle', 700)
    groups = [(0, 1, 2), (3, 4), (5, 6, 7), (8, 9), (10, 11)]
    spots = [(0.72, 0.22), (0.45, 0.16), (0.22, 0.32), (0.55, 0.45), (0.80, 0.50)]
    for k, (grp, (sx, sy)) in enumerate(zip(groups, spots)):
        bx, by = BX + sx * BW, BY + sy * BH
        cy = sum(pos[2][i][1] for i in grp) / len(grp)
        o = f'<g class="pf" style="animation-delay:{k * 1.2}s">'
        for i in grp:
            x, y = pos[2][i]
            o += f'<circle cx="{x}" cy="{y}" r="13" fill="{ACC}" opacity=".35"/><circle cx="{x}" cy="{y}" r="8" fill="{ACC}"/>'
        o += f'<path d="M398,{cy:.0f} C560,{cy:.0f} {bx - 140:.0f},{by:.0f} {bx - 16:.0f},{by:.0f}" fill="none" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="6 5"/>'
        o += f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="22" fill="{ACC}" opacity=".3"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="11" fill="{ACC}" opacity=".9"/>'
        g += o + '</g>'
    g += T(1050, 362, 'schematic', 13, MUT, 'end')
    return g
S.append(sec(3, 'Parts of a music model light up with parts of the listening brain',
    svgfig(1100, 370, _transfer(), 960)
    + '<div class="fragment" data-fragment-index="1" style="display:flex;gap:16px;align-items:stretch;margin:0 30px"><div style="flex:0 0 250px;font:600 19px et-book,Georgia,serif;color:#1F1E1B;text-align:left;line-height:1.3;align-self:center">Learned on 20 Bach listeners, frozen, then tried on strangers:</div><div style="flex:1;background:#F4F1EC;border-radius:6px;padding:8px 14px;text-align:left"><div style="font:600 34px et-book,Georgia,serif;color:#C45200;line-height:1.1">29 of 29 <span style="font-size:22px;color:#5F5D50">· 100%</span></div><div style="font:19px et-book,Georgia,serif;color:#1F1E1B">people hearing 107 pop songs</div></div><div style="flex:1;background:#F4F1EC;border-radius:6px;padding:8px 14px;text-align:left"><div style="font:600 34px et-book,Georgia,serif;color:#C45200;line-height:1.1">19 of 21 <span style="font-size:22px;color:#5F5D50">· 90%</span></div><div style="font:19px et-book,Georgia,serif;color:#1F1E1B">musicians hearing Bach chorales</div></div><div style="flex:1;background:#F4F1EC;border-radius:6px;padding:8px 14px;text-align:left"><div style="font:600 34px et-book,Georgia,serif;color:#C45200;line-height:1.1">0.090 <span style="font-size:22px;color:#5F5D50">· vs about 0</span></div><div style="font:19px et-book,Georgia,serif;color:#1F1E1B">trained model vs never trained</div></div></div>'
    + keybox('What the model ' + kw('learned') + ' about music, the brain tracks too, across people and styles.', 2, '.4em'),
    ref('Chen et al., music model and EEG, in progress. Data: Di Liberto 2020, OpenNeuro ds005876, Marion 2021'),
    "Our own work, in progress, preregistered. The animation is a schematic: groups of units in the middle layer of a music model, MIDI-LLM layer 8, light up with parts of the listener's EEG. In the real analysis one readout, a weighted sum of that layer for every note, predicts the EEG response to that note, mostly at FCz on top of the head. We learn the readout once, on 20 people listening to Bach piano, then freeze it. Click: tried on strangers. 29 of 29 people hearing 107 pop songs, predicted and measured EEG rise and fall together, mean r 0.090. 19 of 21 musicians hearing Bach chorale melodies, mean 0.159. The same model with random weights gives about 0, so it is what the model learned, not its architecture. Click: this does not say Bach and pop are the same music. Most of what the readout uses is how the current note relates in pitch to the last three or four notes, and the brain reacts to that local pattern the same way in both. Honest caveat if asked: a small lookup table of the last three intervals, learned straight from the Bach EEG, gets 0.078 of the 0.090, the model adds a real but smaller extra part. Per note the correlations are small, the strength is that they hold for nearly every person.", st='In progress'))

# Part 4. Write
def _writers():
    import random
    rnd = random.Random(7)
    BL = '#2F5F8A'
    g = T(290, 26, 'a model of the brain', 17, MUT, 'middle') + T(545, 26, 'writes something new', 17, MUT, 'middle') + T(800, 26, 'shown to a real brain', 17, MUT, 'middle')
    def net(x, y):
        pts = [[(x + 20 + 50 * c, y + 18 + r * 22) for r in range(n)] for c, n in enumerate((3, 4, 3))]
        o = f'<rect x="{x}" y="{y}" width="140" height="100" rx="8" fill="{TINT}"/>'
        for c in range(2):
            for (x1, y1) in pts[c]:
                for (x2, y2) in pts[c + 1]:
                    o += f'<line x1="{x1}" y1="{y1 + 10}" x2="{x2}" y2="{y2}" stroke="#B9B4AA" stroke-width="1"/>'
        for c in range(3):
            for (x1, y1) in pts[c]:
                o += f'<circle cx="{x1}" cy="{y1 + (10 if c != 1 else 0)}" r="6" fill="{SLATE}"/>'
        return o
    def flow(x1, x2, y, dur, col):
        d = f'M{x1},{y} L{x2},{y}'
        o = f'<path d="{d}" stroke="#B9B4AA" stroke-width="2.5" fill="none"/><path d="M{x2 - 10},{y - 7} L{x2},{y} L{x2 - 10},{y + 7}" fill="none" stroke="#B9B4AA" stroke-width="2.5"/>'
        for k in range(3):
            o += f'<circle r="5" fill="{col}"><animateMotion dur="{dur}s" begin="{k * dur / 3:.2f}s" repeatCount="indefinite" path="{d}"/></circle>'
        return o
    def brain(x, y, gx, gy, ok, lab):
        o = f'<image href="{_brain_uri}" x="{x}" y="{y}" width="150" height="103" opacity="{1 if ok else .35}"/>'
        if ok:
            o += (f'<circle cx="{x + gx}" cy="{y + gy}" r="12" fill="{ACC}" opacity=".85"><animate attributeName="r" values="9;16;9" dur="1.4s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values=".95;.45;.95" dur="1.4s" repeatCount="indefinite"/></circle>')
        else:
            o += f'<text x="{x + 75}" y="{y + 66}" font-size="44" text-anchor="middle" fill="{ACC}" font-family="et-book,Georgia,serif" font-weight="700">?</text>'
        return o
    def row(i, dom, icon, stim, gx, gy, ok, res):
        y = 50 + i * 130
        fr = f' class="fragment" data-fragment-index="{i}"' if i else ''
        o = f'<g{fr}>' + icon(70, y + 36) + T(70, y + 92, dom, 19, INK, 'middle', 600)
        o += net(220, y) + flow(362, 430, y + 50, 1.4, ACC if ok else '#C9C3BA') + stim(440, y) + flow(658, 718, y + 50, 1.4, ACC if ok else '#C9C3BA') + brain(724, y - 2, gx, gy, ok, '')
        o += (f'<rect x="900" y="{y + 14}" width="190" height="72" rx="6" fill="{"#FDEFE3" if ok else "#fff"}" stroke="{ACC}" stroke-width="{0 if ok else 2.5}" {"" if ok else "stroke-dasharray=\"7 6\""}/>'
              + ''.join(T(995, y + (44 if len(res) > 1 else 56) + 24 * k, t, 17, INK if ok else ACC, 'middle', 600 if k == 0 else 400) for k, t in enumerate(res)))
        return o + '</g>'
    eye = lambda x, y: (f'<path d="M{x - 30},{y} Q{x},{y - 26} {x + 30},{y} Q{x},{y + 26} {x - 30},{y} z" fill="none" stroke="{INK}" stroke-width="2.5"/>'
                        f'<circle cx="{x}" cy="{y}" r="10" fill="{BL}"/><circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
    talk = lambda x, y: (f'<path d="M{x - 30},{y - 20} h60 a8,8 0 0 1 8,8 v26 a8,8 0 0 1 -8,8 h-38 l-14,12 v-12 h-8 a8,8 0 0 1 -8,-8 v-26 a8,8 0 0 1 8,-8 z" fill="none" stroke="{INK}" stroke-width="2.5"/>'
                         + ''.join(f'<line x1="{x - 20}" y1="{y - 8 + 10 * k}" x2="{x + 22 - 14 * k}" y2="{y - 8 + 10 * k}" stroke="{MUT}" stroke-width="2.5"/>' for k in range(3)))
    note = lambda x, y: (f'<ellipse cx="{x - 12}" cy="{y + 16}" rx="11" ry="8" fill="{INK}" transform="rotate(-20 {x - 12} {y + 16})"/><ellipse cx="{x + 20}" cy="{y + 8}" rx="11" ry="8" fill="{INK}" transform="rotate(-20 {x + 20} {y + 8})"/>'
                         f'<path d="M{x - 2},{y + 14} V{y - 26} L{x + 30},{y - 34} V{y + 6}" fill="none" stroke="{INK}" stroke-width="3"/><path d="M{x - 2},{y - 18} L{x + 30},{y - 26}" stroke="{INK}" stroke-width="7"/>')
    def tiles(x, y):
        cols = ['#F76902', BL, '#E8B04B', '#7A9E7E', '#B5523B', '#5B7FA6']
        o = ''
        for t in range(3):
            tx = x + t * 72
            o += f'<clipPath id="wtile{t}"><rect x="{tx}" y="{y + 10}" width="64" height="64" rx="4"/></clipPath><g clip-path="url(#wtile{t})"><rect x="{tx}" y="{y + 10}" width="64" height="64" fill="{TINT}"/>'
            for _ in range(14):
                cx, cy = tx + rnd.uniform(0, 64), y + 10 + rnd.uniform(0, 64)
                if t == 0: o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rnd.uniform(3, 12):.0f}" fill="{rnd.choice(cols)}" opacity=".8"/>'
                elif t == 1: o += f'<line x1="{cx - 20:.0f}" y1="{cy - 12:.0f}" x2="{cx + 20:.0f}" y2="{cy + 12:.0f}" stroke="{rnd.choice(cols)}" stroke-width="{rnd.uniform(2, 6):.0f}" opacity=".85"/>'
                else: o += f'<path d="M{cx:.0f},{cy:.0f} q10,-14 20,0 t20,0" fill="none" stroke="{rnd.choice(cols)}" stroke-width="4" opacity=".85"/>'
            o += '</g>'
        return o + T(x + 105, y + 94, 'images no camera took', 15, MUT, 'middle')
    def sents(x, y):
        o = ''
        for k, (lab, arr) in enumerate((('drive it', '&#8593;'), ('quiet it', '&#8595;'))):
            yy = y + 6 + k * 42
            o += f'<rect x="{x}" y="{yy}" width="210" height="34" rx="5" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
            o += ''.join(f'<rect x="{x + 12 + w0}" y="{yy + 14}" width="{w1}" height="7" rx="3" fill="#C9C3BA"/>' for w0, w1 in ((0, 34), (40, 22), (68, 40)))
            o += T(x + 160, yy + 23, arr + ' ' + lab, 15, ACC if k == 0 else BL, 'middle', 700)
        return o + T(x + 105, y + 98, 'sentences picked by the model', 15, MUT, 'middle')
    def staff(x, y):
        o = ''.join(f'<line x1="{x}" y1="{y + 22 + 9 * k}" x2="{x + 210}" y2="{y + 22 + 9 * k}" stroke="#B9B4AA" stroke-width="1.2"/>' for k in range(5))
        for k, st in enumerate((2, 4, 3, 6, 5, 7, 4)):
            nx, ny = x + 22 + k * 28, y + 58 - st * 4.5
            o += f'<ellipse cx="{nx}" cy="{ny}" rx="7" ry="5" fill="{INK}" transform="rotate(-20 {nx} {ny})"/><line x1="{nx + 6}" y1="{ny}" x2="{nx + 6}" y2="{ny - 24}" stroke="{INK}" stroke-width="1.6"/>'
        return o + T(x + 105, y + 94, 'music written for one brain', 15, MUT, 'middle')
    g += row(0, 'Vision, 2019', eye, tiles, 18, 50, True, ['monkey neurons', 'fired harder than', 'for real photos'])
    g += row(1, 'Language, 2024', talk, sents, 104, 58, True, ['new people', 'language network', 'up or down'])
    g += row(2, 'Music', note, staff, 0, 0, False, ['not done yet'])
    return g
S.append(sec(4, 'Part 4. Write: vision and language already write stimuli for a brain. Music has not.',
    svgfig(1100, 420, _writers(), 1040) + keybox('The missing step for music: ' + kw('write, then verify') + ' in new listeners.', 3, '.1em'),
    ref(a('Bashivan et al., Science 2019', 'https://doi.org/10.1126/science.aav9436'), a('Tuckute et al., Nat Hum Behav 2024', 'https://doi.org/10.1038/s41562-023-01783-7')),
    'Part Write, the dial on the map. Each row is the same recipe: a model of the brain writes something new, then a real brain checks it. The dots flow along the recipe. In vision, Bashivan, Kar and DiCarlo 2019 used a model of area V4 to synthesize images that drove neural sites beyond natural images. In language, Tuckute and colleagues 2024 used a GPT based encoding model to pick sentences that drive or suppress the language network, confirmed in new participants (click for this row). Click: in music, the last box is empty, we found no study through November 2026. (VERIFY both papers against the PDFs before the talk.)'))
S.append(sec(4, 'One dial takes the same notes from shuffled to almost a tune',
    two(f'<iframe class="fe-frame" data-src="figs/fe-chain.html?autoplay=1" width="600" height="340" style="border:0;display:block" title="Für Elise Markov chain"></iframe>',
        btn('order 0, shuffled', 'fe_shuffled.mp3', 'fd0') + '<br>' + btn('order 1, walk the graph', 'fe_order1.mp3', 'fd1') + '<br>' + btn('Beethoven', 'fe_real.mp3', 'fd2')
        + line('Same notes and rhythm. Only the order moves.', 20, MUT, 16), lw=600),
    ref('Chen et al., Markov graph analysis, in preparation'),
    'Back to the running example from Part Model. One dial, the order of the note graph. Order 0 shuffles the same notes, order 1 walks the tiny graph, and then Beethoven. Same notes and rhythm. A stimulus set with one parameter, the thing the trials lacked.', st='In progress'))
dial = [t for t in old if title(t).startswith('Turn one dial inside a neural music generator')][0]
dial_svg = padvb(re.search(r'<svg class="fig".*?</svg>', dial, re.S).group(0)).replace('#7D55C7', SLATE).replace('style="width:1150px"', 'style="width:1000px;display:block;margin:6px auto 0"')
S.append(sec(4, 'Turn one dial inside MusicGen: same seed, only the tempo words change',
    '<div style="text-align:center">' + btn('slow', 'mg_tempo_slow.mp3', 'mg0') + btn('medium', 'mg_tempo_medium.mp3', 'mg1') + btn('fast', 'mg_tempo_fast.mp3', 'mg2') + '</div>' + dial_svg,
    ref(a('Copet et al., MusicGen, NeurIPS 2023', 'https://arxiv.org/abs/2306.05284')),
    'Same dial in a neural generator. Same seed, only the tempo words in the prompt change. We asked for 60, 100 and 160 beats per minute and measured 59, 100 and 158. Generated for this talk. A dial a body signal could set.'))
S.append(oldk('A neural generator plays the same three melodies', 4))
def _blind():
    import math
    BL = '#2F5F8A'
    eeg = '<polyline fill="none" stroke="' + BL + '" stroke-width="2.2" points="' + ' '.join(f'{150 + i * 4},{66 + 8 * math.sin(i * 0.9) + 5 * math.sin(i * 2.3):.1f}' for i in range(45)) + '"/>'
    g = T(10, 22, '1 · the listener hears real Bach, EEG is recorded', 15, INK, 'start', 700)
    g += f'<rect x="10" y="36" width="120" height="56" rx="8" fill="#F1EDE7"/>' + T(70, 70, 'real Bach', 16, INK, 'middle', 600) + eeg + T(340, 72, 'EEG', 14, BL, 'start', 700)
    g += T(10, 122, '2 · a model writes a fake continuation, leaps matched', 15, INK, 'start', 700)
    g += f'<rect x="10" y="134" width="120" height="44" rx="8" fill="#fff" stroke="#D7D2CB"/>' + T(70, 162, 'real notes', 15, INK, 'middle')
    g += f'<rect x="150" y="134" width="120" height="44" rx="8" fill="#fff" stroke="#D7D2CB" stroke-dasharray="5 4"/>' + T(210, 162, 'fake notes', 15, MUT, 'middle')
    g += T(10, 208, '3 · which notes does the EEG fit better?', 15, INK, 'start', 700)
    g += T(10, 228, 'each note is turned into a predicted EEG response, then matched note by note', 13, MUT, 'start')
    jy = 262
    X = lambda v: 300 + (v - 40) / 60 * 260
    rows = [('read the notes with 37 hand made features', 51, '#B9B4AA'), ('read with a music model, one listener', 65, '#7E9DB4'), ('read with a music model, 20 listeners', 96, ACC)]
    for i, (lab, v, col) in enumerate(rows):
        y = jy + i * 42
        g += T(290, y + 20, lab, 14.5, INK if i == 2 else MUT, 'end', 700 if i == 2 else 400)
        g += f'<rect x="{X(40):.0f}" y="{y}" width="{X(v) - X(40):.0f}" height="28" rx="3" fill="{col}"/>' + T(X(v) + 8, y + 20, f'{v}%', 17, INK, 'start', 700)
    g += f'<line x1="{X(50):.0f}" y1="{jy - 6}" x2="{X(50):.0f}" y2="{jy + 124}" stroke="#1F1E1B" stroke-dasharray="4 4"/>' + T(X(50), jy + 140, 'coin flip', 13, MUT, 'middle')
    g += T(10, jy + 160, '93 new passages of 80 notes', 13, MUT, 'start')
    return f'<svg viewBox="0 0 620 430" style="width:600px;height:auto;display:block">{g}</svg>'
def _headmap():
    g = '<circle cx="150" cy="150" r="110" fill="#fff" stroke="#1F1E1B" stroke-width="2.5"/>'
    g += '<path d="M135,42 L150,22 L165,42" fill="#fff" stroke="#1F1E1B" stroke-width="2.5"/>'
    g += '<path d="M40,130 C24,135 24,170 40,175" fill="#fff" stroke="#1F1E1B" stroke-width="2.5"/><path d="M260,130 C276,135 276,170 260,175" fill="#fff" stroke="#1F1E1B" stroke-width="2.5"/>'
    for (x, y) in [(150, 150), (110, 150), (190, 150), (70, 150), (230, 150), (150, 110), (115, 112), (185, 112), (150, 190), (115, 188), (185, 188), (150, 230), (120, 232), (180, 232), (150, 75), (122, 78), (178, 78), (90, 105), (210, 105), (90, 195), (210, 195)]:
        g += f'<circle cx="{x}" cy="{y}" r="6" fill="#E4E0D9"/>'
    g += '<ellipse class="demozone" cx="150" cy="140" rx="78" ry="50" fill="#F76902" opacity=".14"/>'
    g += f'<circle cx="150" cy="128" r="13" fill="{ACC}"/>' + T(150, 133, 'FCz', 10, '#fff', 'middle', 700)
    for (x, y, lab) in [(105, 60, 'AF7'), (195, 60, 'AF8'), (52, 178, 'TP9'), (248, 178, 'TP10')]:
        g += f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#2F5F8A" stroke-width="3"/>'
    g += T(150, 290, 'top of the head, nose up', 13, MUT, 'middle')
    return f'<svg viewBox="0 0 300 300" style="width:250px;height:auto;display:block">{g}</svg>'
S.append(sec(4, 'The EEG knows which notes it heard, if a music model reads them',
    '<div style="display:flex;gap:30px;align-items:flex-start;justify-content:center;margin-top:4px">' + _blind()
    + '<div class="fragment" data-fragment-index="1" style="flex:0 0 360px;text-align:left">'
      '<div style="font:600 14px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#5F5D50;margin-bottom:4px">which electrodes carry it</div>'
      '<div style="display:flex;gap:12px;align-items:center">' + _headmap()
      + '<div style="font-family:et-book,Georgia,serif;font-size:18px;line-height:1.35">'
        '<div><span style="color:#F76902;font-weight:700">FCz alone: 96%</span><br>one spot on top</div>'
        '<div style="margin-top:12px"><span style="color:#2F5F8A;font-weight:700">headband spots:</span><br><span style="color:#2F5F8A;font-weight:700">50 to 54%</span>, chance<br>forehead, behind the ears</div></div></div>'
      '<div style="margin-top:10px;background:#FDE3CF;border-radius:6px;padding:8px 12px;font:17px et-book,Georgia,serif;line-height:1.35"><b>Same spot as the live demo:</b> surprising notes lit up the top of the head there too.</div></div></div>'
    + keybox('Hand made features miss it. A music model hears what the brain heard, so the brain can ' + kw('grade') + ' music.', 2, '.4em'),
    ref('Chen et al., music model and EEG, in progress. Data: ' + a('Di Liberto et al., eLife 2020', 'https://doi.org/10.7554/eLife.51784')),
    'The core result, in progress and preregistered. Step 1: 20 people listened to Bach piano pieces and their EEG was recorded, they only ever heard the real music. Step 2: for each passage a music model, AMT, writes a fake continuation from the same opening, picked so its leap size matches the real one. Step 3: which set of notes does the recorded EEG fit better? To answer, each note is turned into a predicted EEG response, a linear readout fitted on other Bach pieces, and the predicted responses are correlated with the measured ones note by note over 80 notes. The real notes should fit better. Two ways to describe a note. Hand made: 37 standard note features, intervals, pitch, duration and so on, computed for each note from it and the notes before it. That gets 51 percent, a coin flip. Music model: the middle layer state of MIDI-LLM at each note, a different model from the one that wrote the fakes, so it is not recognizing its own writing. One listener alone gets about 65 percent, 19 of 20 above chance, the group EEG gets 96 percent on 93 new 80 note passages. There is no model only number: without EEG the model has nothing to judge, the test is always EEG read through one description of the notes. Click: one electrode at FCz, on top of the head, is enough for 96 percent. Call back the live demo: the shaded patch is where MusicGen surprise lit up the scalp map, 11 frontocentral channels with FCz in the middle, peaking 0.16 s after the note. Two different tests, two different datasets, the same spot. The positions a consumer headband uses, forehead and behind the ears, the four blue rings, are at chance, 50 to 54. So the hardware matters, see the devices slide. Click: the brain hears something the note statistics miss, and that makes it a judge for a generator.'))
def _steer():
    import math, random
    g = T(10, 22, 'inside the model', 15, MUT, 'start', 700)
    cx, cy = 150, 170
    random.seed(3)
    for i in range(30):
        ang = random.uniform(0, 2 * math.pi); L = random.uniform(60, 95)
        g += f'<line x1="{cx}" y1="{cy}" x2="{cx + L * math.cos(ang):.0f}" y2="{cy + L * math.sin(ang):.0f}" stroke="#B9B4AA" stroke-width="1.6"/>'
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx + 118}" y2="{cy - 70}" stroke="{ACC}" stroke-width="5" marker-end="url(#starr)"/>'
    g += '<defs><marker id="starr" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#F76902"/></marker></defs>'
    g += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#1F1E1B"/>' + T(cx + 70, cy - 122, 'the direction', 15, ACC, 'start', 700) + T(cx + 70, cy - 104, 'that matched the brain', 15, ACC, 'start', 700)
    g += T(cx, 290, '30 random directions in gray', 14, MUT, 'middle')
    # number line
    X = lambda v: 360 + v / 5 * 400
    g += T(360, 22, 'how much bigger the leaps get, in semitones', 15, MUT, 'start', 700)
    g += f'<line x1="{X(0)}" y1="170" x2="{X(5)}" y2="170" stroke="#8A8577" stroke-width="2"/>'
    for v in range(6): g += f'<line x1="{X(v)}" y1="165" x2="{X(v)}" y2="175" stroke="#8A8577"/>' + T(X(v), 194, str(v), 14, MUT, 'middle')
    g += f'<rect x="{X(0)}" y="140" width="{X(3.7) - X(0):.0f}" height="22" rx="3" fill="#E4E0D9"/>' + T(X(1.85), 132, 'every random direction: 3.7 at most', 14, MUT, 'middle')
    for v, lab, yy in [(4.3, '+4.3 brain direction', 110), (4.5, '+4.5 again, new seed', 230)]:
        g += f'<circle cx="{X(v):.0f}" cy="170" r="10" fill="{ACC}" stroke="#fff" stroke-width="2"/>' + f'<line x1="{X(v):.0f}" y1="{170 + (-12 if yy < 170 else 12)}" x2="{X(v):.0f}" y2="{yy + (6 if yy < 170 else -16)}" stroke="{ACC}"/>' + T(X(v), yy, lab, 15, ACC, 'middle', 700)
    return f'<svg viewBox="0 0 800 300" style="width:860px;height:auto;display:block;margin:0 auto">{g}</svg>'
S.append(sec(4, 'Steered along the brain&#39;s direction, a music model writes bigger leaps',
    _steer()
    + line('Honest limit: the push changes leap size only, and another model does not rate the result as more brain like.', 19, MUT, 4).replace('text-align:left', 'text-align:center')
    + keybox('A first ' + kw('dial') + ' found by the brain, not yet a dose.', 1, '.5em'),
    ref('Chen et al., music model and EEG, in progress'),
    'A first step from reading to writing. Inside the symbolic music model there is one direction that matched the brain on the last slide, the orange arrow. Push the model along it while it composes and the melody leaps more, the mean interval grows by 4.3 semitones, 4.5 in a replication with a new seed. Pushing along 30 random directions of the same length, the gray arrows, never gave more than 3.7. Say the limit on screen: the push changes leap size only, and another model does not rate the result as more brain like. A dial found by the brain, not yet a dose.'))
S.append(oldk('Prediction: the more natural the order', 4))
S.append(sec(4, 'Close the loop: the brain\'s response chooses the next phrase',
    two(img('eeg_experiment.jpg', 360, 'A listener in an EEG cap'),
        btn('the same piece moving through three settings', 'mg_adapt_mockup.mp3', 'loop')
        + line('Read the response, set the dial, play the next phrase.', 22, INK, 18)
        + line('Baseline EEG already predicts who responds to sleep sound stimulation and to 40 Hz.', 20, MUT, 14), lw=360)
    + keybox('From a playlist to a ' + kw('controller') + '.', 1, '.9em'),
    ref('Sound: a mock up. ' + a('Responder preprint, medRxiv 2025', 'https://www.medrxiv.org/content/10.1101/2025.11.12.25340010v1.full.pdf'), a('Chan et al. 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12552893/')),
    'Vision. The sound is a mock up of the same piece moving through three settings. Read the response, set the dial, play the next phrase. InTandem already does it with steps instead of EEG, and in sleep stimulation and 40 Hz the people who respond can be told apart by their EEG. Click: from a playlist to a controller. Photo: Flexagoon, Wikimedia Commons, CC0.', st='Vision'))
def _rx():
    BL='#2F5F8A'
    def card(title, sub, rows, hot):
        bd = '3px solid #F76902' if hot else '2px solid #D7D2CB'
        out = (f'<div style="flex:1;background:#fff;border:{bd};border-radius:10px;padding:14px 18px;text-align:left;font-family:et-book,Georgia,serif">'
               f'<div style="font:600 13px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:{"#C45200" if hot else "#5F5D50"}">{title}</div>'
               f'<div style="font-size:15px;color:#5F5D50;margin-bottom:8px">{sub}</div>')
        for k, v, tag in rows:
            out += (f'<div style="display:flex;align-items:baseline;gap:10px;padding:6px 0;border-top:1px solid #F1EDE7">'
                    f'<span style="flex:0 0 110px;font-size:16px;color:#5F5D50">{k}</span><span style="flex:1;font-size:19px;color:#1F1E1B">{v}</span>'
                    + (f'<span style="font:600 12px Fira Sans,sans-serif;color:#C45200;background:#FDE3CF;border-radius:999px;padding:2px 8px;white-space:nowrap">{tag}</span>' if tag else '')
                    + '</div>')
        return out + '</div>'
    left = card('a trial today reports', 'a typical music arm', [('music', 'her favorite playlist', ''), ('length', '30 min, 3 times a week', ''), ('measured', 'a mood scale, after 6 weeks', '')], False)
    right = card('a dose could report', 'an imagined example, listener aged 81', [
        ('tempo', '72 beats per minute', 'the beat'),
        ('surprise', 'one unexpected note per phrase', 'learning zone'),
        ('timbre', 'piano and voice', ''),
        ('length', '20 min, after lunch', ''),
        ('adjust', 'each week, from her EEG and heart rate', 'the loop')], True)
    return ('<div style="display:flex;gap:18px;align-items:stretch;margin:8px 40px 0">' + left
            + '<div style="flex:0 0 40px;align-self:center;font-size:34px;color:#F76902;text-align:center">&#8594;</div>'
            + '<div class="fragment" data-fragment-index="1" style="flex:1.35;display:flex">' + right + '</div></div>')
S.append(sec(4, 'From a playlist to a dose: what a music prescription could say',
    _rx() + keybox('Every line is a setting a generator can hold, and the brain can check.', 2, '.6em'),
    ref('Imagined example, not a treatment claim. Tags point back to the slides that support each line'),
    'Close Part 3 by turning everything into one page. Left: what a music trial reports today, a favorite playlist, a session length, a mood scale weeks later, so nobody can say which part of the music worked. Click: what a dose could report instead. Each orange tag points back to evidence in this talk. Tempo: the beat that made patients walk faster. Surprise: the learning zone, one unexpected note per phrase, as in the Ode to Joy dial. Adjust: the closed loop, each week from her EEG and heart rate. Timbre and length are simple settings. The listener is imagined, this is a picture of how trials could report music, not a treatment claim. Click: every line is something a generator can hold steady and the brain can check. It is also the Music Facts label from the opening, now filled in.'))

S.append(colk('Our plan: a graph from inside MusicGen', 4))
S.append(sec(4, 'Three experiments you could run next month with these stimuli',
    row(ptile('eeg_experiment.jpg', 'An EEG experiment', w=300, h=130), ptile('photo_wearable.jpg', 'A heart rate band', w=300, h=130), ptile('older_adults_choir.jpg', 'Older adults singing', w=300, h=130), top=0)
    + row(card('EEG lab', '3 orders', 'of the same notes. Fit your own TRF. ' + btn('play', 'fe_order1.mp3', 'x1'), w=300),
        card('ECG or wearables lab', '3 tempi', 'same seed. Heart rate and skin conductance. ' + btn('play', 'mg_tempo_fast.mp3', 'x2'), w=300),
        card('Clinical team', 'log the dial', 'record the settings of whatever music you already play', w=300), top=20)
    + keybox('Stimuli, settings and code are ' + kw('open') + '. Take them.', None, '.2em'),
    '', 'The ask, made concrete, and the map once more with Write lit. An EEG lab can run the three orders tomorrow. A wearables lab can run the three tempi. A clinical team can start by logging what was played, so trials stop being playlists.'))

def _recap():
    BL, OR = '#2F5F8A', '#F76902'
    def mini(mode):
        top_on = mode in ('model', 'write'); bot_on = mode in ('read', 'write')
        if mode == 'open':
            return ('<svg viewBox="0 0 100 70" style="width:74px;height:52px;display:block;flex:0 0 74px">'
                    '<ellipse cx="40" cy="52" rx="13" ry="9.5" fill="#1F1E1B" transform="rotate(-20 40 52)"/><rect x="50" y="10" width="5" height="42" fill="#1F1E1B"/>'
                    '<path d="M55,10 C66,15 74,19 69,34 C69,26 64,22 55,22 Z" fill="#1F1E1B"/></svg>')
        g = (f'<path d="M86,22 C70,2 30,2 14,22" fill="none" stroke="{OR if top_on else "#D7D2CB"}" stroke-width="{4 if top_on else 2.5}" stroke-linecap="round"/>'
             f'<path d="M14,48 C30,68 70,68 86,48" fill="none" stroke="{BL if bot_on else "#D7D2CB"}" stroke-width="{4 if bot_on else 2.5}" stroke-linecap="round"/>'
             + (f'<path d="M20,14 L12,24 L24,25 z" fill="{OR}"/>' if top_on else '') + (f'<path d="M80,56 L88,46 L76,45 z" fill="{BL}"/>' if bot_on else '')
             + '<circle cx="12" cy="35" r="9" fill="#fff" stroke="#1F1E1B" stroke-width="2"/><rect x="78" y="26" width="18" height="18" rx="3" fill="#fff" stroke="#1F1E1B" stroke-width="2"/>')
        return f'<svg viewBox="0 0 100 70" style="width:74px;height:52px;display:block;flex:0 0 74px">{g}</svg>'
    cols = [('open', 'Opening', '#5F5D50', '#F1EDE7', 'Music already acts on us',
             [('Prediction', 'four notes name a song'), ('Pleasure', 'dopamine and natural painkillers'), ('Medicine', 'nobody knows the active ingredient')]),
            ('read', 'Part 1 · Read', '#5F5D50', '#F1EDE7', 'The brain can be read',
             [('Electrodes', 'a song played back'), ('fMRI and EEG', 'the gist and the timing'), ('Wristband', 'the heart, all day')]),
            ('model', 'Part 2 · Model', '#5F5D50', '#F1EDE7', 'The brain guesses ahead',
             [('Pleasure', 'peaks in the learning zone'), ('Memory', 'the last few notes'), ('Transfer', 'learned on Bach, works on pop')]),
            ('write', 'Part 3 · Write', '#5F5D50', '#F1EDE7', 'Music becomes the dial',
             [('One dial', 'comfort, learning, panic'), ('EEG as judge', 'real Bach, 96%'), ('Next', 'a loop that learns')])]
    out = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;flex:0 0 720px">'
    for k, (mode, name, col, tint, head, rows) in enumerate(cols):
        out += (f'<div class="fragment" data-fragment-index="{k + 1}" style="flex:1;background:#fff;border:1.5px solid #E4E0D9;border-radius:10px;overflow:hidden;text-align:left;font-family:et-book,Georgia,serif;box-shadow:0 4px 14px rgba(0,0,0,.05)">'
                f'<div style="background:{tint};padding:10px 14px;display:flex;align-items:center;gap:10px">{mini(mode)}'
                f'<div><div style="font:600 13px Fira Sans,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:{col}">{name}</div>'
                f'<div style="font-size:21px;font-weight:600;color:#1F1E1B;line-height:1.2;margin-top:2px">{head}</div></div></div>'
                '<div style="padding:6px 14px 10px">'
                + ''.join(f'<div style="display:flex;flex-direction:column;padding:5px 0;{"border-top:1px solid #EFEBE5;" if i else ""}">'
                          f'<span style="font:600 13px Fira Sans,sans-serif;color:{col}">{k_}</span><span style="font-size:18px;color:#1F1E1B;line-height:1.25">{v_}</span></div>'
                          for i, (k_, v_) in enumerate(rows))
                + '</div></div>')
    return out + '</div>'
S.append(sec(5, 'Read the brain, model its guesses, write the music',
    '<div style="display:flex;gap:60px;align-items:center;justify-content:center;margin:0 20px">' + _recap()
    + '<div style="flex:0 0 300px;display:flex;flex-direction:column;align-items:center">'
      + open(os.path.join(DECK, 'figs', 'qr_talks.svg')).read().split('?>', 1)[-1].replace('width="162" height="162"', 'width="300" height="300" viewBox="0 0 162 162" role="img" aria-label="QR code to zhiqian.ai/talks"', 1)
      + '<a href="https://zhiqian.ai/talks" style="display:block;margin-top:6px;font:400 46px et-book,Georgia,serif;color:#1F1E1B;text-decoration:none;white-space:nowrap">zhiqian.ai/talks</a>'
      + '</div></div>',
    '',
    'Four parts, one card each, click by click. Opening: four notes were enough to name a song, the brain predicts, pleasure runs on dopamine and the brain\'s own painkillers, the same wires medicine pulls, but trials cannot say which part of the music works. Read: music can be read from the brain and the body, a song played back from electrodes, fMRI for the gist, EEG for timing, a wristband for the heart. Model: the listening brain predicts the next few notes, pleasure peaks in the learning zone, it uses only the last few notes, and a readout learned on Bach predicts the EEG of strangers hearing pop. Write: the music itself becomes the dial, one setting moves a tune between comfort, learning and panic, EEG can tell real Bach from a model, and the next step is a loop that learns what to change. Leave the QR up for questions.'))



# ---------- slides from the music medicine research (2026-12-01) ----------
def _forest():
    from math import erf, sqrt
    pct = lambda d: round(50 * (1 + erf(d / 2)))
    rows = [('hurts less after surgery', 0.77, True), ('feels less anxious', 0.68, False), ('hurts less, music only under anesthesia', 0.41, True), ('needs fewer painkillers', 0.37, False), ('goes home sooner', 0.0, False)]
    x0, W = 400, 500
    X = lambda p: x0 + (p - 50) / 30 * W
    g = ''
    for p in (60, 70, 80):
        g += f'<line x1="{X(p):.0f}" y1="34" x2="{X(p):.0f}" y2="330" stroke="#D7D2CB" stroke-width="1.5" stroke-dasharray="4 4"/>' + T(X(p), 24, f'{p} in 100', 17, MUT, 'middle')
    g += f'<line x1="{x0}" y1="34" x2="{x0}" y2="330" stroke="#1F1E1B" stroke-width="1.5"/>' + T(x0, 24, '50, coin flip', 17, INK, 'middle', 600) + T(x0 - 62, 24, 'The one with music...', 18, ACC, 'end', 600)
    for k, (lab, d, hl) in enumerate(rows):
        y = 70 + k * 58; p = pct(d)
        g += T(x0 - 14, y + 7, lab, 21, INK if hl else MUT, 'end', 600 if hl else 400)
        if d > 0:
            g += f'<rect x="{x0}" y="{y - 14}" width="{X(p) - x0:.0f}" height="28" fill="{ACC if hl else SLATE}" rx="2"/>' + T(X(p) + 10, y + 7, f'{p} in 100', 20, INK, 'start', 600)
        else:
            g += T(x0 + 10, y + 7, 'no difference', 19, MUT, 'start')
    g += T(x0 + W / 2 - 60, 358, 'Pick one patient with music and one without. How often does the one with music come out better?', 16, MUT, 'middle')
    return svgfig(940, 370, g, 900).replace('viewBox="0 0 940 370"', 'viewBox="-30 0 970 370"', 1)
S.append(sec(1, 'Music lowers pain after surgery, even when the patient is asleep',
    '<div style="display:flex;gap:16px;align-items:center">' + img('photo_hospital_headphones.jpg', 220, 'Hospital ward around 1926, patients on headphones').replace('max-height:340px', 'height:330px') + '<div style="flex:1">' + _forest() + '</div>'
    + '<div style="flex:0 0 250px;display:flex;flex-direction:column;gap:10px">' + ''.join(
        f'<div style="background:#F4F1EC;border-radius:4px;padding:8px 12px;text-align:left;font-family:et-book,Georgia,serif"><div style="font-size:26px;font-weight:600;color:#C45200">{b_}</div><div style="font-size:16px;color:#1F1E1B;line-height:1.3">{d_}</div></div>'
        for b_, d_ in [('2 reviews', '73 and 92 trials, the larger with 7,385 patients'), ('10 points less pain', 'and 21 less anxiety on a 0 to 100 scale, in the larger review')]) + '</div></div>'
    + '<p style="font-family:et-book,Georgia,serif;font-size:15px;color:#5F5D50;margin:2px 0 0 4px;text-align:left">Hospital radio on headphones, Berlin, about 1926</p>'
    + keybox('Yet in both meta analyses, ' + kw('which music') + ' was played barely mattered.', None, '.2em'),
    ref(a('Hole et al., Lancet 2015', 'https://doi.org/10.1016/S0140-6736(15)60169-6') + ': 73 RCTs, music reduces postoperative pain, anxiety and analgesic use', a('Kühlmann et al., Br J Surg 2018', 'https://doi.org/10.1002/bjs.10853') + ': 92 RCTs, 7,385 patients, effect holds under general anesthesia'),
    'The strongest evidence in all of music medicine. How to read the bars: pick one patient who had music and one who did not, at random. How often does the one with music hurt less, feel less anxious, need fewer painkillers? 50 in 100 is a coin flip, no effect. This is the common language effect size, computed from each standardized mean difference. Pain after surgery, effect size 0.77, becomes 71 in 100, anxiety 0.68 becomes 68, pain with music under general anesthesia 0.41 becomes 61, painkiller use 0.37 becomes 60. Days in hospital: no difference. The first four come from Hole 2015 except the anesthesia bar, which is from Kühlmann 2018. Right column: Kühlmann pooled 92 trials and 7,385 patients and translated the effect into 10 mm less pain and 21 mm less anxiety on a 100 mm visual analog scale, and Hole found patient satisfaction up by 1.09 standard deviations. Hole and colleagues, Lancet 2015, 73 randomized trials: music lowers pain after surgery, standardized mean difference minus 0.77, anxiety minus 0.68, painkiller use minus 0.37, and patients were more satisfied, but days in hospital did not change. Kuhlmann 2018, 92 trials and 7,385 patients: the effect on pain holds even under general anesthesia, minus 0.41, when the patient cannot consciously listen. Then the catch, on the box: neither meta analysis found that the choice of music, or its timing, mattered. So we do not know what the active ingredient is. Effect sizes are in standard deviation units, a dash means no confidence interval shown here. The photo: patients on hospital radio headphones in Berlin around 1926, music for patients is a century old. Photo: unknown photographer, DGPT collection, Wikimedia Commons, CC BY-SA 4.0.'))
def _pairs():
    rows = [('Tinnitus', 'notched music', 'Tinnitus quieter', '8 vs 8 people, 12 months, PNAS 2010', '100 people, double blind, 2016'),
            ('Autism', 'music therapy', 'Communication up, d = 0.34', '+4.8 points, 51 children, 2018', 'difference 0.06, 364 children, JAMA 2017'),
            ('Epilepsy', 'a Mozart sonata', 'Fewer spikes in 79%', '23 of 29 EEG recordings, 1998', '8 studies, 207 people, 2023'),
            ('Dementia', 'music therapy', 'Agitation down, d = 0.50', '42 residents, 6 weeks, 2013', '1,021 residents, 6 countries, 2025')]
    cell = lambda head, sub, col, bg: (f'<div style="background:{bg};border-left:6px solid {col};border-radius:4px;padding:8px 14px;text-align:left">'
                                       f'<div style="font-size:23px;font-weight:600;color:{col}">{head}</div><div style="font-size:17px;color:#5F5D50">{sub}</div></div>')
    h = ('<div style="display:grid;grid-template-columns:230px 1fr 40px 1fr;gap:10px 12px;align-items:center;margin:6px 60px 0;font-family:et-book,Georgia,serif">'
         '<div></div><div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#C45200;text-transform:uppercase;text-align:left">the famous small trial</div><div></div>'
         '<div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#5F5D50;text-transform:uppercase;text-align:left">the larger trial</div>')
    for k, (c, what, res, n1, n2) in enumerate(rows):
        h += (f'<div style="text-align:right"><div style="font-size:24px;font-weight:600;color:#1F1E1B">{c}</div><div style="font-size:17px;color:#5F5D50">{what}</div></div>'
              + cell(res, n1, '#C45200', '#FDEFE3')
              + f'<div class="fragment" data-fragment-index="{k + 1}" style="font-size:30px;color:#5F5D50;text-align:center">&#8594;</div>'
              + f'<div class="fragment" data-fragment-index="{k + 1}">' + cell('No effect on depression' if c == 'Dementia' else 'No effect', n2, '#4A5560', '#EEF0F2') + '</div>')
    return h + '</div>'
S.append(sec(1, 'Famous small trials of music did not hold up in larger ones',
    _pairs() + keybox('Big trials test music therapy as a whole. Nobody controls ' + kw('what in the music') + ' does the work.', None, '.9em'),
    ref(a('Okamoto 2010', 'https://doi.org/10.1073/pnas.0911268107') + ' vs ' + a('Stein 2016', 'https://doi.org/10.1186/s12883-016-0558-7'), a('Sharda 2018', 'https://doi.org/10.1038/s41398-018-0287-3') + ' vs ' + a('TIME-A, JAMA 2017', 'https://doi.org/10.1001/jama.2017.9478'), a('Hughes 1998', 'https://doi.org/10.1177/155005949802900301') + ' vs ' + a('Oberleiter 2023', 'https://doi.org/10.1038/s41598-023-30206-w'), a('Ridder 2013', 'https://doi.org/10.1080/13607863.2013.790926') + ' vs ' + a('MIDDEL 2025', 'https://doi.org/10.1016/j.lanhl.2025.100783')),
    'Four conditions, one pattern. Effect sizes: d is the difference in standard deviations, 0.2 small, 0.5 medium. Autism, Sharda 2018: CCC-2 communication composite, music group plus 3.6 points, control minus 1.2, difference 4.8, d 0.34, 15 of 26 improved against 5 of 24. Dementia, Ridder 2013: agitation disruptiveness minus 6.77, effect size 0.50. Tinnitus, Okamoto 2010: the abstract gives no size, only a significant drop in loudness after 12 months. Stein 2016: primary outcomes null, only a small secondary drop in rated loudness, about 8 points on 0 to 100, d 0.27. Tinnitus: music with the tinnitus band notched out lowered loudness and auditory cortex activity in 8 versus 8 people, Okamoto 2010 in PNAS, then a 100 person double blind trial found no effect on the main outcome. Autism: positive small trials, Sharda 2018 had 51 children, then TIME-A in JAMA, 364 children in 9 countries, difference 0.06, p 0.88. Epilepsy: the Mozart sonata K448 cut epileptic discharges in 23 of 29 recordings in Hughes 1998, the first formal meta analysis in 2023, 8 studies and 207 people, found no significant effect. Dementia: Ridder 2013, 42 people, agitation down, then MIDDEL with 1,021 residents, no change. The x axis is the number of people, log scale. The 29 for Hughes counts recordings, not people.'))
def _registry():
    yrs = [(2014, 58), (2016, 75), (2018, 153), (2020, 132), (2022, 236), (2023, 272), (2024, 290), (2025, 335)]
    g = ''
    for k, (y_, n_) in enumerate(yrs):
        x = 40 + k * 70; h = n_ / 335 * 230
        g += f'<rect x="{x}" y="{280 - h:.0f}" width="46" height="{h:.0f}" fill="{SLATE}"/>' + T(x + 23, 272 - h, str(n_), 16, INK, 'middle') + T(x + 23, 304, str(y_), 16, MUT, 'middle')
    g += T(40, 340, 'music intervention studies registered, by start year', 17, MUT)
    return svgfig(600, 360, g, 600)
_ing = [('Tempo, 72 beats per minute', 'Walking pace'), ('Predictability, order 2 melody', 'Easy to follow'),
        ('Surprise, 1 unexpected note per phrase', 'Pleasure peak'), ('Timbre, piano and voice', 'Familiar sound'), ('Loudness, 60 dB', 'Comfort')]
def _fsec(head, body):
    return (f'<div style="border-top:1px solid #111;margin:3px 0 2px"></div><div style="font-size:13.5px;line-height:1.35">'
            f'<b style="font-size:15px">{head}</b> {body}</div>')
_sq = '<span style="font-size:10px;vertical-align:1px">&#9632;</span> '
_label = ('<div style="width:470px;background:#fff;border:2px solid #111;padding:6px 10px 8px;font-family:Helvetica,Arial,sans-serif;color:#111;text-align:left">'
          '<div style="font-size:30px;font-weight:800;letter-spacing:-.02em;line-height:1.05">Music Facts</div>'
          '<div style="border-top:6px solid #111;margin:3px 0 2px"></div>'
          '<div style="display:flex;justify-content:space-between;font-size:15px;font-weight:700;line-height:1.3"><span>Active ingredients <span style="font-weight:400">(in each 20 minute session)</span></span><span>Purpose</span></div>'
          + ''.join(f'<div style="display:flex;font-size:13.5px;line-height:1.45{";background:#FDE3CF;color:#A84600;font-weight:700;margin:0 -10px;padding:0 10px" if a_.startswith(("Predictability", "Surprise")) else ""}"><span style="white-space:nowrap">{a_}</span><span style="flex:1;border-bottom:1.5px dotted currentColor;margin:0 4px 5px"></span><span style="white-space:nowrap">{b_}</span></div>' for a_, b_ in _ing)
          + '<div style="font-size:13px;font-style:italic;color:#A84600;margin-top:2px">the key pair: what the brain can predict, plus a little change</div>'
          + '<div style="border-top:3px solid #111;margin:4px 0 2px"></div><div style="font-size:13.5px;line-height:1.35"><b style="font-size:15px">Uses</b> one listener, one goal, such as ' + _sq + 'walking ' + _sq + 'mood ' + _sq + 'sleep</div>'
          + _fsec('Warnings', 'Stop use and ask a music therapist if ' + _sq + 'the music causes distress ' + _sq + 'a song brings back painful memories')
          + _fsec('Directions', _sq + 'listen 20 minutes a day ' + _sq + 'adjust each ingredient weekly from the listener&#39;s brain and heart response')
          + _fsec('Other information', _sq + 'record EEG and heart rate at every session')
          + _fsec('Inactive ingredients', 'lyrics, reverb, album art')
          + '</div>')
_bottle = ('<svg viewBox="0 0 120 170" width="104" height="148" style="display:block">'
           '<rect x="22" y="4" width="76" height="26" rx="4" fill="#F76902"/><rect x="28" y="30" width="64" height="12" fill="#C45200"/>'
           '<rect x="10" y="42" width="100" height="122" rx="14" fill="#fff" stroke="#111" stroke-width="4"/>'
           '<rect x="20" y="66" width="80" height="70" rx="3" fill="#FDEFE3"/>'
           '<ellipse cx="52" cy="118" rx="12" ry="9" fill="#111" transform="rotate(-20 52 118)"/><rect x="61" y="76" width="5" height="42" fill="#111"/>'
           '<path d="M66,76 C76,81 84,84 79,98 C79,90 74,87 66,87 Z" fill="#111"/></svg>')
_facts = ('<div class="fragment" data-fragment-index="1" style="position:absolute;right:36px;top:112px;z-index:6;display:flex;align-items:flex-start;gap:14px">'
          '<div style="display:flex;flex-direction:column;align-items:center;margin-top:30px;background:#fff;border-radius:8px;padding:12px 12px 10px;box-shadow:0 10px 30px rgba(0,0,0,.18)">' + _bottle
          + '<div style="font-family:et-book,Georgia,serif;font-size:16px;font-style:italic;color:#C45200;margin-top:6px;text-align:center">imagined,<br>the goal</div></div>'
          + '<div style="box-shadow:0 10px 30px rgba(0,0,0,.18)">' + _label + '</div></div>')
S.append(sec(1, 'Trials grew sixfold, but few define the music or record the brain',
    '<div style="display:flex;gap:26px;align-items:center;justify-content:center">' + _registry()
    + '<div style="width:330px">' + card('record EEG or HRV', '264 of 2,624', 'about 10% mention a brain or heart signal', w=300)
    + '<p style="font-family:et-book,Georgia,serif;font-size:18px;color:#5F5D50;line-height:1.35;margin:10px 8px 0;text-align:left">Only 236, about 9%, even mention a tempo. Of 1,541 completed, about 8% posted results.</p></div></div>'
    + keybox('Music works. Nobody knows the ' + kw('active ingredient') + '. Almost nobody records the brain.', None, '.3em') + _facts,
    ref('ClinicalTrials.gov API, intervention = music, 2026-12-01: counts of studies whose record mentions EEG or HRV, or tempo, bpm or beats per minute, upper bounds'),
    'Click at the end: an imagined drug facts label for music, what this work aims for. Point at the two orange rows: predictability and surprise, what the brain can predict plus a little change, the same thing the pleasure and wires slides were about. Every ingredient is a setting a generator can hold, each with a dose and a purpose, adjusted from the listener\'s brain and heart response. It is a goal, not a product. The point is not that there are few trials or few successes, research fails often anyway. It is that the trials cannot add up: the music is not defined as a variable, and almost none measure the brain or body, so nobody can tell which part of the music did the work or for whom. The posted results count is weak evidence, since posting is mostly not required for behavioral trials, so say it only in passing: of 1,541 completed studies, 120, about 8 percent, posted results (registry query December 1, 2026). Our own count from the ClinicalTrials.gov registry, December 1, 2026. Studies with music as an intervention, by start year: 58 in 2014, 335 in 2025, about six times more. Of 2,621 in total, only 132 have posted results, about one in twenty. Only 264, about one in ten, mention EEG or heart rate variability. These are upper bounds, because music as a control or background also matches the query. The box is the conclusion of this part: music works, nobody knows the active ingredient, almost nobody records the brain. That is the opening for this room.'))
def _ladder():
    steps = [('Brain scan', ['dopamine peaks', 'at the best part'], '2011', False), ('Brain scan', ['chills go with', 'the opioid system'], '2025', False),
             ('Dopamine pill', ['same songs,', 'more pleasure'], '27 people, 2019', True),
             ('Magnet on the head', ['wake the forehead:', 'more pleasure'], '2018', True), ('Opioid blocker', ['same songs,', 'less emotion'], '2017', True)]
    XS = {0: 10, 1: 208, 2: 430, 3: 628, 4: 826}
    y = 150
    def box(k, h_, d_, w_, stroke, sw, fill):
        x = XS[k]
        return (f'<rect x="{x}" y="{y}" width="188" height="130" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
                + T(x + 94, y + 32, h_, 20, INK, 'middle', 600) + T(x + 94, y + 62, d_[0], 17, MUT, 'middle') + T(x + 94, y + 84, d_[1], 17, MUT, 'middle') + T(x + 94, y + 114, w_, 16, MUT, 'middle'))
    g = (T(203, 132, 'Seen in brain scans', 17, MUT, 'middle', 700) + f'<line x1="10" y1="140" x2="396" y2="140" stroke="#B9B4AA" stroke-width="2"/>'
         + T(717, 132, 'Turned up or down on purpose', 17, ACC, 'middle', 700) + f'<line x1="430" y1="140" x2="1014" y2="140" stroke="{ACC}" stroke-width="2"/>')
    for k, (h_, d_, w_, causal) in enumerate(steps):
        g += box(k, h_, d_, w_, ACC if causal else 'none', 2.5, TINT)
    for k, (h_, d_, w_, causal) in enumerate(steps):
        x = XS[k]
        g += (f'<g class="fragment {"fade-in-then-out" if k < 5 else "fade-in"}" data-fragment-index="{k + 1}">'
              + box(k, h_, d_, w_, ACC, 5, '#FDEFE3')
              + f'<line x1="{x + 94}" y1="{y + 133}" x2="{x + 94}" y2="392" stroke="{ACC}" stroke-width="4"/>'
              + f'<path d="M{x + 82},384 L{x + 94},398 L{x + 106},384 z" fill="{ACC}"/></g>')
    return f'<svg viewBox="0 110 1024 290" style="width:900px;max-width:100%;height:auto;display:block;margin:0 auto">{g}</svg>'
_det = [('Brain scan, 2011', ['Favorite music in a scanner', 'Dopamine, the reward chemical, rose before the best part', '!Dopamine peaked at the best part itself'], 'pet_scanner.jpg'),
        ('Brain scan, 2025', ['Music people love, in a scanner', 'Opioids: the brain&#39;s own feel good and pain relief chemicals', '!More chills, stronger opioid signal'], 'pet_brain.jpg'),
        ('Dopamine pill, 2019', ['27 people, same songs, three visits', '!Dopamine up: the same music felt better, paid more', '!Dopamine down: less pleasure, paid less'], 'pills_drug.jpg'),
        ('Magnet on the head, 2018', ['Painless pulses over the left forehead, which steers the reward system', '!Excite it: music more pleasurable, paid more', '!Quiet it: less pleasure, paid less'], 'tms_coil.jpg'),
        ('Opioid blocker, 2017', ['A pill that blocks the brain&#39;s own opioids', '!Same songs: weaker emotional response', 'Happy and sad music alike'], 'naltrexone.jpg')]
_detail = '<div style="position:relative;height:214px;margin:2px 60px 0">' + ''.join(
    f'<div class="fragment {"fade-in-then-out" if k < 5 else "fade-in"}" data-fragment-index="{k + 1}" style="position:absolute;inset:0;display:flex;gap:16px;background:#FDEFE3;border-top:5px solid #F76902;border-radius:3px;padding:10px 14px;text-align:left">'
    + (f'<img src="figs/{im}" alt="" style="width:300px;height:190px;object-fit:cover;border-radius:3px;flex:0 0 300px;margin:0">' if os.path.exists(os.path.join(DECK, 'figs', im)) else '') +
    f'<div><div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#C45200;text-transform:uppercase">{h}</div>'
    + '<ul style="margin:6px 0 0;padding:0;list-style:none">' + ''.join(f'<li style="font-family:et-book,Georgia,serif;font-size:21px;line-height:1.35;color:{"#C45200" if x.startswith("!") else "#1F1E1B"};font-weight:{600 if x.startswith("!") else 400};padding-left:18px;position:relative"><span style="position:absolute;left:0;top:11px;width:7px;height:7px;border-radius:50%;background:#F76902"></span>{x.lstrip("!")}</li>' for x in d) + '</ul></div></div>' for k, (h, d, im) in enumerate(_det)) + '</div>'
_medrows = [('Dopamine', 'Parkinson&#39;s lacks dopamine. Its main drug, levodopa, is the pill in box 3.', 'walking to a beat'),
            ('Opioids', 'Morphine after surgery acts on the receptors the box 2 scan tracked.', 'less pain after surgery')]
_medpanel = ('<div class="fragment" data-fragment-index="6" style="position:absolute;inset:0;background:#F4F1EC;border-top:5px solid #5F5D50;border-radius:3px;padding:10px 16px;text-align:left;font-family:et-book,Georgia,serif">'
    '<div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#5F5D50;text-transform:uppercase">Medicine already pulls the same wires</div>'
    + ''.join(f'<div style="display:grid;grid-template-columns:120px 1fr 250px;gap:14px;align-items:center;margin-top:12px">'
              f'<div style="font-size:24px;font-weight:600;color:#C45200">{w}</div><div style="font-size:21px;color:#1F1E1B;line-height:1.3">{m}</div>'
              f'<div style="font-size:19px;color:#5F5D50;border-left:3px solid #D7D2CB;padding-left:12px;line-height:1.3">next: {t}</div></div>' for w, m, t in _medrows)
    + '<div style="font-size:17px;color:#5F5D50;margin-top:12px">Same wires. Whether music heals through them is still an open question.</div></div>')
_detail = _detail[:-len('</div>')] + _medpanel + '</div>'
S.append(sec(0, 'Musical pleasure has a volume knob, and we know three of its wires',
    _ladder() + _detail + keybox('Music reaches the wires medicine pulls. The open question is ' + kw('which part of the music') + ' does it.', 7, '.4em'),
    ref(a('Salimpoor 2011', 'https://doi.org/10.1038/nn.2726'), a('Ferreri 2019', 'https://doi.org/10.1073/pnas.1811878116') + ': dopamine drugs move musical pleasure both ways', a('Mas-Herrero 2018', 'https://doi.org/10.1038/s41562-017-0241-z'), a('Mallik 2017', 'https://doi.org/10.1038/srep41952'), a('Putkinen 2025', 'https://doi.org/10.1007/s00259-025-07232-z')),
    'Say it plainly: dopamine (DOE puh meen) is the reward chemical, opioids are the brain\'s own feel good and pain relief chemicals. The three causal boxes are not drug plus music adding up: the same songs feel better or worse depending on how much of the chemical the brain has, so these chemicals carry musical pleasure. Click through the five steps, each click shows what was done. Salimpoor 2011: PET shows dopamine released at the emotional peak of music. Ferreri 2019, PNAS, 27 people, double blind, three sessions: levodopa raised pleasure and how much people would pay for music, risperidone lowered both. Mas-Herrero 2018: magnetic stimulation of left prefrontal cortex turned pleasure, skin conductance and willingness to pay up or down against sham. Mallik 2017: the opioid blocker naltrexone dulled emotional responses to music. Putkinen 2025: the first PET of mu opioid receptors during pleasurable music, binding tracked the number of chills (do not say music releases opioids, the direction needs the full paper). Every step read out with skin conductance or heart rate, signals this room records every day. Last click, the bridge to medicine: Parkinson\'s disease is a loss of dopamine cells, and its first line drug, levodopa, is the very pill that raised musical pleasure in Ferreri 2019, coming up, patients walk faster to a steady beat. Morphine and other opioid painkillers act on the mu opioid receptors, the receptors Putkinen tracked during music, coming up, music lowers pain after surgery. Be honest: same systems, but whether music helps patients through them is not proven. Then the box: music reaches these wires, the question is which part of the music does it, the active ingredient on the label ahead. Photos in the detail cards: PET scanner as before. Levodopa tablets: Sue Snell, Wellcome Collection, CC BY 4.0. TMS session: Adindva1, via Wikimedia Commons, CC BY-SA 4.0. Naltrexone: Mahamaya1, via Wikimedia Commons, CC BY-SA 3.0. PET brain slice: National Cancer Institute, public domain, a glucose PET shown for illustration, not the opioid tracer of the 2025 study.'))
def _bodybars():
    from math import erf, sqrt
    pct = lambda d: round(50 * (1 + erf(d / sqrt(2))))
    x0, W = 190, 360
    X = lambda p: x0 + (p - 50) / 30 * W
    g = ''
    for p_ in (60, 70, 80):
        g += f'<line x1="{X(p_):.0f}" y1="40" x2="{X(p_):.0f}" y2="330" stroke="#D7D2CB" stroke-width="1.5" stroke-dasharray="4 4"/>' + T(X(p_), 30, f'{p_}%', 16, MUT, 'middle')
    g += f'<line x1="{x0}" y1="40" x2="{x0}" y2="330" stroke="#1F1E1B" stroke-width="1.5"/>' + T(x0, 30, '50%', 16, INK, 'middle', 600)
    def bar(y, lab, d, col, bold):
        p_ = pct(d)
        return (T(x0 - 12, y + 7, lab, 20, INK if bold else MUT, 'end', 600 if bold else 400)
                + f'<rect x="{x0}" y="{y - 15}" width="{X(p_) - x0:.0f}" height="30" rx="2" fill="{col}"/>' + T(X(p_) + 10, y + 7, f'{p_}%', 19, INK, 'start', 600 if bold else 400))
    g += T(0, 72, 'How it feels', 15, MUT, 'start', 600) + bar(100, 'Felt stress', 0.55, '#ACA39A', False)
    g += T(0, 160, 'The body', 15, ACC, 'start', 600)
    g += bar(190, 'Heart rate', 0.46, ACC, True) + bar(240, 'Hormones', 0.35, SLATE, False) + bar(290, 'Blood pressure', 0.34, SLATE, False)
    g += T(x0 + W / 2, 362, 'average listener calmer than this share of people without music', 15, MUT, 'middle')
    return svgfig(600, 372, g, 580)
S.append(sec(2, 'The body reads music too, and heart rate shows it best',
    two(_bodybars(), line('The brain drives the body: heart rate is the brain\'s answer to music, read at the wrist.', 21, '#C45200', 0)
        + line('Faster tempo raises breathing, blood pressure and heart rate.', 21, INK, 12)
        + line('In a 2 minute silence, all three drop below the starting level.', 21, INK, 12)
        + '<div style="display:flex;gap:16px;align-items:center;margin-top:14px"><img src="figs/photo_wearable.jpg" alt="A heart rate band on a wrist" style="height:280px;width:200px;object-fit:cover;border-radius:4px;margin:0">'
        + '<p style="font-family:et-book,Georgia,serif;font-size:21px;color:#5F5D50;line-height:1.35;margin:0;text-align:left">A wristband records it, all day, outside the lab.</p></div>', lw=600),
    ref(a('de Witte et al., Health Psychol Rev 2020', 'https://doi.org/10.1080/17437199.2019.1627897') + ': 104 RCTs, music lowers body and felt stress', a('Bernardi et al., Heart 2006', 'https://doi.org/10.1136/hrt.2005.064600') + ': tempo drives heart rate, silence drops it below baseline'),
    'Read is not only electrodes on the brain. The brain drives the body: heart rate, skin and stress hormones are set by the autonomic nervous system, which the brain controls, so a heart rate strap reads the brain\'s answer to music, coarsely, at the wrist. The bars turn each effect size into the share of people without music that the average listener beat, 50 percent means no effect: felt stress 0.55 becomes 71 percent, heart rate 0.46 becomes 68, hormones 0.35 becomes 64, blood pressure 0.34 becomes 63. Felt stress is a questionnaire, so it sits apart, among body signals heart rate shows it best. de Witte and colleagues 2020 pooled 104 randomized trials and 9,617 people: music lowers stress, and the largest body signal is heart rate, effect size 0.46, blood pressure 0.34, hormones 0.35, felt stress 0.55. Bernardi 2006, 12 musicians and 12 controls: faster music raises breathing, blood pressure and heart rate, and a 2 minute silence drops them below the starting level. The most relaxing moment was the silence. A wristband reads this. Photo: PamD, Wikimedia Commons, CC BY-SA 4.0.'))
_cols = ['Heart', 'Skin conductance', 'Brain (EEG)']
_price = [['about $250 to $800', 'none', 'about $250 to $500'],
          ['strap about $100, ECG patch a few $1,000', 'about $1,000 to $3,000, often by quote', 'about $5,000 to $40,000'],
          ['about $10,000 to $20,000, shared with skin', 'about $10,000 to $20,000 system', 'about $50,000 to $150,000 or more']]
_tiers = [('Everyday', ['smartwatch: heart rate, less reliable beat to beat when moving', 'rarely on consumer devices', 'headband (Muse): 4 electrodes, forehead and ears']),
          ('Research wearable', ['chest strap ECG (Polar H10) or ECG patch (Bittium Faros): every beat', 'wristband (Empatica EmbracePlus) or finger sensor (Shimmer3 GSR+)', 'around the ear (cEEGrid), wireless caps (LiveAmp, Smartfones): 8 to 64 channels']),
          ('Lab', ['multi lead ECG', 'finger electrodes on a lab amplifier (BIOPAC)', '64 to 256 channels (BioSemi, EGI), shielded room'])]
_dg = ('<div style="display:grid;grid-template-columns:170px repeat(3,1fr);gap:8px;margin:6px 30px 0;font-family:et-book,Georgia,serif;text-align:left">'
       + '<div></div>' + ''.join(f'<div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#C45200;text-transform:uppercase;padding:0 12px">{c}</div>' for c in _cols)
       + ''.join(f'<div class="fragment" data-fragment-index="{k}" style="font-size:21px;font-weight:600;color:#1F1E1B;align-self:center;text-align:right;padding-right:6px">{t}</div>'
                 + ''.join(f'<div class="fragment" data-fragment-index="{k}" style="background:{"#FDEFE3" if t == "Research wearable" else "#F4F1EC"};border-radius:4px;padding:10px 12px;font-size:18px;line-height:1.3;color:#1F1E1B">{c}<div style="font-size:15px;color:#C45200;margin-top:3px">{pr}</div></div>' for c, pr in zip(cells, _price[k]))
                 for k, (t, cells) in enumerate(_tiers))
       + '</div>')
S.append(sec(2, 'Research grade devices: cleaner signals, worn outside the lab',
    _dg + '<div class="fragment" data-fragment-index="2" style="display:flex;gap:10px;justify-content:center;margin:12px 30px 0">' + ''.join(
        f'<figure style="margin:0;width:170px"><img src="figs/{f_}" alt="{c_}" style="width:170px;height:84px;object-fit:cover;border-radius:4px;display:block;margin:0">'
        f'<figcaption style="font-family:et-book,Georgia,serif;font-size:15px;color:#5F5D50;text-align:center;margin-top:3px">{c_}</figcaption></figure>'
        for f_, c_ in [('photo_wearable.jpg', 'wristband'), ('chest_strap.jpg', 'chest strap ECG'), ('eeg_headband.jpg', 'EEG headband'), ('eeg_cap.jpg', 'EEG cap'), ('eeg_highdensity.jpg', 'lab EEG')]
        if os.path.exists(os.path.join(DECK, 'figs', f_))) + '</div>'
    + keybox('For music note by note: ' + kw('EEG') + '. For a daily dose: a ' + kw('chest strap') + ' or a research wristband.', 3, '.3em'),
    ref('Device names are examples, not endorsements. Prices: rough US list prices, quotes vary, check before buying', a('Debener et al., Sci Rep 2015', 'https://doi.org/10.1038/srep16743') + ': EEG from printed electrodes around the ear, recorded on a smartphone'),
    'Three tiers for the three signals this talk uses. Everyday: a smartwatch reads heart rate well at rest, beat to beat timing is less reliable when the wrist moves, skin conductance is rare, and consumer EEG headbands such as Muse have four electrodes on the forehead and behind the ears. Research wearables, the middle row and the sweet spot for music medicine: a chest strap ECG such as the Polar H10 or an ECG patch such as Bittium Faros gives every heartbeat, a research wristband such as Empatica EmbracePlus or a Shimmer3 finger sensor gives skin conductance, and for EEG there are printed electrodes around the ear, cEEGrid, and wireless caps such as Brain Products LiveAmp or mBrainTrain Smartfones with 8 to 64 channels. Lab: 64 to 256 channel systems such as BioSemi or EGI in a shielded room. Click by click, one tier at a time. The point: to follow music note by note we need EEG, to dose music every day a chest strap or wristband is enough. Names are examples, not endorsements, check current models before the talk. Photos: wristband, PamD, Wikimedia Commons, CC BY-SA 4.0. Chest strap, Vi..Cult..., retouched by Palosirkka, via Wikimedia Commons, CC BY-SA 3.0. EEG cap as on the EEG loop slide. Lab EEG, Flexagoon, via Wikimedia Commons, CC0. Prices in orange are rough US list prices from memory of vendor pages, not from papers, verify before the talk: a smartwatch 250 to 800 dollars, Muse 250 to 500, a Polar chest strap about 100, a clinical ECG patch a few thousand, a research wristband or Shimmer sensor 1,000 to 3,000 and often sold by quote or subscription, a mobile EEG system 5,000 to 40,000 depending on channels, a lab physiology system such as BIOPAC 10,000 to 20,000, and a 64 to 256 channel lab EEG 50,000 to 150,000 or more. The order of magnitude is the message: a heart signal costs about a hundred dollars, good EEG costs a car.'))
# ---------- slide 23: pleasure map with four switchable examples (his design 2026-12-02) ----------
_PZC = {'e': INK, 'u': '#5B7F95', 's': '#DA291C', 'h': ACC}
_PZL = {'e': 'expected', 'u': 'unclear key', 's': 'surprise', 'h': 'back home'}
def _n(sp):
    """'Ab4' -> (letter, acc, octave)"""
    L = sp[0]; acc = sp[1] if sp[1] in 'b#' else ''; o = int(sp[len(L) + len(acc):]); return L, acc, o
_PZ = [
    (1, 'Sure, then surprised: a thrill', 'learning zone', True, 'pleasure_sure_surprise.mp3',
     'Six plain chords. What comes next? Everyone hears C. Then reveal.',
     [('C', 'C3 C4 E4 G4', 'e'), ('F', 'F3 C4 F4 A4', 'e'), ('G', 'G2 B3 D4 G4', 'e'), ('C', 'C3 C4 E4 G4', 'e'), ('F', 'F3 C4 F4 A4', 'e'), ('G7', 'G2 B3 D4 F4 G4', 'e'), ('A♭', 'Ab2 C4 Eb4 Ab4', 's')]),
    (2, 'Not sure, then home: relief', 'learning zone', True, 'pleasure_lost_sure.mp3',
     'Five chords with no clear key. Then G7 to C, and you are home.',
     [('E♭°7', 'Eb3 A3 C4 Eb4 Gb4', 'u'), ('C+', 'C3 C4 E4 G#4', 'u'), ('F♯°', 'F#3 C4 Eb4 F#4', 'u'), ('D♭+', 'Db3 Db4 F4 A4', 'u'), ('E♭+', 'Eb3 B3 Eb4 G4', 'u'), ('G7', 'G2 B3 D4 F4 G4', 'h'), ('C', 'C3 C4 E4 G4', 'h')]),
    (3, 'Sure, and as expected: bored', 'comfort zone', False, 'pleasure_sure_expected.mp3',
     'Seven plain chords, ending on C as expected. Nothing new.',
     [('C', 'C3 C4 E4 G4', 'e'), ('F', 'F3 C4 F4 A4', 'e'), ('G', 'G2 B3 D4 G4', 'e'), ('C', 'C3 C4 E4 G4', 'e'), ('F', 'F3 C4 F4 A4', 'e'), ('G7', 'G2 B3 D4 F4 G4', 'e'), ('C', 'C3 C4 E4 G4', 'e')]),
    (4, 'Not sure, then strange again: lost', 'panic zone', False, 'pleasure_lost_surprise.mp3',
     'No clear key, and the ending is as strange as the rest.',
     [('E♭°7', 'Eb3 A3 C4 Eb4 Gb4', 'u'), ('C+', 'C3 C4 E4 G#4', 'u'), ('F♯°', 'F#3 C4 Eb4 F#4', 'u'), ('D♭+', 'Db3 Db4 F4 A4', 'u'), ('E♭+', 'Eb3 B3 Eb4 G4', 'u'), ('D', 'D3 D4 F#4 A4', 's'), ('cluster', 'B2 Bb3 E4 F4', 's')])]
def _score(chords, hide_last=False):
    W, colw, x0 = 700, 88, 72
    tb, bb = 96, 176           # bottom line of treble and bass staff
    g = f'<rect class="pzcur" x="-200" y="20" width="{colw}" height="176" rx="6" fill="#FDEFE3"/>'
    for y0 in (tb, bb):
        for i in range(5): g += f'<line x1="20" y1="{y0 - i * 10}" x2="{x0 + colw * len(chords)}" y2="{y0 - i * 10}" stroke="#8A8577" stroke-width="1"/>'
    g += f'<line x1="20" y1="{tb - 40}" x2="20" y2="{bb}" stroke="#8A8577" stroke-width="1.5"/>'
    g += f'<text x="24" y="{tb - 4}" font-size="50" font-family="FreeSerif,Apple Symbols,Noto Music,serif" fill="#1F1E1B">\U0001D11E</text>'
    g += f'<text x="24" y="{bb - 12}" font-size="40" font-family="FreeSerif,Apple Symbols,Noto Music,serif" fill="#1F1E1B">\U0001D122</text>'
    LI = 'CDEFGAB'
    for k, (sym, notes, kind) in enumerate(chords):
        cx = x0 + colw * k + colw / 2; col = _PZC[kind]
        last = hide_last and k == len(chords) - 1
        g += f'<line x1="{x0 + colw * (k + 1)}" y1="{tb - 40}" x2="{x0 + colw * (k + 1)}" y2="{bb}" stroke="#8A8577" stroke-width="1"/>'
        if last: g += f'<text class="pzq" x="{cx}" y="{tb + 20}" font-size="54" fill="#8A8577" text-anchor="middle" font-family="et-book,Georgia,serif">?</text><g class="pzhide" style="opacity:0;transition:opacity .4s">'
        g += T(cx, 44, sym, 20, col, 'middle', 700)
        prev = None; accn = 0
        for sp in notes.split():
            L, acc, o = _n(sp); midi = 12 * (o + 1) + [0, 2, 4, 5, 7, 9, 11][LI.index(L)] + (1 if acc == '#' else -1 if acc == 'b' else 0)
            step = o * 7 + LI.index(L)
            if midi >= 60: y = tb - (step - 30) * 5
            else: y = bb - (step - 18) * 5
            dx = 12 if (prev is not None and step - prev == 1 and midi >= 60) == True else 0
            if prev is not None and step - prev == 1: dx = 12
            prev = step
            if midi >= 60 and step <= 28: g += f'<line x1="{cx - 13}" y1="{tb + 10}" x2="{cx + 13}" y2="{tb + 10}" stroke="#8A8577"/>'
            g += f'<ellipse cx="{cx + dx}" cy="{y}" rx="7.5" ry="5.4" fill="none" stroke="{col}" stroke-width="2.6" transform="rotate(-18 {cx + dx} {y})"/>'
            if acc:
                g += f'<text x="{cx - 14 - 9 * (accn % 2)}" y="{y + 6}" font-size="17" fill="{col}" text-anchor="end" font-family="FreeSerif,Apple Symbols,serif">{"♭" if acc == "b" else "♯"}</text>'; accn += 1
        if last: g += '</g>'
    return f'<svg class="pzscore" viewBox="0 0 {x0 + colw * len(chords) + 10} 200" style="width:100%;height:auto;display:block" data-colw="{colw}" data-x0="{x0}">{g}</svg>'
def _pzcol(v):
    lo, mid, hi = (0x2F, 0x5F, 0x8A), (0xF2, 0xEE, 0xE6), (0xF7, 0x69, 0x02)
    a_, b_, t = (lo, mid, v / 0.5) if v < 0.5 else (mid, hi, (v - 0.5) / 0.5)
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * t) for x, y in zip(a_, b_))
def _pzgrid():
    BL, OR = '#2F5F8A', '#F76902'
    def cell(k, word, zone, hot):
        c = OR if hot else BL
        return (f'<div class="pzk{" on" if k == 1 else ""}" data-k="{k}" style="cursor:pointer;background:{"#FDE3CF" if hot else "#DCE6EF"};border-radius:8px;padding:12px 10px;text-align:center;border:3px solid transparent">'
                f'<div style="font:700 30px et-book,Georgia,serif;color:{c};line-height:1">{k}</div>'
                f'<div style="font:600 21px et-book,Georgia,serif;color:#1F1E1B;margin-top:4px">{word}</div>'
                f'<div style="font:600 12.5px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:{c};margin-top:3px">{zone}</div></div>')
    hd = 'font:600 14px Fira Sans,sans-serif;letter-spacing:.03em;color:#5F5D50;text-align:center;line-height:1.25'
    return ('<div style="display:grid;grid-template-columns:118px 1fr 1fr;grid-template-rows:auto 1fr 1fr;gap:10px;font-family:et-book,Georgia,serif">'
            f'<div style="{hd};align-self:end;text-align:right;color:#1F1E1B">before the chord<br>how sure were you?</div>'
            f'<div style="{hd};align-self:end">it came<br>as expected</div><div style="{hd};align-self:end">it<br>surprised you</div>'
            f'<div style="{hd};align-self:center;text-align:right">sure</div>' + cell(3, 'Bored', 'comfort zone', False) + cell(1, 'A thrill', 'learning zone', True)
            + f'<div style="{hd};align-self:center;text-align:right">not sure</div>' + cell(2, 'Relief', 'learning zone', True) + cell(4, 'Lost', 'panic zone', False)
            + '</div>'
            '<div style="display:flex;align-items:center;justify-content:center;gap:8px;margin-top:12px;font:600 14px Fira Sans,sans-serif">'
            '<span style="color:#2F5F8A">liked less</span><span style="width:120px;height:12px;border-radius:6px;background:linear-gradient(90deg,#2F5F8A,#F2EEE6,#F76902)"></span><span style="color:#F76902">liked more</span></div>')
def _pzpanel(k, title_, zone, hot, audio, desc, chords):
    kinds = []
    for _, _, kd in chords:
        if kd not in kinds: kinds.append(kd)
    leg = ''.join(f'<span style="display:inline-flex;align-items:center;gap:5px;margin-right:14px"><span style="width:12px;height:12px;border-radius:50%;border:2.6px solid {_PZC[kd]};display:inline-block"></span>{_PZL[kd]}</span>' for kd in kinds)
    return (f'<div class="pzpanel" data-k="{k}" style="display:{"block" if k == 1 else "none"}">'
            f'<div style="display:flex;align-items:baseline;gap:12px"><span style="font:700 26px et-book,Georgia,serif;color:{ACC if hot else MUT}">{k}</span>'
            f'<span style="font:400 26px et-book,Georgia,serif;color:{INK}">{title_}</span></div>'
            f'<div style="font:600 14px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:{ACC if hot else MUT};margin:2px 0 4px 26px">{zone} · {"liked most" if hot else "liked less"}</div>'
            + _score(chords, hide_last=(k == 1))
            + f'<div style="display:flex;align-items:center;gap:16px;margin-top:4px">'
            + (btn('play six, then guess', 'pleasure_setup.mp3', 'pz1a').replace('class="playclip"', f'class="playclip" data-pzn="{len(chords) - 1}"').replace('min-width:200px', 'min-width:0;padding:0 12px;white-space:nowrap')
               + btn('reveal', audio, 'pz1').replace('class="playclip"', f'class="playclip" data-pzn="{len(chords)}" data-pzreveal="1"').replace('min-width:200px', 'min-width:0;padding:0 12px')
               if k == 1 else btn('play', audio, f'pz{k}').replace('class="playclip"', f'class="playclip" data-pzn="{len(chords)}"'))
            + f'<div style="font-family:et-book,Georgia,serif;font-size:19px;color:{INK};text-align:left;line-height:1.3">{desc}</div></div>'
            f'<div style="font-family:Fira Sans,sans-serif;font-size:13px;color:{MUT};margin-top:6px;text-align:left">{leg}</div></div>')
S.append(sec(3, 'We like music most when it plays with our guesses',
    '<div style="display:flex;gap:30px;align-items:flex-start;margin:6px 20px 0">'
    + '<div style="flex:0 0 400px">' + _pzgrid() + '</div>'
    + '<div style="flex:1;text-align:left">' + ''.join(_pzpanel(*p) for p in _PZ) + '</div></div>'
    + line('Why? We are built to learn. Most human synapses form after birth, and 8 month olds look longest at events neither too simple nor too complex.', 19, INK, 10).replace('text-align:left', 'text-align:center'),
    ref(a('Cheung et al., Current Biology 2019', 'https://doi.org/10.1016/j.cub.2019.09.067') + ': 80,000 pop chords, pleasure from uncertainty (how sure) and surprise',
        a('Kidd et al., PLoS ONE 2012', 'https://doi.org/10.1371/journal.pone.0036399') + ': infants watch the middle',
        a('Liu et al., Genome Res 2012', 'https://doi.org/10.1101/gr.127324.111') + ': human synapses peak years later'),
    'Start with the game: play six, stop, ask the room what comes next, everyone hums C, then reveal, A flat major. Then name the two questions: before the chord, how sure were you, after it, how surprised were you. Cheung calls them uncertainty and surprise, keep the jargon for questions. The grid is a simplified version of their map, liked more in orange, liked less in blue. How to drive it: click a cell in the grid, the right side switches to that example, then press play, the shaded column follows the chord being played. Colors in the score: black chords are expected, blue gray chords hide the key, red is the surprise, orange is the return home. '
    'The grid: Two dark corners, the learning zone: 1, sure then surprised, a clear C major progression where the ear expects C after G7 and gets A flat major. 2, lost then home, diminished and augmented chords that hide the key, then a plain G7 to C. Two light corners: 3, the comfort zone, the same clear progression ending plainly on C, nothing new. 4, the panic zone, no clear key and an ending just as strange. All four synthesized for the talk on the paper\'s principle, not the paper\'s stimuli. '
    'The zone names are an analogy everyone knows, comfort, learning, panic, not the paper\'s terms. The research version of the same shape is Berlyne\'s inverted U for complexity in art and music, 1971. '
    'Why the dark corners? The brain predicts the next sound all the time, learned from a lifetime of listening, the ERAN on slide 4 is the trace of a broken prediction, and Meyer argued in 1956 that musical emotion comes from expectations delayed, met or broken. The gap between prediction and outcome drives the dopamine reward system: dopamine is released at peak moments of music (Salimpoor 2011), and drugs that raise or lower dopamine raise or lower musical pleasure (Ferreri 2019). A surprise when you were sure is a large but sensible prediction error, a clear chord when you were lost removes the uncertainty. Fully predictable teaches nothing, fully random cannot be learned. '
    'Bottom line evidence: the human brain is built for a long learning period, synaptic gene expression in prefrontal cortex peaks under 1 year in chimpanzees and macaques but around 5 years in humans (Liu 2012). And 7 to 8 month old infants look away from sequences that are too simple or too complex and keep watching the intermediate ones (Kidd 2012, the Goldilocks effect). If asked about animals: other primates are not finished at birth, their synapses also form around birth, just much earlier and faster than ours. Be honest: Cheung shows that uncertainty times surprise predicts pleasure, the learning account is an interpretation, not settled.'))
import json as _json
_ODE = _json.load(open(os.path.join(DECK, 'figs', 'ode.json')))
_NN = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B']
def _odechips(key):
    base = _ODE['comfort']; out = ''; t0 = 0
    for i, (m, d) in enumerate(_ODE[key]):
        odd = key == 'learning' and m != base[i][0]
        col = '#DA291C' if odd else ('#5B7F95' if key == 'panic' else '#1F1E1B')
        bg = '#FDE3DF' if odd else ('#DCE6EF' if key == 'panic' else '#F1EDE7')
        out += (f'<span class="odec" data-t0="{t0}" data-t1="{t0 + d}" style="display:inline-block;width:{int(12 + 7 * d)}px;transition:box-shadow .08s,transform .08s;padding:2px 0;margin:0 1px;border-radius:3px;background:{bg};'
                f'font:600 12.5px et-book,Georgia,serif;color:{col};text-align:center">{_NN[m % 12]}</span>')
        t0 += d
        if i == 14: out += '<span style="display:inline-block;width:8px"></span>'
    return out
def _dial():
    import math
    g = '<circle cx="110" cy="110" r="92" fill="#fff" stroke="#D7D2CB" stroke-width="2"/>'
    zones = [(-120, 'comfort', '#2F5F8A'), (0, 'learning', '#F76902'), (120, 'panic', '#2F5F8A')]
    for ang, lab, col in zones:
        a = math.radians(ang - 90); x, y = 110 + 70 * math.cos(a), 110 + 70 * math.sin(a); lx, ly = 110 + 118 * math.cos(a), 110 + 118 * math.sin(a)
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{col}"/>' + T(lx, ly + 6, lab, 17, col, 'middle', 700)
    g += ('<g class="dialptr" style="transform-origin:110px 110px;transform:rotate(-120deg);transition:transform .6s cubic-bezier(.3,1.4,.5,1)">'
          '<line x1="110" y1="110" x2="110" y2="52" stroke="#1F1E1B" stroke-width="7" stroke-linecap="round"/></g>'
          '<circle cx="110" cy="110" r="16" fill="#1F1E1B"/>')
    return f'<svg viewBox="-30 -30 280 270" style="width:280px;height:auto;display:block">{g}</svg>'
def _oderow(key, k, ang, tag, col, audio):
    b = btn('play', audio, f'ode{k}').replace('class="playclip"', f'class="playclip" data-dial="{ang}"').replace('min-width:200px;height:40px', 'min-width:84px;height:34px;padding:0 12px')
    return (f'<div style="display:flex;align-items:center;gap:12px;margin:8px 0">'
            f'<div style="flex:0 0 150px;text-align:left;font:600 13px Fira Sans,sans-serif;letter-spacing:.03em;text-transform:uppercase;color:{col};line-height:1.3">{tag}</div>'
            f'{b}<div class="oderow" style="flex:1;text-align:left;line-height:1;white-space:nowrap">{_odechips(key)}</div></div>')
S.append(sec(4, 'One dial moves the same tune between the zones',
    '<div style="display:flex;gap:26px;align-items:center;margin:4px 20px 0">'
    + '<div style="flex:0 0 280px">' + _dial() + '</div>'
    + '<div style="flex:1">'
    + line('Ode to Joy, three settings of one dial: how many notes break the pattern.', 19, MUT, 0)
    + _oderow('comfort', 1, -120, 'none<br>comfort zone', '#2F5F8A', 'ode_comfort.mp3')
    + _oderow('learning', 2, 0, 'one per phrase<br>learning zone', '#F76902', 'ode_learning.mp3')
    + _oderow('panic', 3, 120, 'every note<br>panic zone', '#2F5F8A', 'ode_panic.mp3')
    + line('Same rhythm in all three. Red: the note that breaks the pattern.', 16, MUT, 6)
    + '</div></div>'
    + keybox('Writing music for a brain: pick a place on the map, then check the brain went there.', None, '.8em'),
    ref('Melodies synthesized for this talk. Zones as on the pleasure slide, after ' + a('Cheung et al., Current Biology 2019', 'https://doi.org/10.1016/j.cub.2019.09.067')),
    'Back to the grid from the Model part, now as something we can set. One tune everyone knows, Ode to Joy, one dial: how many notes break the pattern. Play the first, comfort zone, nothing new. Play the second, learning zone, one note per phrase breaks the pattern, B flat at the end of the first phrase, A flat at the end of the second, the same move as the chord game. Play the third, panic zone, every pitch random, same rhythm. The dial on the left turns with each play. This is the shape of a stimulus set with one parameter, the thing the music trials never had. A generator can hold this dial, and the brain can tell us where the music actually landed. Backups below: the earlier F&uuml;r Elise version, MusicGen hitting a requested tempo within 2 beats per minute, and MusicGen playing melodies we feed it, if someone asks whether a generator can turn such dials.'))
def _fusion():
    import random, math, json as _json
    random.seed(5)
    BL, GR = '#2F5F8A', '#4F7F52'
    g = T(20, 18, 'a map of melodies', 15, MUT, 'start', 700)
    def cloud(cx, cy, col, n=26, r=46):
        out = ''
        for _ in range(n):
            a_ = random.uniform(0, 2 * math.pi); d = r * math.sqrt(random.random())
            out += f'<circle cx="{cx + d * math.cos(a_):.0f}" cy="{cy + d * math.sin(a_) * 0.8:.0f}" r="5" fill="{col}" opacity=".75"/>'
        return out
    J, F = (110, 200), (470, 200)
    # training as gradient descent on (dJ - dF)^2 + lam (dJ + dF): equal distances, both shrinking
    P = [450.0, 72.0]; lam, lr = 60, 0.012; tr = []
    for it in range(601):
        dJ, dF = math.dist(P, J), math.dist(P, F)
        tr.append((P[0], P[1], (dJ - dF) ** 2 + lam * (dJ + dF)))
        uJ = ((P[0] - J[0]) / dJ, (P[1] - J[1]) / dJ); uF = ((P[0] - F[0]) / dF, (P[1] - F[1]) / dF)
        gr = [2 * (dJ - dF) * (uJ[i] - uF[i]) + lam * (uJ[i] + uF[i]) for i in range(2)]
        P = [P[i] - lr * gr[i] for i in range(2)]
    fr = tr[::10]
    L0, L1 = fr[0][2], fr[-1][2]
    # loss chart geometry
    CX0, CX1, CY0, CY1 = 70, 560, 312, 392
    lp = [(CX0 + (CX1 - CX0) * k / (len(fr) - 1), CY1 - (CY1 - CY0) * math.log1p(L - L1) / math.log1p(L0 - L1)) for k, (_, _, L) in enumerate(fr)]
    x0, y0 = fr[0][0], fr[0][1]
    g += cloud(*J, BL) + cloud(*F, GR)
    g += '<g class="fragment fgwrap" data-fragment-index="1">'
    g += f'<polyline id="fgtrail" points="{x0:.0f},{y0:.0f}" fill="none" stroke="{ACC}" stroke-width="2" opacity=".45"/>'
    for k, C in enumerate((J, F)):
        g += f'<line id="fgl{k}" x1="{C[0]}" y1="{C[1]}" x2="{x0:.0f}" y2="{y0:.0f}" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="7 5"/>'
        g += f'<text id="fgd{k}" x="{(C[0] + x0) / 2:.0f}" y="{(C[1] + y0) / 2 - 8:.0f}" font-size="20" fill="{ACC}" text-anchor="middle" font-weight="700" font-family="et-book,Georgia,serif">d</text>'
    random.seed(9)
    g += (f'<g id="fgcloud" transform="translate({x0:.0f},{y0:.0f})">' + cloud(0, 0, ACC, 18, 30)
          + f'<text id="fgt" x="0" y="-38" font-size="18" fill="{ACC}" text-anchor="middle" font-weight="700" font-family="et-book,Georgia,serif">FusionGAN, t = 0</text></g>')
    g += f'<text id="fgend" x="290" y="262" font-size="15" fill="{ACC}" text-anchor="middle" font-weight="600" font-family="et-book,Georgia,serif" opacity="0">equally far from both, and close to both</text>'
    # loss chart
    g += f'<line x1="{CX0}" y1="{CY0 - 6}" x2="{CX0}" y2="{CY1}" stroke="#8A8577" stroke-width="1.5"/><line x1="{CX0}" y1="{CY1}" x2="{CX1}" y2="{CY1}" stroke="#8A8577" stroke-width="1.5"/>'
    g += T(CX0 - 8, CY0 + 8, 'loss', 15, MUT, 'end', 700) + T(CX0 - 8, CY0 + 26, '(log)', 12, MUT, 'end') + T((CX0 + CX1) / 2, CY1 + 20, 'training step t', 14, MUT, 'middle')
    g += T(CX0, CY1 + 20, '0', 14, MUT, 'middle') + T(CX1, CY1 + 20, '600', 14, MUT, 'middle')
    g += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in lp)}" fill="none" stroke="#D7D2CB" stroke-width="2"/>'
    g += f'<polyline id="fgloss" points="{lp[0][0]:.1f},{lp[0][1]:.1f}" fill="none" stroke="{ACC}" stroke-width="3"/>'
    g += f'<circle id="fgdot" cx="{lp[0][0]:.1f}" cy="{lp[0][1]:.1f}" r="6" fill="{ACC}"/>'
    g += T(CX1, CY0 + 2, 'loss = (d to jazz minus d to folk)&#178; + &#955; (d to jazz + d to folk)', 14, MUT, 'end')
    g += '</g>'
    data = _json.dumps({'J': J, 'F': F, 'p': [[round(x, 1), round(y, 1)] for x, y, _ in fr], 'l': [[round(x, 1), round(y, 1)] for x, y in lp]})
    return f'<svg class="fgmap" data-fg=\'{data}\' viewBox="0 0 580 440" style="width:580px;height:auto;display:block">{g}</svg>'
def _fusionzones():
    rows = [('copy one parent', 'familiar, nothing new', 'comfort zone', '#2F5F8A', '#DCE6EF'),
            ('fuse two parents', 'familiar parts, new as a whole', 'learning zone', '#F76902', '#FDE3CF'),
            ('random notes', 'new, nothing familiar', 'panic zone', '#2F5F8A', '#DCE6EF')]
    out = ('<div class="fragment" data-fragment-index="2" style="display:flex;flex-direction:column;gap:12px;flex:0 0 360px;margin-top:0">'
           '<div style="font:600 21px et-book,Georgia,serif;color:#C45200;text-align:left;line-height:1.3">The best music: something we can predict, plus a little change.</div>')
    for i, (h, d, z, c, bg) in enumerate(rows):
        out += (f'<div style="background:{bg};border-radius:8px;padding:10px 14px;text-align:left;{"border:3px solid #1F1E1B;" if i == 1 else "border:3px solid transparent;"}">'
                f'<div style="font:600 13px Fira Sans,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:{c}">{z}</div>'
                f'<div style="font:600 21px et-book,Georgia,serif;color:#1F1E1B;margin-top:2px">{h}</div>'
                f'<div style="font:17px et-book,Georgia,serif;color:#5F5D50">{d}</div></div>')
    return out + '</div>'
S.append(sec(4, 'Our first generator aimed at the learning zone: fuse two styles',
    '<div style="display:flex;gap:40px;align-items:flex-start;justify-content:center;margin-top:-10px"><div style="position:relative;width:580px;height:462px"><div style="position:absolute;left:0;top:36px">' + _fusion() + '</div>' + ''.join(f'<div{fr} style="position:absolute;left:{x}px;top:{y}px;width:196px;background:#fff;border:2px solid {c};border-radius:6px;padding:3px 6px 5px;box-sizing:border-box"><div style="font:600 13px Fira Sans,sans-serif;color:{c};margin-bottom:2px;text-align:left">{lab}</div><iframe data-src="{u}" width="180" height="20" scrolling="no" frameborder="no" allow="autoplay" style="border:0;display:block" title="{lab}"></iframe></div>' for lab, x, y, fr, c, u in [('jazz', 12, 280, '', '#2F5F8A', 'https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/chen-zhiqian/jazz&amp;color=%23f76902&amp;auto_play=false&amp;hide_related=true&amp;show_comments=false&amp;show_user=false&amp;show_reposts=false&amp;show_teaser=false&amp;visual=false'), ('FusionGAN', 192, 0, ' class="fragment" data-fragment-index="1"', '#F76902', 'https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/chen-zhiqian/fusion&amp;color=%23f76902&amp;auto_play=false&amp;hide_related=true&amp;show_comments=false&amp;show_user=false&amp;show_reposts=false&amp;show_teaser=false&amp;visual=false'), ('folk', 372, 280, '', '#4F7F52', 'https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/chen-zhiqian/folk&amp;color=%23f76902&amp;auto_play=false&amp;hide_related=true&amp;show_comments=false&amp;show_user=false&amp;show_reposts=false&amp;show_teaser=false&amp;visual=false')]) + '</div>' + _fusionzones() + '</div>'
    + keybox('Listeners heard it as a fusion a little more often than a plain GAN: a small margin, a first step.', 3, '0'),
    ref(a('Chen, Wu, Lu, Lerch, Lu, ICDM 2017', 'https://ieeexplore.ieee.org/document/8215561') + ': FusionGAN, learning to fuse music genres with generative adversarial dual learning'),
    'Our own earlier generator, and the reason I care about the learning zone. New musical styles are usually fusions: two parents, one combination nobody had made. FusionGAN, ICDM 2017, takes jazz melodies and folk melodies, each a cloud on this map. Click: watch it train, it loops. The label shows the training step t, and the loss curve below falls as it moves. The fusion starts at a random place, t = 0. The loss keeps its distance to the two parents equal, and pulls both distances down, so the cloud first slides onto the line of equal distance, then walks down it, and stops in the middle. The distance is a Wasserstein distance, and the model has three generator and judge pairs, one per parent and one for the fusion, trained together by dual learning. Click: say the rule first, the best music is something we can predict plus a little change, then the callback, that is the learning zone in generator terms. Copying one parent is the comfort zone, random notes are the panic zone, a fusion has familiar parts and is new as a whole. Play the three short clips on the map, jazz and folk under their clouds, the FusionGAN player appears with its cloud, they stream from SoundCloud so the room needs internet, about 10 to 14 seconds each. Click: say it honestly, listeners heard it as a fusion slightly more often than a plain GAN, a small margin. The map is a schematic, not the paper data.'))
def _gait():
    X = lambda v, x0, mx: x0 + v / mx * 230
    g = T(10, 24, "Parkinson's, 15 patients, 3 weeks", 16, INK, 'start', 700) + T(10, 44, 'change in walking speed', 13, MUT, 'start')
    rows = [('music with a beat', 25, ACC), ('self paced training', 7, '#B9B4AA'), ('no training', -7, '#B9B4AA')]
    for i, (lab, v, col) in enumerate(rows):
        y = 62 + i * 40; x0 = 200
        w = abs(v) / 30 * 200
        g += T(x0 - 10 - (w if v < 0 else 0), y + 20, lab, 15, INK if i == 0 else MUT, 'end', 600 if i == 0 else 400)
        g += f'<rect x="{x0 if v >= 0 else x0 - w:.0f}" y="{y}" width="{w:.0f}" height="28" rx="3" fill="{col}"/>' + T((x0 + w + 8) if v >= 0 else (x0 + 8), y + 20, f'{v:+d}%', 17, INK, 'start', 700 if i == 0 else 400)
    g += f'<line x1="200" y1="56" x2="200" y2="180" stroke="#1F1E1B"/>'
    g += T(10, 228, 'Stroke, 20 patients, 6 weeks', 16, INK, 'start', 700) + T(10, 248, 'change in walking speed', 13, MUT, 'start')
    for i, (lab, v, col) in enumerate([('music with a beat', 164, ACC), ('standard therapy', 107, '#B9B4AA')]):
        y = 266 + i * 40; x0 = 200; w = v / 180 * 260
        g += T(x0 - 10, y + 20, lab, 15, INK if i == 0 else MUT, 'end', 600 if i == 0 else 400) + f'<rect x="{x0}" y="{y}" width="{w:.0f}" height="28" rx="3" fill="{col}"/>' + T(x0 + w + 8, y + 20, f'+{v}%', 17, INK, 'start', 700 if i == 0 else 400)
    g += f'<line x1="200" y1="260" x2="200" y2="340" stroke="#1F1E1B"/>'
    return f'<svg viewBox="0 0 520 350" style="width:520px;height:auto;display:block">{g}</svg>'
_beat = ('<div style="display:flex;align-items:center;gap:14px;margin-top:6px">'
         + btn('a metronome at 72 beats per minute', 'metronome_72bpm.mp3', 'met').replace('class="playclip"', 'class="playclip" data-beat="72"')
         + '<span class="beatdot" style="width:26px;height:26px;border-radius:50%;background:#F76902;opacity:.2;transition:opacity .08s,transform .08s;display:inline-block"></span></div>')
S.append(sec(4, 'A steady beat in music made patients walk faster, and it lasted',
    '<div style="display:flex;gap:34px;align-items:flex-start;justify-content:center;margin-top:6px">'
    + '<div style="display:flex;flex-direction:column;gap:10px">' + '<div style="display:flex;gap:10px">' + img('gait_rehab.jpg', 190, 'Gait training') + img('metronome.jpg', 120, 'A mechanical metronome') + '</div>' + _beat + '</div>'
    + _gait() + '</div>'
    + '<div style="display:flex;gap:16px;justify-content:center;margin-top:10px">'
    + '<div class="fragment" data-fragment-index="1" style="background:#FDE3CF;border-radius:8px;padding:8px 16px;font:19px et-book,Georgia,serif"><b>It lasted:</b> tape off, they kept the pace within 2%</div>'
    + '<div class="fragment" data-fragment-index="2" style="background:#F4F1EC;border-radius:8px;padding:8px 16px;font:19px et-book,Georgia,serif"><b>Today:</b> an FDA cleared stroke device</div></div>',
    ref(a('Thaut et al., Mov Disord 1996', 'https://doi.org/10.1002/mds.870110213') + ': rhythmic cues in music improve Parkinsonian gait', a('Thaut et al., J Neurol Sci 1997', 'https://doi.org/10.1016/s0022-510x(97)00146-9') + ': same in stroke'),
    'The exception to the last slide, and the hint for the whole talk: the one place where music became an approved medicine, it is one defined parameter, the beat. Play the metronome, the dot pulses with it. Thaut 1996: 15 people with Parkinson disease trained at home for 3 weeks with a metronome embedded in music, walking speed rose 25 percent, against 7 with self paced training and minus 7 without training, and after the tape stopped they reproduced the last tempo within 2 percent. Thaut 1997, stroke, 20 patients: speed up 164 percent against 107 with standard therapy. That line led to MedRhythms: the stroke device is FDA cleared with a Medicare code, the Parkinson version was reported as a Class II listing in 2025 (news report, not checked in the FDA database). Play the metronome.'))
S.append(sec(4, 'Close the loop on EEG, then switch the loop off as the control',
    svgfig(1000, 250,
        # his note Dec 2: spell out what is on and what is off
        T(20, 22, 'Li et al. 2025, people with insomnia, falling asleep to music', 16, MUT, 'start', 600)
        + T(20, 92, 'Loop on', 19, ACC, 'start', 700) + T(20, 114, 'the treatment', 14, MUT)
        + f'<rect x="150" y="50" width="200" height="80" rx="6" fill="{TINT}"/>' + T(250, 84, 'EEG while falling asleep', 17, INK, 'middle') + T(250, 108, 'alpha to theta ratio', 15, MUT, 'middle')
        + f'<path d="M352,90 L410,90" stroke="{SLATE}" stroke-width="3" marker-end="url(#ah)"/>'
        + f'<circle cx="455" cy="90" r="40" fill="#fff" stroke="{ACC}" stroke-width="3"/><line x1="455" y1="90" x2="478" y2="67" stroke="{ACC}" stroke-width="3"/>' + T(455, 150, 'sets tempo and volume', 15, INK, 'middle')
        + f'<path d="M500,90 L558,90" stroke="{SLATE}" stroke-width="3" marker-end="url(#ah)"/>'
        + f'<rect x="562" y="50" width="210" height="80" rx="6" fill="{TINT}"/>' + T(667, 84, 'AI restyled music', 17, INK, 'middle') + T(667, 108, 'follows the brain', 15, MUT, 'middle')
        + f'<path d="M667,130 C667,172 250,172 250,135" fill="none" stroke="{SLATE}" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ah)"/>'
        + T(20, 214, 'Loop off', 19, SLATE, 'start', 700) + T(20, 236, 'the control', 14, MUT)
        + T(150, 222, 'The same music, but tempo and volume stay fixed. The EEG is not used.', 17, INK)
        + T(800, 70, 'Loop on did better:', 17, ACC, 'start', 700) + T(800, 96, 'insomnia score', 16, INK) + T(800, 118, 'sleep quality', 16, INK) + T(800, 140, 'time to fall asleep', 16, INK)
        + T(800, 172, 'Same music in both,', 14, MUT) + T(800, 190, 'so the gain comes from', 14, MUT) + T(800, 208, 'the loop itself.', 14, MUT), 980)
    + row(ptile('eeg_cap.jpg', 'An EEG cap', w=230, h=150), card('Marketing claims', '7x, 4x', 'focus and mood claims from music apps, no independent controlled data found', w=330, dim=True),
          card('Controlled evidence', '3 products', 'rhythm for walking, sound for tinnitus, one EEG loop for sleep', w=330), top=10)
    + keybox('Every loop so far uses a ' + kw('hand written rule') + '. None learns what to change.', None, '.3em'),
    ref(a('Li et al., Sleep Medicine 2025', 'https://doi.org/10.1016/j.sleep.2025.106693') + ': EEG neurofeedback adapts AI music and improves insomnia against the same music without feedback'),
    'The best controlled closed loop study we found. Li and colleagues, Sleep Medicine 2025: EEG alpha to theta ratio sets the tempo and volume of AI style transferred music during sleep onset, and the control is the same music with the loop switched off, so the loop itself is tested. Insomnia severity, sleep quality and time to fall asleep improved. The abstract does not give the sample size, call it promising, not settled. Below: apps claim 7 times more focus or 4 times better mood, marketing with no independent controlled data we could find. Every published loop uses a hand written rule from signal to music. None learns which parameter to change, and that is the Write problem.'))
_wb = """<section data-ch="3" class="wbslide">
  <h2>Inside a music generator: one shared whiteboard</h2>
  <div class="wb3d" id="wb3d"><canvas></canvas><div class="wblabels"></div></div>
  <div class="wbsteps">
    <div class="st0"><b>The idea</b>Each token is a row of numbers on one shared whiteboard. In MusicGen a token is 20 ms of audio, in a symbolic model it is one note.</div>
    <div class="fragment" data-fragment-index="1"><b>1 &middot; Whiteboard</b>The residual stream, copied forward block to block. What is on it: the <i>activations</i>.</div>
    <div class="fragment" data-fragment-index="2"><b>2 &middot; Attention</b>Moves information between notes. The last E reads the E, D&#9839; alternation.</div>
    <div class="fragment" data-fragment-index="3"><b>3 &middot; MLP</b>A lookup table on each row: this pattern, so B comes next. Its fixed numbers: the <i>weights</i>.</div>
    <div class="fragment" data-fragment-index="4"><b>4 &middot; Next note</b>The last row is read out: B, as in F&uuml;r Elise. Real models repeat this block dozens of times.</div>
  </div>
  <div class="ref"><a href="https://arxiv.org/abs/2306.05284" target="_blank" rel="noopener">Copet et al., NeurIPS 2023</a>: MusicGen, one Transformer over audio tokens<span class="rsep" aria-hidden="true"></span>Elhage et al. 2021: the residual stream view<span class="rsep" aria-hidden="true"></span>3D style after Bycroft, bbycroft.net/llm</div>
  <aside class="notes">The same picture I use for language models, with notes instead of words. Five tokens, the opening of F&uuml;r Elise: E, D sharp, E, D sharp, E. Each token is a row of numbers on one shared whiteboard, the residual stream. Click: the whiteboard is copied forward and every block writes a correction onto it. Click: attention moves information between tokens, the last E looks back at the alternation. Click: the MLP is a lookup table applied to each row, this pattern means B is next. Click: the last row is read out as a probability over the next note, B wins. In MusicGen a token is not a note but 20 ms of audio, four integers from EnCodec, 50 steps per second, and one Transformer predicts the next tokens from a text prompt. Notes, keys and styles are not in the design, anything like them inside must have been learned. That is why we can ask what it learned, and whether the brain agrees. Old MusicGen pipeline slide is the backup below.</aside>
</section>"""

# ---------- co-adaptive closed loop, animated (his request 2026-12-02) ----------
def _loopfig(mode='write'):
    BL = '#2F5F8A'
    top_on = mode in ('model', 'write'); bot_on = mode in ('read', 'write')
    g = ('<defs><marker id="lpa' + mode + '" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8A8577"/></marker>'
         '<filter id="lpsh' + mode + '" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="4" stdDeviation="6" flood-opacity=".12"/></filter></defs>')
    top = 'M 880,120 C 760,10 440,10 330,120'
    bot = 'M 330,330 C 440,440 760,440 880,330'
    tid, bid = 'lpt' + mode, 'lpb' + mode
    g += (f'<g opacity="{1 if top_on else 0.16}"><path id="{tid}" d="{top}" fill="none" stroke="#F7C9A6" stroke-width="10" stroke-linecap="round"/>'
          f'<path d="{top}" fill="none" stroke="{ACC}" stroke-width="2" stroke-dasharray="6 8" marker-end="url(#lpa{mode})"/></g>')
    g += (f'<g opacity="{1 if bot_on else 0.16}"><path id="{bid}" d="{bot}" fill="none" stroke="#BFD0DE" stroke-width="10" stroke-linecap="round"/>'
          f'<path d="{bot}" fill="none" stroke="{BL}" stroke-width="2" stroke-dasharray="6 8" marker-end="url(#lpa{mode})"/></g>')
    if mode == 'map': top_on = bot_on = True
    toplab = {'map': 'music, written for one listener: Write', 'read': 'music', 'model': 'music, and a guess of how the brain will answer', 'write': 'music, one phrase at a time'}[mode]
    botlab = {'map': 'the brain&#39;s response, decoded: Read', 'read': 'the brain&#39;s response, decoded back into music', 'model': 'EEG', 'write': 'brain response, read from EEG'}[mode]
    g += T(605, 84, toplab, 19, ACC if top_on else '#B9B4AA', 'middle', 700) + T(605, 378, botlab, 19, BL if bot_on else '#B9B4AA', 'middle', 700)
    for k in range(4):
        if top_on:
            g += (f'<text font-size="30" fill="{ACC}" font-family="FreeSerif,Apple Symbols,serif" text-anchor="middle">{"♪" if k % 2 else "♫"}'
                  f'<animateMotion dur="4s" begin="{k}s" repeatCount="indefinite"><mpath href="#{tid}"/></animateMotion></text>')
        if bot_on:
            g += (f'<path d="M-14,0 L-8,0 L-5,-9 L-1,9 L3,-6 L6,0 L14,0" fill="none" stroke="{BL}" stroke-width="2.5" stroke-linejoin="round">'
                  f'<animateMotion dur="4s" begin="{k + 0.5}s" repeatCount="indefinite"><mpath href="#{bid}"/></animateMotion></path>')
    g += f'<g transform="translate(70,118) scale(.30)">{BRAIN}</g>' + T(195, 330, 'the listener', 20, INK, 'middle', 700)
    g += '<polyline class="lpeeg" fill="none" stroke="#2F5F8A" stroke-width="2" points=""/>' + T(195, 395, 'EEG', 14, MUT, 'middle')
    L = [[(930, 140 + 60 * i) for i in range(4)], [(1010, 110 + 60 * i) for i in range(5)], [(1090, 140 + 60 * i) for i in range(4)]]
    for a_, b_ in ((0, 1), (1, 2)):
        for (x1, y1) in L[a_]:
            for (x2, y2) in L[b_]:
                g += f'<line class="lpw" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#8A8577" stroke-width="1.4" opacity=".6" style="transition:stroke-width .9s,stroke .9s,opacity .9s"/>'
    for layer in L:
        for (x, y) in layer: g += f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#1F1E1B" stroke-width="2"/>'
    name, sub = {'map': ('a model of the listener', 'Model: predict the brain from the music'), 'read': ('a decoder', 'brain activity in, music out'), 'model': ('a model of the listener', 'music in, brain response out'), 'write': ('the generator', 'its weights move every round')}[mode]
    g += T(1010, 420, name, 20, INK, 'middle', 700) + T(1010, 442, sub, 14, MUT, 'middle')
    # centre card
    g += f'<rect x="455" y="140" width="300" height="175" rx="10" fill="#fff" stroke="#E4E0D9" filter="url(#lpsh{mode})"/>'
    if mode == 'map':
        g += T(605, 172, 'Three questions, three parts', 15, INK, 'middle', 700)
        for k, (nm, q, col) in enumerate((('1 · Read', 'can we see music in the brain?', BL), ('2 · Model', 'can we predict the brain from music?', ACC), ('3 · Write', 'can we set music for one brain?', INK))):
            g += T(478, 212 + 34 * k, nm, 15, col, 'start', 700) + T(560, 212 + 34 * k, q, 15, INK, 'start')
    elif mode == 'read':
        g += T(605, 168, 'Can we hear the music in the brain?', 15, INK, 'middle', 700)
        g += '<polyline fill="none" stroke="#2F5F8A" stroke-width="2" points="' + ' '.join(f'{480 + i * 3},{232 + 9 * __import__("math").sin(i * 0.8) + 5 * __import__("math").sin(i * 2.1):.1f}' for i in range(36)) + '"/>'
        g += f'<path d="M595,232 L625,232" stroke="#8A8577" stroke-width="2" marker-end="url(#lpa{mode})"/>'
        g += ''.join(T(648 + 22 * i, 242, ch_, 26, ACC, 'middle') for i, ch_ in enumerate(['♪', '♫', '♪', '♫']))
        g += T(535, 290, 'EEG, fMRI, electrodes', 13, MUT, 'middle') + T(680, 290, 'the song comes back', 13, MUT, 'middle')
    elif mode == 'model':
        g += T(605, 168, 'Can a model predict what the brain expects?', 15, INK, 'middle', 700)
        import math
        meas = ' '.join(f'{480 + i * 7},{238 - 30 * math.exp(-((i - 9) / 3.2) ** 2) + 16 * math.exp(-((i - 22) / 3) ** 2) + 3 * math.sin(i * 1.7):.1f}' for i in range(36))
        pred = ' '.join(f'{480 + i * 7},{238 - 27 * math.exp(-((i - 9.5) / 3.4) ** 2) + 13 * math.exp(-((i - 22.5) / 3.2) ** 2):.1f}' for i in range(36))
        g += f'<polyline fill="none" stroke="#2F5F8A" stroke-width="2" points="{meas}"/><polyline fill="none" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="6 4" points="{pred}"/>'
        g += f'<line x1="480" y1="200" x2="480" y2="270" stroke="#D7D2CB"/>' + T(535, 295, 'measured', 13, '#2F5F8A', 'middle', 600) + T(675, 295, 'predicted from the music', 13, ACC, 'middle', 600)
    else:
        g += T(475, 168, 'goal: keep her in the learning zone', 15, INK, 'start', 700)
        g += '<text class="lpiter" x="496" y="307" font-size="13" fill="#5F5D50" text-anchor="start" font-family="et-book,Georgia,serif" font-weight="600">round 1</text>'
        g += f'<rect x="490" y="212" width="245" height="34" rx="4" fill="#FDE3CF"/>' + T(731, 233, 'learning zone', 12, ACC, 'end', 600)
        g += f'<line x1="490" y1="190" x2="490" y2="292" stroke="#B9B4AA"/><line x1="490" y1="292" x2="735" y2="292" stroke="#B9B4AA"/>'
        g += T(484, 196, 'response', 11, MUT, 'end') + T(735, 307, 'rounds', 11, MUT, 'end')
        g += '<polyline class="lpconv" fill="none" stroke="#1F1E1B" stroke-width="2.5" stroke-linejoin="round" points=""/><g class="lpdots"></g>'
    return f'<svg class="loopfig" data-mode="{mode}" viewBox="20 0 1150 450" style="width:100%;max-width:1120px;height:auto;display:block;margin:0 auto">{g}</svg>'
_loopsteps = ('<div class="wbsteps" style="margin-top:6px">'
    '<div class="st0"><b>1 &middot; Play</b>The generator writes the next phrase.</div>'
    '<div class="fragment" data-fragment-index="1"><b>2 &middot; Read</b>EEG shows how the brain took it: surprised, bored, lost. Our KSNet at this BIBM reads EEG as rhythms.</div>'
    '<div class="fragment" data-fragment-index="2"><b>3 &middot; Update</b>The gap to the goal nudges the generator&#39;s weights.</div>'
    '<div class="fragment" data-fragment-index="3"><b>4 &middot; Repeat</b>The listener adapts to the music, the model adapts to the listener.</div></div>')

def _timeline():
    import math
    W0, W1 = 150, 870
    X = lambda t: W0 + t / 4.0 * (W1 - W0)
    g = ''
    g += T(W0 - 14, 36, 'the music', 18, INK, 'end', 700)
    for i in range(14):
        t = 0.1 + i * 0.28
        g += f'<ellipse cx="{X(t):.0f}" cy="30" rx="7" ry="5" transform="rotate(-20 {X(t):.0f} 30)" fill="{ACC}"/><line x1="{X(t) + 6:.0f}" y1="29" x2="{X(t) + 6:.0f}" y2="8" stroke="{ACC}" stroke-width="1.6"/>'
    g += T(W0 - 14, 96, 'EEG', 18, '#2F5F8A', 'end', 700)
    pts = []
    for i in range(0, 721, 2):
        t = i / 720 * 4.0; ph = ((t - 0.1) % 0.28) / 0.28
        v = 14 * math.exp(-((ph - 0.45) / 0.12) ** 2) - 6 * math.exp(-((ph - 0.25) / 0.08) ** 2) + 3 * math.sin(i * 0.9)
        pts.append(f'{W0 + i},{92 - v:.1f}')
    g += f'<polyline fill="none" stroke="#2F5F8A" stroke-width="2" points="{" ".join(pts)}"/>'
    g += T(W1 + 16, 90, 'every few ms', 19, '#2F5F8A', 'start', 700) + T(W1 + 16, 112, 'one response per note', 16, '#2F5F8A', 'start')
    g += T(W0 - 14, 156, 'fMRI', 18, '#8A6E99', 'end', 700)
    g += f'<line x1="{W0}" y1="150" x2="{W1}" y2="150" stroke="#E4E0D9" stroke-width="2"/>'
    for t in (0.0, 2.0, 4.0):
        g += f'<rect x="{X(t) - 9:.0f}" y="141" width="18" height="18" rx="3" fill="#8A6E99"/>'
    g += T(W1 + 16, 152, 'every 1 to 2 s', 19, '#8A6E99', 'start', 700) + T(W1 + 16, 174, 'seven notes in one picture', 16, '#8A6E99', 'start')
    g += f'<line x1="{W0}" y1="182" x2="{W1}" y2="182" stroke="#8A8577"/>'
    for t in range(5): g += f'<line x1="{X(t):.0f}" y1="178" x2="{X(t):.0f}" y2="186" stroke="#8A8577"/>' + T(X(t), 204, f'{t} s', 15, MUT, 'middle')
    return f'<svg viewBox="40 0 1110 212" style="width:100%;max-width:1060px;height:auto;display:block;margin:0 auto">{g}</svg>'
def _ef_card(img_, name, col, rows, used):
    out = (f'<div style="flex:1;display:flex;gap:14px;background:#F4F1EC;border-top:4px solid {col};border-radius:8px;padding:10px 12px;text-align:left;font-family:et-book,Georgia,serif">'
           f'<img src="figs/{img_}" alt="" style="width:130px;height:150px;object-fit:cover;border-radius:5px;margin:0;flex:0 0 130px">'
           f'<div style="flex:1"><div style="font:700 22px et-book,Georgia,serif;color:{col}">{name}</div>')
    for k, v in rows:
        out += f'<div style="display:flex;gap:8px;font-size:16.5px;line-height:1.3;padding:2px 0"><span style="flex:0 0 66px;color:#5F5D50">{k}</span><span>{v}</span></div>'
    return out + f'<div style="font-size:15.5px;color:{col};margin-top:5px;line-height:1.3"><b>In this talk:</b> {used}</div></div></div>'
S.append(sec(2, 'EEG tells when, fMRI tells where: music needs the when',
    _timeline()
    + '<div class="fragment" data-fragment-index="1" style="display:flex;gap:18px;margin:8px 30px 0">'
    + _ef_card('eeg_experiment.jpg', 'EEG', '#2F5F8A', [('time', 'milliseconds'), ('place', 'a few centimeters'), ('setting', 'quiet, wearable, cheap')], 'the odd chord, the live demo, real vs fake Bach')
    + _ef_card('mri_scanner_patient.jpg', 'fMRI', '#8A6E99', [('time', '1 to 2 seconds'), ('place', 'millimeters, deep inside'), ('setting', 'loud scanner, lying still')], 'music decoded from scans, where pleasure lives')
    + '</div>',
    ref('EEG photo: Flexagoon, Wikimedia Commons, CC0', 'MRI photo: NIH Image Gallery, NIMH, public domain'),
    'Before we move on from Read, why most of this talk uses EEG. Top: the music, a note about every 0.3 seconds. EEG gives a reading every few milliseconds, so every note gets its own response, you can see the bump after each note. fMRI takes one image every 1 to 2 seconds, so about seven notes blur into one picture. Click: the trade off. EEG is quiet, wearable and cheap, but only says roughly where, a few centimeters. fMRI says where to the millimeter, even deep structures like the reward system, but the scanner is loud and the listener lies still. In this talk EEG carried the odd chord, the live demo and the real versus fake Bach test. fMRI carried the decoded music and the pleasure regions. To set music note by note, we need the when, so EEG. The EEG trace is a schematic.'))

def _idyom():
    import math
    BL = '#2F5F8A'
    notes = [(64, .2), (62, .3), (64, .2), (62, .3), (64, .2), (59, .9), (62, .4), (60, .5), (57, .8), (57, .2), (60, .3), (64, .3), (69, .9), (71, .3)]
    x0, dx = 150, 58
    g = T(x0 - 18, 52, 'the melody', 16, INK, 'end', 700)
    g += ''.join(f'<line x1="{x0 - 10}" y1="{30 + k * 10}" x2="{x0 + 13 * dx + 12}" y2="{30 + k * 10}" stroke="#D7D2CB"/>' for k in range(5))
    for i, (m, sp) in enumerate(notes):
        x = x0 + i * dx; y = 70 - (m - 57) * 3.2
        hot = sp >= .8
        g += f'<ellipse cx="{x}" cy="{y:.0f}" rx="8" ry="6" transform="rotate(-20 {x} {y:.0f})" fill="{ACC if hot else INK}"/><line x1="{x + 7}" y1="{y:.0f}" x2="{x + 7}" y2="{y - 28:.0f}" stroke="{ACC if hot else INK}" stroke-width="1.6"/>'
    g += T(x0 - 18, 132, 'surprise', 16, ACC, 'end', 700) + T(x0 - 18, 150, 'from a model', 13, MUT, 'end')
    for i, (m, sp) in enumerate(notes):
        x = x0 + i * dx; h = 8 + 52 * sp
        g += f'<rect x="{x - 9}" y="{160 - h:.0f}" width="18" height="{h:.0f}" rx="2" fill="{ACC if sp >= .8 else "#F7C9A6"}"/>'
    g += T(x0 - 18, 222, 'EEG', 16, BL, 'end', 700)
    pts = []
    for k in range(0, len(notes) * dx, 2):
        i = k // dx; ph = (k % dx) / dx; sp = notes[i][1]
        v = (8 + 26 * sp) * math.exp(-((ph - 0.45) / 0.14) ** 2) + 2.5 * math.sin(k * 0.7)
        pts.append(f'{x0 + k - 10},{226 - v:.1f}')
    g += f'<polyline fill="none" stroke="{BL}" stroke-width="2.2" points="{" ".join(pts)}"/>'
    g += T(x0 + 5 * dx, 262, 'bigger surprise, bigger response', 15, BL, 'middle', 600)
    return f'<svg viewBox="0 0 940 275" style="width:820px;height:auto;display:block">{g}</svg>'
def _dots20():
    out = '<div style="display:grid;grid-template-columns:repeat(5,22px);gap:7px;margin:8px 0">'
    for i in range(20):
        out += f'<span style="width:22px;height:22px;border-radius:50%;background:{"#F76902" if i < 16 else "#E4E0D9"};display:block"></span>'
    return out + '</div>'
S.append(sec(3, 'The brain tracks how surprising each note is',
    '<div style="display:flex;gap:30px;align-items:center;justify-content:center;margin-top:6px">' + _idyom()
    + '<div class="fragment" data-fragment-index="1" style="flex:0 0 260px;text-align:left;font-family:et-book,Georgia,serif">'
      '<div style="font-size:19px;line-height:1.35">20 people heard Bach. Adding each note&#39;s surprise to the sound predicted their EEG better:</div>'
      + _dots20() +
      '<div style="font:700 30px et-book,Georgia,serif;color:#C45200">16 vs 4</div>'
      '<div style="font-size:16px;color:#5F5D50">listeners improved vs not significant, within 350 ms of each note</div></div></div>'
    + keybox('A simple model of which note comes next already matches what the brain ' + kw('expects') + '.', 2, '.5em'),
    ref(a('Di Liberto et al., eLife 2020', 'https://doi.org/10.7554/eLife.51784') + ': melodic surprise from IDyOM explains EEG beyond the sound', a('Pearce 2005', 'https://scholar.google.com/scholar?q=Pearce+2005+construction+and+evaluation+of+statistical+models+of+melodic+structure') + ': IDyOM'),
    'The first evidence that a model of expectation matches the brain. Top, a melody. Middle, a simple statistical note model, IDyOM, the grown up version of the F&uuml;r Elise note table, gives every note a surprise value, orange bars, the tall ones are the unexpected notes. Bottom, the EEG: after surprising notes the response is bigger. This picture is a schematic. Click: the real test, Di Liberto and colleagues, eLife 2020. 20 people listened to Bach. A model of the EEG from the sound alone, then the same model plus each note&#39;s surprise. Adding surprise predicted the EEG better in 16 listeners, and in the other 4 the gain was not significant, 16 versus 4, within the first 350 ms after each note, a large effect, d about 1.6. Click: a simple model of what comes next already matches what the brain expects. Next we ask how far back that expectation reaches.'))
# ---------- final order (his review 2026-12-01): exciting demos first, then why it matters, then the map ----------
def _t(x):
    if 'class="title full"' in x[:200]: return '__cover__'
    if 'fulldemo' in x[:300]: return '__eegdemo__'
    return title(x)
def _find(pref):
    hits = [k for k, x in enumerate(S) if _t(x).startswith(pref)]
    assert hits, pref
    return S[hits[0]]
def _setch(x, ch):
    return re.sub(r'data-ch="[^"]*"', f'data-ch="{ch}"', x, count=1)
def _retitle(x, old, new):
    assert old in x, old
    return x.replace(old, new, 1)
def _photo(x, src, alt, credit, w=300):
    """put a photo on the left of a slide, the slide's own content shrunk on the right"""
    i = x.index('</h2>') + 5
    j = min(k for k in (x.find('<div class="ref">', i), x.find('<aside', i)) if k > 0)
    body = x[i:j]
    x = x[:i] + (f'<div style="display:flex;gap:22px;align-items:flex-start;margin-top:6px"><img src="figs/{src}" alt="{alt}" style="width:{w}px;height:430px;object-fit:cover;border-radius:4px;flex:0 0 {w}px">'
                 f'<div style="flex:1 1 auto;zoom:.74">{body}</div></div>') + x[j:]
    return x.replace('</aside>', ' Photo: ' + credit + '</aside>', 1)
def _backups(main, *bs):
    bs = [re.sub(r'<section([^>]*)>', lambda m: '<section' + (m.group(1).replace('class="', 'class="backup ') if 'class="' in m.group(1) else m.group(1) + ' class="backup"') + '>', b, count=1) for b in bs]
    if main.count('<section') > 1:
        k = main.rstrip().rfind('</section>')
        return main[:k] + '\n'.join(bs) + '\n' + main[k:]
    return stack(main, *bs)
OPEN = ['__cover__', 'Name this song from its first four', 'Long known music is among the last', 'Listeners do not hear which note', 'Change one chord', 'Imagine a march',
        'Musical pleasure has a volume knob']
new = [_setch(_find(t), 0) for t in OPEN]
_k = [k for k, x in enumerate(S) if _t(x).startswith('A music generator is a language model')][0]
_pb = ('<div style="position:absolute;left:78px;top:484px;display:flex;gap:8px;z-index:4">'
       + btn('the scale, C4 to C5', 'scale_c.mp3', 'scl').replace('class="playclip"', 'class="playclip" data-anim="C4,D4,E4,F4,G4,A4,B4,C5" data-step="0.4525" data-lead="0.04"').replace('min-width:200px;height:40px', 'min-width:0;height:30px;padding:0 10px').replace('font:600 15px', 'font:600 14px').replace('margin:4px 6px', 'margin:0')
       + '</div>')
S[_k] = S[_k].replace('>knowledge graph, from music theory<', '><', 1)
S[_k] = S[_k].replace('</aside>', ' Play the scale: an orange ring walks along the C4 row, one node per note, and lands on C5, straight above where it started. C4 and C5 sound like the same note, higher, that is the vertical orange edge.</aside>', 1)
_i = S[_k].rfind('<aside')
S[_k] = S[_k][:_i] + _pb + '\n  ' + S[_k][_i:]
def _hearing(x):
    """his review 2026-12-01: say why hearing loss relates to dementia, proposed paths, causality not proven"""
    x = _retitle(x, 'Hearing loss: a quiet epidemic', 'Hearing loss is tied for the largest treatable risk for dementia')
    x = x.replace('the largest risk we can change', 'top of 14 treatable risks, if causal', 1)
    x = x.replace('>And it can be treated:<', '>Does treating it help?<', 1)
    x = x.replace('>hearing aids slowed 3 year cognitive decline by 48% in older adults at higher risk,<', '>not shown overall. In the one large trial, hearing aids slowed 3 year decline by 48%<', 1)
    x = x.replace('>though not in the full trial. ACHIEVE, Lancet 2023.<', '>only in a higher risk subgroup, a secondary analysis. ACHIEVE, Lancet 2023.<', 1)
    cells = [('Listening takes effort', 'straining to hear uses up resources that memory needs'),
             ('Less sound input', 'the hearing cortex shrinks over the years'),
             ('Fewer conversations', 'less talk, less mental exercise'),
             ('A shared cause', 'aging blood vessels may harm both ear and brain')]
    row = ('<div class="fragment" data-fragment-index="5" style="margin:14px 0 0 30px;font-family:et-book,Georgia,serif">'
           '<div style="font-size:23px;font-weight:600;color:#1F1E1B;margin-bottom:8px">Why would the ears matter for memory? Four proposed paths, none yet proven:</div>'
           '<div style="display:flex;gap:14px">' + ''.join(
               f'<div style="flex:1 1 0;background:#F4F1EC;border-top:4px solid #F76902;border-radius:4px;padding:10px 14px 12px">'
               f'<div style="font-size:22px;font-weight:600;color:#1F1E1B;line-height:1.2">{h}</div>'
               f'<div style="font-size:19px;color:#5F5D50;line-height:1.3;margin-top:4px">{t}</div></div>' for h, t in cells)
           + '</div></div>')
    risks = [('Hearing loss', 7), ('High LDL cholesterol', 7), ('Less education', 5), ('Social isolation', 5), ('Depression', 3), ('Head injury', 3), ('Air pollution', 3),
             ('Physical inactivity', 2), ('Diabetes', 2), ('Smoking', 2), ('High blood pressure', 2), ('Untreated vision loss', 2), ('Obesity', 1), ('Too much alcohol', 1)]
    tip = (f'<rect x="300" y="60" width="600" height="352" rx="6" fill="#fff" stroke="{ACC}" stroke-width="2.5"/>'
           + T(325, 94, 'Lancet Commission 2024: 14 treatable risks', 21, INK, 'start', 600) + T(325, 120, 'together about 45% of dementia cases', 18, MUT))
    for n_, (nm, v) in enumerate(risks):
        cx = 325 + (n_ // 7) * 290; cy = 160 + (n_ % 7) * 30
        col = ACC if nm == 'Hearing loss' else INK
        tip += T(cx, cy, nm, 18, col, 'start', 600 if nm == 'Hearing loss' else 400) + T(cx + 250, cy, f'{v}%', 18, col, 'end', 600)
    tip += T(325, 386, 'The other 55%: age, genes or unknown. Each share assumes the link is causal.', 16, MUT)
    hov = (f'<g class="fragment hv" data-fragment-index="1"><rect x="600" y="56" width="265" height="214" fill="transparent" style="cursor:help"/>'
           f'<circle cx="845" cy="76" r="10" fill="none" stroke="{MUT}" stroke-width="1.5"/>' + T(845, 81, 'i', 15, MUT, 'middle', 600)
           + f'<g class="tip">{tip}</g></g>')
    v = x.index('</svg>', x.index('>7%<'))
    x = x[:v] + hov + x[v:]
    k = x.index('</div></div><div class="ref">')
    x = x[:k] + row + x[k:]
    i = x.index('<div class="ref">'); j = x.index('</div>', i) + 6
    x = x[:i] + ref(a('Lin et al., Arch Neurol 2011', 'https://doi.org/10.1001/archneurol.2010.362') + ': worse hearing, more dementia over 12 years',
                    a('Griffiths et al., Neuron 2020', 'https://doi.org/10.1016/j.neuron.2020.08.003') + ': proposed mechanisms'
                    ) + x[j:]
    x = x.replace('The motivation for Part 2, say the numbers slowly.', 'Why music medicine matters, say the numbers slowly.', 1)
    x = x.replace('These are associations, not proof of cause.', 'These are associations, not proof of cause. Why the link? Four paths are proposed. Effortful listening: the brain spends resources decoding degraded sound, leaving less for memory. Deprivation: with less input, the auditory cortex and temporal lobe shrink faster, seen in MRI follow up of older adults. Isolation: people with poor hearing talk less and withdraw, losing daily mental exercise. A common cause: vascular aging or the disease itself may harm both ear and brain, and then hearing aids would not help. Griffiths and colleagues, Neuron 2020, review these and add one more: the medial temporal lobe works harder to make sense of poor sound, which may speed Alzheimer changes there.', 1)
    return x
_risks = [('Hearing loss', 7), ('High LDL cholesterol', 7), ('Less education', 5), ('Social isolation', 5), ('Depression', 3), ('Head injury', 3), ('Air pollution', 3),
          ('Physical inactivity', 2), ('Diabetes', 2), ('Smoking', 2), ('High blood pressure', 2), ('Untreated vision loss', 2), ('Obesity', 1), ('Too much alcohol', 1)]
_tip = ('<div class="tip2"><div style="font-size:20px;font-weight:600;color:#1F1E1B">Lancet Commission 2024: 14 treatable risks</div>'
        '<div style="font-size:17px;color:#5F5D50;margin-bottom:8px">together about 45% of dementia cases</div>'
        '<div style="display:grid;grid-template-columns:1fr 40px 1fr 40px;column-gap:14px;row-gap:2px;font-size:17px">'
        + ''.join(f'<span style="color:{ACC if n == "Hearing loss" else INK};font-weight:{600 if n == "Hearing loss" else 400}">{n}</span><span style="text-align:right;color:{ACC if n == "Hearing loss" else INK}">{v}%</span>'
                  for n, v in [x for pair in zip(_risks[:7], _risks[7:]) for x in pair])
        + '</div><div style="font-size:15px;color:#5F5D50;margin-top:8px">The other 55%: age, genes or unknown. Each share assumes the link is causal.</div></div>')
def _hc(big, sub, src, extra='', cls=''):
    return (f'<div class="{cls}" style="flex:1 1 0;background:#F4F1EC;border-radius:4px;padding:14px 16px;text-align:left;position:relative">'
            f'<div style="font-size:44px;font-weight:600;color:#DA291C;line-height:1.1">{big}</div><div style="font-size:20px;color:#1F1E1B;margin-top:6px;line-height:1.3">{sub}</div>'
            f'<div style="font-size:15px;color:#5F5D50;margin-top:8px">{src}</div>{extra}</div>')
_s9 = sec(0, 'Hearing loss is tied for the largest treatable risk for dementia',
    '<div style="display:flex;gap:22px;align-items:flex-start;margin-top:4px;font-family:et-book,Georgia,serif"><img src="figs/photo_hearing_aid.jpg" alt="An older veteran wearing a hearing aid" style="width:280px;height:420px;object-fit:cover;border-radius:4px;flex:0 0 280px;margin:0">'
    '<div style="flex:1">'
    '<div style="display:flex;gap:14px">' + _hc('1.5 billion', 'people live with hearing loss', 'WHO 2021')
    + _hc('2x to 5x', 'higher risk of dementia', 'Lin 2011, 639 adults, 12 years')
    + _hc('7%', 'of all dementia cases', 'Lancet Commission 2024',
          '<div style="position:absolute;top:10px;right:12px;width:22px;height:22px;border:1.5px solid #5F5D50;border-radius:50%;font-size:15px;line-height:20px;text-align:center;color:#5F5D50;font-weight:600">i</div>' + _tip, 'hvh') + '</div>'
    + '<div class="fragment" data-fragment-index="1" style="display:flex;gap:14px;margin-top:14px;text-align:left">'
      '<div style="flex:1;font-size:21px;color:#1F1E1B;line-height:1.3"><b>Hearing aids?</b> Slowed decline only in a higher risk group so far.<div style="font-size:15px;color:#5F5D50;margin-top:4px">ACHIEVE, Lancet 2023</div></div>'
      '<div style="flex:1;font-size:21px;color:#1F1E1B;line-height:1.3"><b style="color:#DA291C">30%</b> of people 70 and older who need one have ever used one.<div style="font-size:15px;color:#5F5D50;margin-top:4px">NIDCD</div></div></div>'
    + '<div class="fragment" data-fragment-index="2" style="margin-top:16px;text-align:left"><div style="font-size:21px;font-weight:600;color:#1F1E1B;margin-bottom:8px">Why would the ears matter for memory? Four ideas, none proven:</div>'
      '<div style="display:flex;gap:10px">' + ''.join(f'<div style="flex:1;background:#F4F1EC;border-top:4px solid #F76902;border-radius:4px;padding:8px 10px;font-size:19px;font-weight:600;color:#1F1E1B;text-align:center">{t}</div>' for t in ['Listening effort', 'Less sound input', 'Fewer conversations', 'A shared cause']) + '</div></div>'
    + '</div></div>',
    ref(a('Lin et al., Arch Neurol 2011', 'https://doi.org/10.1001/archneurol.2010.362') + ': worse hearing, more dementia over 12 years', a('Griffiths et al., Neuron 2020', 'https://doi.org/10.1016/j.neuron.2020.08.003') + ': proposed mechanisms'),
    'Why music medicine matters, say the numbers slowly. More than 1.5 billion people live with hearing loss, WHO projects 2.5 billion by 2050. Lin and colleagues followed 639 adults for about 12 years: mild hearing loss came with about twice the risk of dementia, moderate three times, severe five times. The Lancet Commission 2024 lists 14 treatable risk factors, together about 45 percent of dementia cases, the rest is age, genes or unknown. Hearing loss alone is about 7 percent, tied for the largest with high LDL cholesterol, and that share assumes the link is causal. Hover the i to show all 14. Click: does treating it help? In ACHIEVE, Lancet 2023, hearing aids did not slow 3 year cognitive decline in the full trial. In the higher risk group, from the ARIC cohort, decline slowed by 48 percent, a secondary analysis. And few use the fix: about 30 percent of adults 70 and older who could benefit have ever used a hearing aid, about 16 percent at ages 20 to 69. Click: why would ears matter for memory? Four proposed paths, none proven. Listening effort: decoding degraded sound uses resources memory needs. Less sound input: the auditory cortex and temporal lobe shrink faster, seen in MRI follow up of older adults. Fewer conversations: isolation removes daily mental exercise. A shared cause: vascular aging or the disease itself may harm ear and brain, and then hearing aids would not help. Griffiths and colleagues, Neuron 2020, review these. Also: across 35 studies and 147,000 older adults, hearing loss came with 47 percent higher odds of depression, Lawrence 2020. Photo: DoD photo by Navy Chief Petty Officer Carlos M. Vazquez II, via Wikimedia Commons, CC BY 2.0.')
new.append(_setch(_s9, 0))
_med = [('Stroke', 'Better recovery', 'of memory: own music daily for 2 months, 60 patients', 'Särkämö, Brain 2008'),
        ("Parkinson's", 'Longer steps', 'and faster walking to a beat, 50 studies', 'Ghai, Sci Rep 2018'),
        ('Surgery', 'Less anxiety', 'in one trial more than a sedative, 26 trials', 'Cochrane, Bradt 2013'),
        ('Intensive care', 'Calmer breathing', 'and less anxiety on a ventilator, 14 trials', 'Cochrane, Bradt 2014'),
        ('Depression', '3x response odds', 'with music therapy added to care, 79 adults', 'Erkkilä, Br J Psychiatry 2011'),
        ('Dementia', 'Mood and memory up', 'singing with a caregiver for 10 weeks, 89 pairs', 'Särkämö, Gerontologist 2014')]
_medcards = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;flex:1">' + ''.join(
    f'<div class="fragment" data-fragment-index="{1 + k // 3}" style="background:#F4F1EC;border-top:4px solid #F76902;border-radius:4px;padding:10px 14px;text-align:left;font-family:et-book,Georgia,serif">'
    f'<div style="font:600 15px Fira Sans,sans-serif;letter-spacing:.04em;color:#5F5D50;text-transform:uppercase">{c}</div><div style="font-size:29px;font-weight:600;color:#C45200;line-height:1.15;margin-top:4px">{n}</div>'
    f'<div style="font-size:17px;color:#1F1E1B;line-height:1.3;margin-top:2px">{d}</div><div style="font-size:14px;color:#5F5D50;margin-top:6px">{r}</div></div>' for k, (c, n, d, r) in enumerate(_med)) + '</div>'
_s10 = sec(1, 'Music already acts on the brain, as medicine',
    '<div style="display:flex;gap:22px;align-items:stretch;margin-top:4px"><img src="figs/photo_music_therapy.jpg" alt="A music therapist and a child on a hospital bed" style="width:280px;height:420px;object-fit:cover;border-radius:4px;flex:0 0 280px;margin:0">'
    + _medcards + '</div>'
    + '<p class="fragment" data-fragment-index="3" style="font-family:et-book,Georgia,serif;font-size:19px;color:#5F5D50;margin:10px 0 0 302px;text-align:left">Cochrane reviews rate most of this evidence low quality: small trials, and patients always know they hear music.</p>',
    ref(a('Särkämö 2008', 'https://doi.org/10.1093/brain/awn013'), a('Ghai 2018', 'https://doi.org/10.1038/s41598-017-16232-5'), a('Bradt 2013', 'https://doi.org/10.1002/14651858.CD006908.pub2'), a('Bradt 2014', 'https://doi.org/10.1002/14651858.CD006902.pub3'), a('Erkkilä 2011', 'https://doi.org/10.1192/bjp.bp.110.085431'), a('Särkämö 2014', 'https://doi.org/10.1093/geront/gnt100')),
    'Six landmark studies, one per card, two clicks for the two rows. Stroke: Särkämö 2008 in Brain, 60 patients in the acute phase randomized to their own music, audiobooks or nothing, daily for two months. Verbal memory and focused attention recovered more with music, and mood was better. Parkinson: Ghai 2018, a meta analysis of 50 studies and 1,892 people, walking to an auditory beat gives faster, longer steps. Surgery: the Cochrane review by Bradt 2013, 26 trials and 2,051 patients, recorded music lowers preoperative anxiety by about 5.7 points on the state anxiety scale, and one large trial found music more effective than midazolam. Intensive care: Bradt 2014, 14 trials, 805 ventilated patients, anxiety down 1.11 standard deviations, breathing rate and blood pressure down. Depression: Erkkilä 2011, 79 adults, 20 sessions of improvisational music therapy added to standard care, odds of response about three times higher at 3 months. Dementia: Särkämö 2014, 89 person with dementia and caregiver pairs, 10 weeks of singing or listening coaching with familiar songs: better mood, orientation and memory. Click: the honest caveat, Cochrane downgrades most of this because trials are small and blinding is impossible. Photo: Stiftung Universitaetsmedizin Essen, via Wikimedia Commons, CC BY-SA 4.0.')
new.append(_setch(_backups(_s10, _find('The biggest, best controlled trials'), _find('What works sets the music')), 0))
new += [_setch(_find('Music lowers pain after surgery'), 0), _setch(_find('Famous small trials'), 0), _setch(_find('A steady beat in music made'), 0), _setch(_find('Trials grew sixfold'), 0)]
def _nihlab(x):
    i = x.index('<rect x="30" y="134"'); j = x.rindex('</svg>')
    band = ''.join(f'<rect x="{bx}" y="134" width="{bw}" height="56" rx="4" fill="#F4F1EC"/><text x="{bx + 16}" y="176" font-size="30" font-weight="600" fill="{c}" font-family="et-book,Georgia,serif">{t}</text>'
                   for bx, bw, t, c in ((30, 250, 'Music therapy', '#5F5D50'), (296, 404, 'Music medicine', '#C45200'), (716, 216, 'First grants', '#C45200'), (948, 202, 'Networks', '#C45200')))
    body = x[i:j]
    keep = re.findall(r'<circle [^>]*cy="112"[^>]*/>|<text [^>]*>(?:2017|2019|2023)</text>', body)
    for k_ in keep: body = body.replace(k_, '', 1)
    x = x[:i] + band + ''.join(keep) + '<g transform="translate(0,48)">' + body + '</g>' + x[j:]
    x = x.replace('data-keep="1">Music therapy</text>', 'data-keep="1">A new profession</text>', 1).replace('>becomes a profession<', '>after World War II<', 1)
    return x.replace('<svg viewBox="0 46 1180 420"', '<svg viewBox="0 46 1180 468"', 1).replace('max-height:466px', 'max-height:500px', 1)
new.append(_nihlab(_setch(colk('How NIH came to fund music and health', 0), 0)))
new.append(_setch(_find('From here to music as medicine'), 0).replace('@@LOOPMAP@@', _loopfig('map')))
new.append(sec(2, 'Part 1. Read: can we hear the music in the brain, and in the body?', _loopfig('read') + keybox('Few trials treat the music itself as a variable. Before we set it, can we even ' + kw('see') + ' it in the brain and body?', None, '.2em'), '',
    'The loop we will build over the talk, only one half lit for now. Left, the listener with EEG. The bottom arc: brain activity goes out, and a decoder on the right turns it back into music. That is Read. Top arc is dim, we come to it in Part 2. Start with the most famous example.'))
new += [_find('Pink Floyd'), _find('From fMRI'), _find('The body reads music too'), _find('Research grade devices'),
        _backups(_find('EEG tells when, fMRI tells where'), _find('The brain keeps enough'), _find('Your auditory cortex'), _find('Decoded music sounds right'))]
new.append(sec(3, 'Part 2. Model: can a model predict what the brain expects?', _loopfig('model') + keybox('Read works, roughly. To ' + kw('set') + ' music for a brain, we first need to predict the brain from the music.', None, '.2em'), '',
    'Same picture, the other half lit. The top arc: music goes in, and a model of the listener predicts how the brain will answer, the dashed orange line against the measured blue one. That is Model. The thread of this part: the brain predicts the next note, a small graph of notes captures the prediction, music generators learn it, and we can watch it live. In Part 3 both halves light up and the loop closes.'))
for t in ['We like music most when it plays', 'The simplest model of expectation', "Occam", 'The brain tracks how surprising', 'How far back does the listener',
          '__wb__', 'A music generator is a language model', 'Do music generation models encode music theory?', 'Inside a music generator, music theory has a shape', "A music AI&#39;s layers" if any(_t(x).startswith("A music AI&#39;s") for x in S) else "A music AI's layers",
          '__eegdemo__', 'Parts of a music model light up']:
    new.append(_backups(_find(t), _find('Fold 88'), _find('Richer nodes'), _find('The longest memory')) if t == 'Occam' else _backups(_wb, _find('MusicGen is a next token')) if t == '__wb__' else _backups(_find(t), _find('Averaged over hundreds')) if t == '__eegdemo__' else _backups(_find(t), _find('Predict the next word')) if t.startswith('A music AI') else _find(t))
w0 = [k for k, x in enumerate(S) if _t(x).startswith('Part 4. Write')][0]
new.append(sec(4, 'Part 3. Write: close the loop, the brain tunes the generator', _loopfig('write') + _loopsteps,
    ref('Vision, not yet done for music. Closest published loop: ' + a('Li et al., Sleep Medicine 2025', 'https://doi.org/10.1016/j.sleep.2025.106693') + ', a hand written rule from EEG to tempo and volume'),
    'Both halves lit, the loop closes. Left, the listener. Right, a music generator. Top, it plays a phrase. Bottom, the EEG response goes back. Click: read, is she surprised, bored or lost, the same grid as before. Reading the brain state fast and in an interpretable form is its own problem: our paper at this BIBM, KSNet, learns a Koopman operator that turns EEG into rhythms and predicts seizures from them, the same kind of readout a music loop would need, though not yet tested on music. Click: update, the gap between her response and the goal nudges the generator, not a hand written rule but its weights, watch the connections change. The card shows her response settling into the learning zone round by round. Click: repeat, both sides adapt, she learns the music, the model learns her. Every published loop so far uses a fixed rule from one EEG number to tempo or volume, a loop that learns which part of the music to change has not been done. The animation is a schematic, not data. The rest of this part shows the pieces we already have.'))
new.append(_retitle(S[w0], 'Part 4. Write: vision and language', 'Vision and language'))
rest = [x for x in S[w0 + 1:] if not _t(x).startswith(('The brain tracks how surprising', 'EEG tells when, fMRI', 'From a playlist to a dose', 'Steered along the brain', 'Our first generator aimed', 'Our plan: a graph from inside', 'Three experiments you could run', 'Turn one dial inside MusicGen', 'A neural generator plays the same three', 'One dial moves the same tune', 'Research grade devices', 'A steady beat in music made', 'Close the loop on EEG', 'Prediction: the more natural', 'Music lowers pain after', 'Famous small trials', 'Trials grew sixfold', 'Musical pleasure has a', 'The wires of musical pleasure', 'The body reads music', 'We like music most when'))]
pred = _find('Prediction: the more natural')
for x in rest:
    if _t(x).startswith('Close the loop: the brain\'s response'):
        new.append(_backups(_find('Close the loop on EEG'), x, _find('Our plan: a graph from inside'), _find('Three experiments you could run')))
        continue
    if _t(x).startswith('One dial takes the same notes'):
        x = _backups(_find('One dial moves the same tune'), x, _find('Turn one dial inside MusicGen'), _find('A neural generator plays the same three'))
        new.append(x)
        x = _find('Our first generator aimed')
    if _t(x).startswith('From a playlist to a dose'):
        x = _backups(x, pred)
    new.append(x)
S = new
import hashlib
def _ver(f): return hashlib.md5(open(os.path.join(DECK, 'figs', f), 'rb').read()).hexdigest()[:8]
S = [x.replace('data-src="figs/far-from-home-en.html"', 'data-src="figs/far-from-home-en.html?v=' + _ver('far-from-home-en.html') + '"').replace('data-src="figs/fe-chain.html?autoplay=1"', 'data-src="figs/fe-chain.html?autoplay=1&v=' + _ver('fe-chain.html') + '"') for x in S]
body = '\n\n'.join(S)
body = body.replace('<section data-ch="3">\n  <h2>Listeners do not hear which note it is.', '<section data-ch="3" data-background-color="#F4F0EA">\n  <h2>Listeners do not hear which note it is.', 1)
def _nostrip(b):
    pat = re.compile(r'<rect x="30" y="6" width="360" height="30" rx="3".*?NIH builds the field</text>', re.S)
    while True:
        m = pat.search(b)
        if not m: return b
        v = b.rfind('<svg viewBox="0 0 ', 0, m.start())
        vm = re.match(r'<svg viewBox="0 0 (\d+) (\d+)"', b[v:])
        W, H = int(vm.group(1)), int(vm.group(2))
        b = b[:v] + f'<svg viewBox="0 46 {W} {H - 46}"' + b[v + vm.end():m.start()] + b[m.end():]
body = _nostrip(body)
body = body.replace('Bridge: to compare pieces, fold the keys.', 'Bridge: fold every piece into the same 12 scale degrees, 144 numbers, and see what they tell us.', 1)
body = body.replace('Details on richer nodes are on the backup slides under this one, press the down arrow key if asked.', 'Say in one line how the 144 numbers come about: every piece is folded into 12 scale degrees counted from its own key, so all pieces share the same 12 by 12 table. Backups under this slide, down arrow: the folding with Für Elise, the richer nodes chart, and generating melodies with the graphs.', 1)
body = body.replace('<text x="985" y="128" font-size="44" font-weight="600" fill="#C45200" text-anchor="middle" >70.2%</text><text x="985" y="166" font-size="16" font-weight="600" fill="#1F1E1B" text-anchor="middle" >five fold accuracy, chance 17%</text>',
    '<text x="985" y="96" font-size="15.5" font-weight="400" fill="#5F5D50" text-anchor="middle" >this table, notes only: 70.2%</text>'
    '<text x="985" y="142" font-size="44" font-weight="600" fill="#C45200" text-anchor="middle" >88.7%</text>'
    '<text x="985" y="172" font-size="16" font-weight="600" fill="#1F1E1B" text-anchor="middle" >add each note&#39;s length, chance 17%</text>', 1)
body = body.replace('<g class="fragment" data-fragment-index="3"><text x="820" y="396" font-size="15.5" font-weight="400" fill="#5F5D50" text-anchor="start" >Richer nodes help more than longer memory:</text><text x="820" y="416" font-size="15.5" font-weight="600" fill="#1F1E1B" text-anchor="start" >note plus its length reaches 86.8%.</text></g>', '', 1)
assert '>88.7%</text>' in body and 'note plus its length reaches 86.8%' not in body
body = body.replace('Rebuilt from scratch in Nov 2026: 70.2% plus or minus 2.7.', 'Rebuilt from scratch in Nov 2026: 70.2% plus or minus 2.7. The big number is the best graph: give each node the note and its length, and let the memory grow where it helps, 88.7%. The table is the simplest graph, notes only, 70.2%. The full comparison of node and memory choices is the backup slide below, down arrow.', 1)
body = (body.replace('A note graph computes it (IDyOM, last slide).', 'A note graph computes it (IDyOM, a few slides back).')
            .replace('the same test as IDyOM on the last slide', 'the same test as IDyOM earlier')
            .replace(', Jul 2026<', '<').replace('Für Elise opening, animation from zhiqian.ai.', 'Für Elise opening, played as a walk on the graph.'))
body = body.replace('class="status progress"', 'class="status prog"').replace('Early layers fit primary auditory cortex. Late layers fit sites farther out', 'Early layers fit primary auditory cortex, late layers fit sites beyond it').replace('#7D55C7', SLATE)
body = body.replace('<text x="220" y="50" font-size="16.5" font-weight="600" fill="#1F1E1B" text-anchor="middle" >A tiny classifier', '<text x="220" y="44" font-size="16.5" font-weight="600" fill="#1F1E1B" text-anchor="middle" >A tiny classifier').replace('<text x="220" y="68" font-size="16.5" font-weight="600" fill="#1F1E1B" text-anchor="middle" >reads music theory', '<text x="220" y="66" font-size="16.5" font-weight="600" fill="#1F1E1B" text-anchor="middle" >reads music theory')
WBCSS = '.reveal .wb3d{position:relative;height:390px;margin:0 1.1em;background:radial-gradient(ellipse at 50% 45%,#ffffff 0%,#eef1f4 100%);border:1px solid #e3e7ea;border-radius:6px;overflow:hidden}\n.reveal .wb3d canvas{position:absolute;inset:0;width:100%;height:100%;display:block}\n.reveal .wblabels{position:absolute;inset:0;pointer-events:none}\n.reveal .wbl{position:absolute;left:0;top:0;font:600 13px/1.15 "Fira Sans",sans-serif;color:#4C5B66;white-space:nowrap;transition:opacity .4s}\n.reveal .wbl.word{font-size:17px;color:#111;padding-right:4px}\n.reveal .wbl.aword{font-size:12px;font-weight:500;color:#1f6f8b;padding-right:3px}\n.reveal .wbl.board{font-size:14px;color:#4C5B66}\n.reveal .wbl.attn{color:#1f6f8b;font-size:14px}.reveal .wbl.mlp{color:#b8442c;font-size:14px}\n.reveal .wbl.out{color:#2e7d32;font-size:14px}.reveal .wbl.outw{color:#2e7d32;font-size:14px;padding-right:4px}\n.reveal .wbl.mini{font-weight:400;font-size:12px;color:#5b6770}.reveal .wbl.mini.right{padding-right:4px}\n.reveal .wbl.hot{background:#F76902;color:#fff;padding:2px 8px;border-radius:3px;font-size:13px}\n.reveal .wbsteps{display:flex;gap:.6em;margin:7px 33px 0;font-size:15px;line-height:1.3;font-family:et-book,Georgia,serif;text-align:left}\n.reveal .wbsteps>div{flex:1;background:#F4F1EC;border-top:3px solid #c3cbd1;padding:.35em .6em .4em;color:#333}\n.reveal .wbsteps>div b{display:block;color:#111;margin-bottom:.1em}\n.reveal .wbsteps>div.st0{border-top-color:#4C5B66}\n.reveal .wbsteps>div.current-fragment{border-top-color:#F76902;background:#fff3ea}\n'
head = head.replace('</head>', '<style>' + WBCSS + '.reveal .status.prog{background:#F76902}\n.reveal .graphtag{display:none !important}\n.reveal .hv .tip{opacity:0;transition:opacity .2s;pointer-events:none}\n.reveal .hv:hover .tip{opacity:1}\n.reveal .hvh .tip2{display:none;position:absolute;top:0;right:-10px;width:560px;z-index:30;background:#fff;border:2.5px solid #F76902;border-radius:6px;padding:14px 18px;box-shadow:0 6px 20px rgba(0,0,0,.12);cursor:help}\n.reveal .hvh:hover .tip2{display:block}\n.reveal .hvh{cursor:help}\n.reveal .status{display:none !important}\n.reveal h2{max-width:none !important}\n' + '\n'.join(KSCSS) + '</style>\n</head>', 1)
ANIMJS = '''<script>
(function(){var NS='http://www.w3.org/2000/svg',run=null;
function reset(){if(!run)return;cancelAnimationFrame(run.raf);run.ring.remove();run.marks.forEach(function(m){m[0].setAttribute('fill',m[1]);});run=null;}
function nodes(sec,names){var out=[];names.forEach(function(n){var t=[].find.call(sec.querySelectorAll('svg text'),function(e){return e.textContent.trim()===n;});out.push(t?t.previousElementSibling:null);});return out;}
document.addEventListener('click',function(ev){var b=ev.target.closest&&ev.target.closest('button.playclip[data-anim]');if(!b)return;
 var was=run&&run.btn===b;reset();if(was)return;
 setTimeout(function(){var au=document.getElementById('au_'+b.dataset.clip);if(!au||au.paused)return;
  var sec=b.closest('section'),rs=nodes(sec,b.dataset.anim.split(',')),svg=rs[0]&&rs[0].ownerSVGElement;if(!svg)return;
  var step=+b.dataset.step,lead=+(b.dataset.lead||0),ring=document.createElementNS(NS,'rect');
  ring.setAttribute('rx','6');ring.setAttribute('fill','none');ring.setAttribute('stroke','#F76902');ring.setAttribute('stroke-width','3.5');
  ring.style.transition='x .18s ease-out, y .18s ease-out';svg.appendChild(ring);
  var me={btn:b,ring:ring,marks:[],last:-1};run=me;
  function place(k){var r=rs[k];if(!r)return;var x=+r.getAttribute('x'),y=+r.getAttribute('y'),w=+r.getAttribute('width'),h=+r.getAttribute('height');
   ring.setAttribute('x',x-6);ring.setAttribute('y',y-6);ring.setAttribute('width',w+12);ring.setAttribute('height',h+12);
   if(r.getAttribute('fill')!=='#F76902'){me.marks.push([r,r.getAttribute('fill')]);r.setAttribute('fill','#FAD2B4');}}
  function tick(){if(run!==me)return;var k=Math.max(0,Math.min(rs.length-1,Math.floor((au.currentTime+lead)/step)));
   if(k!==me.last){for(var j=me.last+1;j<=k;j++)place(j);me.last=k;}
   if(au.ended||au.paused){setTimeout(function(){if(run===me)reset();},1500);return;}me.raf=requestAnimationFrame(tick);}
  tick();},30);},true);
Reveal.on('slidechanged',reset);})();
</script>
'''
PZJS = """<script>
(function(){
function hideQ(sec,on){sec.querySelectorAll('.pzhide').forEach(function(g){g.style.opacity=on?'1':'0';});sec.querySelectorAll('.pzq').forEach(function(q){q.style.opacity=on?'0':'1';});}
function sel(sec,k){sec.querySelectorAll('.pzk').forEach(function(c){c.classList.toggle('on',c.dataset.k==k);});
 sec.querySelectorAll('.pzpanel').forEach(function(p){p.style.display=p.dataset.k==k?'block':'none';});
 sec.querySelectorAll('.pzcur').forEach(function(r){r.setAttribute('x','-200');});
 document.querySelectorAll('audio.clipaudio').forEach(function(a){a.pause();});hideQ(sec,false);}
document.addEventListener('click',function(e){var c=e.target.closest&&e.target.closest('.pzk');if(!c)return;e.stopPropagation();sel(c.closest('section'),c.dataset.k);},true);
var run=null;
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button.playclip[data-pzn]');if(!b)return;
 if(run){cancelAnimationFrame(run.raf);run=null;}
 if(b.dataset.pzreveal)hideQ(b.closest('section'),true);
 setTimeout(function(){var au=document.getElementById('au_'+b.dataset.clip);var svg=b.closest('.pzpanel').querySelector('svg.pzscore');var cur=svg.querySelector('.pzcur');
  if(!au||au.paused){cur.setAttribute('x','-200');return;}
  var n=+b.dataset.pzn,cw=+svg.dataset.colw,x0=+svg.dataset.x0,me={};run=me;
  function tick(){if(run!==me)return;var k=Math.min(n-1,Math.floor(au.currentTime/0.95));cur.setAttribute('x',x0+cw*k);
   if(au.ended||au.paused){if(au.ended)setTimeout(function(){if(run===me){cur.setAttribute('x','-200');run=null;}},1200);else cur.setAttribute('x','-200');return;}me.raf=requestAnimationFrame(tick);}
  tick();},40);},true);
Reveal.on('slidechanged',function(e){if(run){cancelAnimationFrame(run.raf);run=null;}if(e.currentSlide)hideQ(e.currentSlide,false);});
})();
</script>
<style>.reveal .odec.cur{box-shadow:0 0 0 2.5px #1F1E1B;transform:translateY(-3px)}.reveal .pzk.on{border-color:#1F1E1B !important}.reveal .pzk:hover{filter:brightness(1.04)}</style>
"""
LJS = """<script>
(function(){var it=1,hist=[];
function rnd(){return Math.random();}
function step(){var f=document.querySelector('section.present svg.loopfig[data-mode="write"]');if(!f)return;
 it++;var spread=Math.max(0.08,1/it);var v=0.5+0.5*(1-Math.exp(-it/3))+(rnd()-0.5)*spread*0.6;hist.push(v);if(hist.length>12)hist.shift();
 var P=hist.map(function(y,i){return [496+i*20,(292-63*Math.min(1.45,y))];});f.querySelector('.lpconv').setAttribute('points',P.map(function(q){return q[0]+','+q[1].toFixed(1);}).join(' '));
 var D=f.querySelector('.lpdots');D.innerHTML=P.map(function(q,i){return '<circle cx="'+q[0]+'" cy="'+q[1].toFixed(1)+'" r="'+(i==P.length-1?5.5:3.2)+'" fill="'+(i==P.length-1?'#F76902':'#1F1E1B')+'"/>';}).join('');
 f.querySelector('.lpiter').textContent='round '+it;
 f.querySelectorAll('.lpw').forEach(function(l){var w=rnd();l.style.strokeWidth=(0.6+3.2*w*w).toFixed(2);l.style.stroke=w>0.7?'#F76902':'#8A8577';l.style.opacity=(0.35+0.65*w).toFixed(2);});}
function eeg(t){var f=document.querySelector('section.present svg.loopfig');if(f){var p=[];for(var i=0;i<60;i++){var x=110+i*3,y=372+6*Math.sin(i*0.7+t/120)+4*Math.sin(i*1.9+t/70);p.push(x+','+y.toFixed(1));}f.querySelector('.lpeeg').setAttribute('points',p.join(' '));}requestAnimationFrame(eeg);}
requestAnimationFrame(eeg);setInterval(step,2000);
Reveal.on('slidechanged',function(e){if(e.currentSlide&&e.currentSlide.querySelector('svg.loopfig[data-mode="write"]')){it=0;hist=[];step();}});
})();
</script>
"""
KJS = """<script>
(function(){var bt=null;document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button.playclip[data-beat]');if(!b)return;if(bt){clearInterval(bt);bt=null;}var d=b.parentNode.querySelector('.beatdot');setTimeout(function(){var au=document.getElementById('au_'+b.dataset.clip);if(!au||au.paused){d.style.opacity='.2';return;}var per=60/+b.dataset.beat;bt=setInterval(function(){if(au.paused||au.ended){clearInterval(bt);bt=null;d.style.opacity='.2';d.style.transform='scale(1)';return;}var ph=(au.currentTime%per)/per;var on=ph<0.18;d.style.opacity=on?'1':'.2';d.style.transform=on?'scale(1.25)':'scale(1)';},30);},40);},true);})();
var odeRun=null;function odeClear(){document.querySelectorAll('.odec.cur').forEach(function(c){c.classList.remove('cur');});}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button.playclip[data-dial]');if(!b)return;var p=b.closest('section').querySelector('.dialptr');if(p)p.style.transform='rotate('+b.dataset.dial+'deg)';
 if(odeRun){cancelAnimationFrame(odeRun.raf);odeRun=null;}odeClear();
 setTimeout(function(){var au=document.getElementById('au_'+b.dataset.clip);if(!au||au.paused)return;var chips=[].slice.call(b.parentNode.querySelectorAll('.odec'));var me={};odeRun=me;
  function tick(){if(odeRun!==me)return;var t=au.currentTime/0.42;chips.forEach(function(c){c.classList.toggle('cur',t>=+c.dataset.t0&&t<+c.dataset.t1);});
   if(au.ended||au.paused){odeClear();odeRun=null;return;}me.raf=requestAnimationFrame(tick);}tick();},40);},true);
Reveal.on('slidechanged',function(){if(odeRun){cancelAnimationFrame(odeRun.raf);odeRun=null;}odeClear();});
(function(){
function setw(sec,w){sec.querySelectorAll('.kwin').forEach(function(b){var on=b.dataset.win==w;b.style.background=on?'#1F1E1B':'#fff';b.style.color=on?'#fff':'#5F5D50';});
 sec.querySelectorAll('.kmark').forEach(function(g){g.style.opacity=g.dataset.win==w?'1':'0';});
 sec.querySelectorAll('.kchip').forEach(function(c){var on=(+c.dataset.back)<w;c.style.background=on?'#FAD2B4':'#F1EDE7';c.style.opacity=on?'1':'.28';c.style.color=on?'#1F1E1B':'#8A8577';});}
function upd(sec){if(!sec||!sec.querySelector('.kwin'))return;var w=1;sec.querySelectorAll('.kstep.visible').forEach(function(f){w=+f.dataset.win;});setw(sec,w);}
Reveal.on('fragmentshown',function(e){if(e.fragment.classList.contains('kstep'))upd(e.fragment.closest('section'));});
Reveal.on('fragmenthidden',function(e){if(e.fragment.classList.contains('kstep'))upd(e.fragment.closest('section'));});
Reveal.on('slidechanged',function(e){upd(e.currentSlide);});
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.kwin');if(!b)return;e.stopPropagation();setw(b.closest('section'),+b.dataset.win);},true);
function init(){document.querySelectorAll('section').forEach(function(s){if(s.querySelector('.kwin')&&!s.querySelector('section'))upd(s);});}
if(window.Reveal&&Reveal.isReady&&Reveal.isReady())init();else document.addEventListener('DOMContentLoaded',function(){setTimeout(init,500);});
})();
</script>
"""
FFJS = '''<script>
(function(){function post(k){var s=Reveal.getCurrentSlide(),f=s&&s.querySelector('iframe.ffh');if(f&&f.contentWindow)f.contentWindow.postMessage({ffstep:k},'*');}
function pos(e){return Array.prototype.indexOf.call(Reveal.getCurrentSlide().querySelectorAll('.ffstep'),e.fragment)+1;}
Reveal.on('fragmentshown',function(e){if(e.fragment.classList.contains('ffstep'))post(pos(e)+1);});
Reveal.on('fragmenthidden',function(e){if(e.fragment.classList.contains('ffstep'))post(pos(e));});

(function(){var tm=null;document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button.playclip[data-prog]');if(!b)return;if(tm){clearInterval(tm);tm=null;}
setTimeout(function(){var au=document.getElementById('au_'+b.dataset.clip);if(!au)return;var f=b.querySelector('.pfill'),t=b.querySelector('.ptime');
document.querySelectorAll('button.playclip[data-prog] .pfill').forEach(function(x){if(x!==f)x.style.width='0';});
tm=setInterval(function(){var d=au.duration||0,c=au.currentTime||0;if(d)f.style.width=(100*c/d).toFixed(1)+'%';var r=Math.max(0,d-c);t.textContent=d?(Math.floor(r/60)+':'+('0'+Math.floor(r%60)).slice(-2)):'';if(au.ended){f.style.width='100%';clearInterval(tm);tm=null;}},120);},60);},true);})();
})();
(function(){var st=0,run=false;
function step(now){var sl=window.Reveal&&Reveal.getCurrentSlide(),svg=sl&&sl.querySelector('svg.fgmap'),w=svg&&svg.querySelector('.fgwrap');
if(!svg||!w.classList.contains('visible')){st=0;requestAnimationFrame(step);return;}
var D=svg._d||(svg._d=JSON.parse(svg.getAttribute('data-fg')));if(!st)st=now;var T=7000,H=1800,e=(now-st)%(T+H),f=Math.min(e/T,1),n=D.p.length-1,u=f*n,i=Math.floor(u),r=u-i,j=Math.min(i+1,n);
function lerp(a,b){return [a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r];}
var P=lerp(D.p[i],D.p[j]),Lp=lerp(D.l[i],D.l[j]),q=function(id){return svg.querySelector('#'+id);};
q('fgcloud').setAttribute('transform','translate('+P[0]+','+P[1]+')');
[D.J,D.F].forEach(function(C,k){var l=q('fgl'+k);l.setAttribute('x2',P[0]);l.setAttribute('y2',P[1]);var d=q('fgd'+k);d.setAttribute('x',(C[0]+P[0])/2);d.setAttribute('y',(C[1]+P[1])/2-8);});
q('fgtrail').setAttribute('points',D.p.slice(0,i+1).map(function(x){return x.join(',');}).join(' ')+' '+P.join(','));
q('fgloss').setAttribute('points',D.l.slice(0,i+1).map(function(x){return x.join(',');}).join(' ')+' '+Lp.join(','));
var dot=q('fgdot');dot.setAttribute('cx',Lp[0]);dot.setAttribute('cy',Lp[1]);
q('fgt').textContent='FusionGAN, t = '+Math.round(u*10);q('fgend').setAttribute('opacity',f>.85?Math.min(1,(f-.85)/.1):0);
requestAnimationFrame(step);}
requestAnimationFrame(step);})();

</script>
'''
tail = tail.replace('</body>', '<script src="figs/cover-eeg.js?v=' + _ver('cover-eeg.js') + '"></script>\n<script src="figs/dementia-anim.js?v=' + _ver('dementia-anim.js') + '"></script>\n' + FFJS + ANIMJS + PZJS + KJS + LJS + '<script src="figs/wb3d-music.js?v=' + _ver('wb3d-music.js') + '"></script>\n</body>', 1)
tail = tail.replace("var CHN={'0':'Overview','1':'Part 1. Language','2':'Part 2. Music','3':'Part 3. Beyond','4':'Close'};", "var CHN={'0':'Opening','2':'Part 1. Read','3':'Part 2. Model','4':'Part 3. Write','5':'Close'};", 1)
tail = tail.replace("Reveal.configure({keyboard:{27:function(){toggle();}", "window.toggleGrid=toggle;Reveal.configure({keyboard:{27:function(){toggle();}", 1)
assert 'window.toggleGrid' in tail and "'5':'Close'" in tail
GRIDBTN = ('<button id="gridbtn" aria-label="All slides" onclick="window.toggleGrid&&window.toggleGrid()" '
           'style="position:fixed;left:10px;bottom:30px;z-index:40;width:44px;height:44px;border:0;border-radius:8px;background:rgba(31,30,27,.06);'
           'color:#5F5D50;font-size:22px;line-height:44px;cursor:pointer;opacity:.55;touch-action:manipulation">&#9638;</button>\n'
           '<style>#gridbtn:hover{opacity:1}body.on-title #gridbtn,body.thumbs #gridbtn,body.fulldemo-on #gridbtn{display:none}</style>\n')
tail = tail.replace('<div id="footer">', GRIDBTN + '<div id="footer">', 1)
LOGO = '<img id="ritlogo" src="figs/rit_logo_full.svg" alt="RIT" style="position:fixed;top:14px;right:26px;height:20px;z-index:25;opacity:.9;pointer-events:none;transition:opacity .3s">\n<style>body.on-title #ritlogo,body.thumbs #ritlogo,body.fulldemo-on #ritlogo{opacity:0 !important}</style>\n'
tail = tail.replace('<div id="footer">', LOGO + '<div id="footer">', 1)
html = head + '\n\n' + body + '\n\n</div></div>\n' + tail
_txt = re.sub(r'&[#a-z0-9]+;', '', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', '', body, flags=re.S)))
bad = [c for c in '—–;' if c in _txt]
open(os.path.join(DECK, 'index.html'), 'w').write(html)
print(len(S), 'main slides', '| style check:', 'dash or semicolon found ' + str(bad) if bad else 'ok')
