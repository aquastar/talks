"""Cover thumbnail without a browser: rebuild the HTML cover as SVG (same sizes as the CSS), draw one frame of the
live attractor from demos.js through the scratch canvas recorder, save 1280x720 PNG and 640x360 WebP.
usage: make_thumb.py RENDER_PY OUT_PNG OUT_WEBP   (RENDER_PY provides demo_png, see the session scratchpad render3.py)"""
import sys, os, io, html
import cairosvg
from PIL import Image, ImageFont
render_py, out_png, out_webp = sys.argv[1:4]
DECK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.argv = ['x', DECK, '/tmp/unused']
exec(open(render_py).read().split('parts = page.split')[0])
BG, INK, INK2, ACC = '#FBFAF7', '#1F1E1B', '#5F5D50', '#F76902'
F = 'ETBembo'
fnt = ImageFont.truetype(os.path.expanduser('~/.local/share/fonts/etbook-roman-lf.ttf'), 36)
def wrap(s, w):
    out, cur = [], ''
    for t in s.split():
        if fnt.getlength((cur + ' ' + t).strip()) > w: out.append(cur); cur = t
        else: cur = (cur + ' ' + t).strip()
    return out + [cur]
y = 110
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="720" font-family="{F}">',
       f'<rect width="1280" height="720" fill="{BG}"/>',
       f'<text x="64" y="{y}" font-size="14" fill="{INK2}" letter-spacing="2.2">IEEE BIBM 2026 · SESSION S3, BIOMEDICAL SIGNAL ANALYSIS</text>']
y = 175
svg.append(f'<text x="64" y="{y}" font-size="36" fill="{INK}">KSNet: Learning Interpretable</text>')
y = 310
svg.append(f'<text x="58" y="{y}" font-size="150" fill="{ACC}">Koopman</text>')
y = 384
for ln in ['Spectral Representations for', 'EEG Seizure Prediction']:  # balanced, as text-wrap:balance does in the browser
    svg.append(f'<text x="64" y="{y}" font-size="36" fill="{INK}">{html.escape(ln)}</text>'); y += 43
svg.append(f'<rect x="64" y="{y - 10}" width="120" height="3" fill="{ACC}"/>')
y += 40
svg.append(f'<text x="64" y="{y}" font-size="21" font-weight="700" fill="{INK}">Siji Chen, Yanshen Sun, Zhiqian Chen, Chang-Tien Lu</text>')
svg.append(f'<text x="64" y="{y + 30}" font-size="21" fill="{INK2}">Presented by Zhiqian Chen</text>')
ly = y + 62
svg.append(f'<image x="64" y="{ly}" width="236" height="46" xlink:href="file://{DECK}/figs/logos/virginia-tech.svg" preserveAspectRatio="xMinYMid meet"/>')
svg.append(f'<image x="336" y="{ly + 3}" width="289" height="40" xlink:href="file://{DECK}/figs/logos/rit.svg" preserveAspectRatio="xMinYMid meet"/>')
for k, ln in enumerate(['Real EEG, 10 s before to 10 s after onset, plotted against its own past.', 'Gray: the brain before onset. Orange: the seizure takes over.']):
    svg.append(f'<text x="770" y="{654 + k * 22}" font-size="15" fill="{INK2}">{ln}</text>')
svg.append('</svg>')
png = cairosvg.svg2png(bytestring='\n'.join(svg).encode(), unsafe=True)
im = Image.open(io.BytesIO(png)).convert('RGBA')
im.alpha_composite(demo_png('attractor', 510, 580, -1, 420), (750, 56))
im = im.convert('RGB'); im.save(out_png)
im.resize((640, 360), Image.LANCZOS).save(out_webp, 'WEBP', quality=88)
print('ok', y)
