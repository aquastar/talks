"""KSNet talk, IEEE BIBM 2026, Session S3, Wed Dec 2 10:40. Builds ../index.html.

usage: ~/venvs/slides/bin/python -I src/build.py   (from the deck folder)
v2 (2026-11-26): real EEG, found photos, covers and paper pages, verified quotes (src/quotes.json),
live canvas demos (demos.js). Slides are inline SVG on a 1180 by 470 drawing, house style v2.
Numbers: paper Table I and II, and our follow up runs in aquastar/zhiqian-knowledge-base
(papers/ksnet-talk-findings.md points to every run folder). Image credits: figs/ASSETS.md.
"""
import math, os, re, html, json, math, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.dirname(HERE)
URL = 'https://aquastar.github.io/talks/koopman-seizure/2026-12-02-bibm-dallas/'

BG = '#FBFAF7'; INK = '#1F1E1B'; INK2 = '#5F5D50'; LINE = '#7C878E'; AXIS = '#ACA39A'; RULE = '#D7D2CB'; GROUP = '#F1EDE7'
ACC = '#F76902'; ACC_T = '#C45200'; TINT = '#FAD6BA'; SLATE = '#4C5B66'; FAIL = '#DA291C'; KEYBG = '#FDEFE3'; REF = '#A39E93'
FONT = 'et-book,Georgia,serif'
Q = json.load(open(os.path.join(HERE, 'quotes.json')))
MISSING = []

# ---------------- svg helpers ----------------
def esc(s):
    return html.escape(str(s), quote=False)

def T(x, y, s, size=18, w=400, fill=INK, a='start', extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" {extra}>{s}</text>'

def TI(x, y, s, size=18, fill=INK, a='start'):
    return T(x, y, s, size, 400, fill, a, 'font-style="italic"')

def R(x, y, w, h, fill=GROUP, rx=3, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'

def L(x1, y1, x2, y2, col=AXIS, sw=1, extra=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" {extra}/>'

def C(x, y, r, fill=INK2, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'

def P(d, col=INK2, sw=1.5, fill='none', extra=''):
    return f'<path d="{d}" stroke="{col}" stroke-width="{sw}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def F(i, inner):
    return f'<g class="fragment" data-fragment-index="{i}">{inner}</g>'

def arrow(x1, y1, x2, y2, col=INK2, sw=1.5, mk='ah'):
    return L(x1, y1, x2, y2, col, sw, f'marker-end="url(#{mk})"')

DEFS = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{INK2}"/></marker>'
        f'<marker id="aho" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker></defs>')

def SVG(inner, h=470):
    return f'<svg class="fig" viewBox="0 0 1180 {h}" width="1180" height="{h}" font-family="{FONT}">{DEFS}{inner}</svg>'

def kw(s):
    return f'<tspan font-weight="600" fill="{ACC_T}" font-style="normal">{s}</tspan>'

def keybox(x, y, w, text, size=21):
    return R(x, y, w, 48, KEYBG, 3) + R(x, y, 7, 48, ACC, 0) + T(x + 24, y + 31, text, size, 400, INK)

def bignum(x, y, num, line1, line2='', size=44, col=INK):
    out = T(x, y, num, size, 400, col) + L(x, y + 10, x + size * len(num) * 0.42, y + 10, ACC, 3)
    out += T(x, y + 36, line1, 16, 400, INK2)
    if line2:
        out += T(x, y + 56, line2, 16, 400, INK2)
    return out

_clip = [0]
def IMG(x, y, w, h, src, rx=3, frame=True, align='xMidYMid', fit='slice'):
    if not os.path.exists(os.path.join(DECK, src)):
        MISSING.append(src)
        return R(x, y, w, h, GROUP, rx) + T(x + w / 2, y + h / 2 + 4, os.path.basename(src), 11, 400, INK2, 'middle')
    _clip[0] += 1
    cid = f'clp{_clip[0]}'
    out = (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
           f'<image href="{src}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{align} {fit}" clip-path="url(#{cid})"/>')
    if frame:
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{RULE}" stroke-width="1"/>'
    return out

def has(src):
    return os.path.exists(os.path.join(DECK, src))

def person(x, y, d, src, name, line2='', a='start'):
    """photo with a two line caption to its right"""
    return IMG(x, y, d, d, src, 4) + T(x + d + 12, y + d / 2 - 2, name, 16, 600, INK) + (T(x + d + 12, y + d / 2 + 18, line2, 14, 400, INK2) if line2 else '')

def quote(x, y, lines, who, size=21, lh=None, col=INK):
    """lines: list of strings, may contain kw() spans. Opening mark hangs in the margin."""
    lh = lh or size * 1.32
    out = T(x - 6, y + size * 0.55, '“', size * 2.2, 400, ACC, 'end', 'opacity="0.55"')
    for k, s in enumerate(lines):
        out += T(x, y + k * lh, s, size, 400, col, 'start', 'font-style="italic"')
    out += T(x, y + len(lines) * lh + 4, who, 14.5, 400, INK2)
    return out

def hbar(x, y, label, v, vmin, vmax, w, col, bold=False, note='', lw=330, h=26, val=None, size=17):
    bw = ((val if val is not None else v) - vmin) / (vmax - vmin) * w
    out = T(x + lw - 14, y + h * 0.72, label, size, 600 if bold else 400, INK, 'end')
    out += R(x + lw, y, max(bw, 2), h, col, 2)
    out += T(x + lw + bw + 10, y + h * 0.72, f'{v:.2f}' if isinstance(v, float) else str(v), size, 600 if bold else 400, INK)
    if note:
        out += T(x + lw + bw + 62, y + h * 0.72, note, 14.5, 400, INK2)
    return out

def axis_ticks(x0, y0, w, vmin, vmax, ticks, h=0, label=''):
    out = L(x0, y0, x0 + w, y0, AXIS, 1)
    for t in ticks:
        tx = x0 + (t - vmin) / (vmax - vmin) * w
        out += L(tx, y0, tx, y0 + 5, AXIS, 1) + T(tx, y0 + 22, f'{t:g}', 14.5, 400, INK2, 'middle')
        if h:
            out += L(tx, y0 - h, tx, y0, RULE, 1)
    if label:
        out += T(x0 + w, y0 + 44, label, 14.5, 400, INK2, 'end')
    return out

def demo(name, x, y, w, h):
    """live canvas, positioned in drawing coordinates (svg origin is at 50,168 on the slide)"""
    return f'<div class="demo" data-demo="{name}" style="left:{50 + x}px;top:{168 + y}px;width:{w}px;height:{h}px"></div>'

def bl(y, text, col=INK, w=400, x=700):
    """one line bullet in the right column, must fit 420 px"""
    return C(x + 5, y - 5, 3.2, AXIS if col != ACC_T else ACC) + T(x + 18, y, text, 16, w, col)

def steps(n):
    return ''.join(f'<span class="fragment stepper" data-fragment-index="{i}"></span>' for i in range(n))

# ---------------- section ----------------
SLIDES = []
TITLES = []
STATUS = {'pub': 'BIBM 2026 paper', 'prog': 'In progress', 'pre': 'Exploratory, post hoc'}

def slide(title, svg, mark='', status='', ref='', notes='', cls='', html_=''):
    st = f'<span class="status">Our work · {STATUS[status]}</span>' if status else ''
    mk = f'<span class="mark">{mark}</span>' if mark else ''
    rf = f'<div class="ref">{ref}</div>' if ref else ''
    nt = f'<aside class="notes">{notes}</aside>' if notes else ''
    c = f' class="{cls}"' if cls else ''
    title, _, sub = title.partition(' | ')
    sb = f'<div class="sub">{sub}</div>' if sub else ''
    TITLES.append(title)
    SLIDES.append(f'<section{c}>{mk}<h2>{title}</h2>{sb}{st}{svg}{html_}{rf}{nt}</section>')

def bslide(title, svg, ref='', notes='', status=''):
    st = f'<span class="status">Our work · {STATUS[status]}</span>' if status else ''
    rf = f'<div class="ref">{ref}</div>' if ref else ''
    nt = f'<aside class="notes">{notes}</aside>' if notes else ''
    return f'<section><span class="mark">Backup</span><h2>{title}</h2>{st}{svg}{rf}{nt}</section>'

# =====================================================================
exec(open(os.path.join(HERE, 'part1.py')).read())  # cover to KSNet overview, 8 slides

# 7. results and spectra (one slide)
g = ''
rows_c = [('SVM', 0.50, 0.63), ('DNN', 0.53, 0.61), ('LSTM', 0.54, 0.67), ('CNN-LSTM', 0.61, 0.77), ('EEGNet', 0.63, 0.73), ('ResNet', 0.64, 0.80),
          ('EEG Conformer', 0.65, 0.73), ('ST-GCN', 0.66, 0.68), ('DeepConvNet', 0.68, 0.71), ('ShallowConvNet a', 0.80, 0.85), ('ShallowConvNet b', 0.80, 0.82), ('KSNet', 0.87, 0.90)]
g += T(0, 14, 'AUC of all 11 baselines and KSNet (Table I)', 15, 400, INK2)
g += T(265, 38, 'CHB-MIT', 15, 600, INK, 'middle') + T(415, 38, 'SIENA', 15, 600, INK, 'middle')
for k, (lab, a, b) in enumerate(rows_c):
    y = 48 + k * 24; ks = lab == 'KSNet'
    g += T(180, y + 16, lab, 15, 600 if ks else 400, INK, 'end')
    for j, v in enumerate((a, b)):
        bw = (v - 0.4) / 0.6 * 110
        g += R(200 + j * 150, y + 3, bw, 17, ACC if ks else AXIS, 2) + T(206 + j * 150 + bw, y + 16, f'{v:.2f}', 13.5, 600 if ks else 400, INK)
g += T(0, 362, 'Setting: 10 s segments, 50 pre-ictal and 50 inter-ictal per patient,', 16, 400, INK)
g += T(0, 384, 'split 5 fold over segments, so every patient is in training and test.', 16, 400, INK)
# spectra redrawn, shown as persistence |λ| = exp(decay rate × Δt), Δt = 1/256 s
fq = [4, 12, 20, 28, 36, 44, 52, 60, 68, 76, 84, 92, 100, 108, 116, 124]
pre = [-93, -17, -4, -15, -31, -10, -65, -38, -12, -2, -8, -13, -19, -24, -30, -35]
inter = [-59, -8, -5, -58, -35, -18, -55, -30, -6, -17, -120, -170, -222, -226, -229, -232]
pre = [math.exp(v / 256) for v in pre]; inter = [math.exp(v / 256) for v in inter]
X0, Y0, W, H = 640, 50, 360, 250
def px_(f): return X0 + (f - 4) / 120 * W
def py_(v): return Y0 + (1.0 - v) / 0.6 * H
sp = T(X0 - 40, 14, 'What K learned: one model trained per phase (CHB-MIT)', 15, 400, INK2)
for v in (1.0, 0.8, 0.6, 0.4):
    sp += L(X0, py_(v), X0 + W, py_(v), RULE, 1) + T(X0 - 10, py_(v) + 5, f'{v:.1f}', 13.5, 400, INK2, 'end')
for f in (4, 28, 52, 76, 100, 124):
    sp += T(px_(f), Y0 + H + 22, f'{f}', 13.5, 400, INK2, 'middle')
sp += T(X0 + W / 2 - 100, Y0 + H + 46, 'frequency', 16, 700, SLATE) + T(X0 + W / 2 - 30, Y0 + H + 46, 'of each mode (Hz)', 14, 400, INK2) + T(X0 - 40, Y0 - 12, 'persistence', 16, 700, ACC_T) + T(X0 + 36, Y0 - 12, 'share kept per step', 13.5, 400, INK2)
sp += R(px_(76), Y0, px_(124) - px_(76), H, '#000', 0, 'fill-opacity="0.04"')
sp += P('M' + ' L'.join(f'{px_(f):.1f},{py_(v):.1f}' for f, v in zip(fq, inter)), INK2, 2) + T(px_(124) + 8, py_(inter[-1]) - 4, 'inter-ictal', 15, 400, INK2) + T(px_(124) + 8, py_(inter[-1]) + 14, 'away from seizures', 13, 400, INK2)
sp += P('M' + ' L'.join(f'{px_(f):.1f},{py_(v):.1f}' for f, v in zip(fq, pre)), ACC, 2.5) + T(px_(124) + 8, py_(pre[-1]) - 4, 'pre-ictal', 15, 600, ACC_T) + T(px_(124) + 8, py_(pre[-1]) + 14, 'before a seizure', 13, 400, ACC_T)
sp += T(px_(100), py_(0.62), 'above 76 Hz: inter-ictal', 14, 400, INK2, 'middle') + T(px_(100), py_(0.62) + 18, 'modes fade much faster', 14, 400, INK2, 'middle')
sp += T(X0 - 40, Y0 + H + 74, 'The same two numbers per eigenvalue as on the circle: radius and angle', 14, 400, INK2)
g += F(0, sp)
g += F(1, keybox(0, 410, 1120, f'Also in the paper, a new patient held out entirely: AUC {kw("0.48 and 0.57")}, near chance.'))
slide('In the paper, KSNet scored highest on a segment split | The same patients appear in training and test, the easiest setting', SVG(g), mark='Results', status='pub',
      ref='Chen, Sun, Chen, Lu, KSNet, IEEE BIBM 2026, Table I, Table II, Fig. 3 (curves redrawn, decay rate shown as persistence)',
      notes=withbg('The results in the paper. Eleven baselines and KSNet. Under our setting KSNet has the highest AUC, 0.87 on CHB-MIT and 0.90 on SIENA, against 0.80 and 0.85 for the best baseline, ShallowConvNet. But be clear about the setting. We cut the recordings into ten second segments and split the segments five fold at random. So every patient, and often the same hour of recording, is in both training and test. That is the easiest setting there is. Click: what K learned. Remember the two numbers of every eigenvalue, its frequency and its persistence. Here they are for every mode of K. We trained one model only on pre-ictal segments and one only on inter-ictal ones, and compared the persistence of their modes by frequency. Above 76 hertz the inter-ictal modes fade much faster. So the two phases do leave different dynamics in K. Click: the paper also reports the hard setting. Hold out a whole patient, train on the others: AUC 0.48 and 0.57, near chance. That number is what the rest of this talk is about.',
      ['设置（他问过）：论文用的是最宽松的设置。每个病人随机抽 100 个 10 秒片段（50 个发作前、50 个发作间期），片段级 5 折交叉验证，训练、验证、测试约 8:1:1。同一个病人的片段同时出现在训练和测试里，相邻片段可能来自同一小时的录音，所以很容易“认出录音”而不是认出发作前状态。不是按病人划分。',
       '11 个基线：Table I 里全部 11 个，CNN-LSTM、DNN、DeepConvNet、EEGNet、LSTM、ResNet、ShallowConvNet（两个实现，a 是 Schirrmeister 原版 [5]，b 是 [19] 的实现）、ST-GCN、SVM、EEG Conformer。之前的页面只画了 5 个，现在全部画出。标题不再说 beat，只说在这个设置下分数最高。',
       '术语（他问过）：pre-ictal = 发作前（论文定义：发作开始前 30 分钟内的片段），inter-ictal = 发作间期（论文定义：距上一次发作至少 30 分钟、距下一次发作至少 1 小时）。注意论文的发作间期定义比后面严格测试（4 小时）宽松，ictal = 发作中。这页不涉及发作中。图上灰线 inter-ictal 是平常状态，橙线 pre-ictal 是发作前。持续度和衰减率方向相反：衰减越快，持续度越低，|λ| = exp(衰减率 × Δt)，衰减率是负数。所以 76 Hz 以上灰线低 = 平常状态的高频模式很快消失，橙线高 = 发作前这些高频模式保持得更久。',
       '频率怎么算（他问过）：K 是 16 × 16 的实矩阵，每一步对应一个采样点，Δt = 1/256 秒。对每个特征值 λ：连续时间特征值 μ = log(λ) / Δt（主值对数）。频率 f = |Im μ| / 2π = |λ 的角度| × 256 / 2π Hz，所以角度 π 对应 128 Hz（奈奎斯特上限），角度 π/4 对应 32 Hz。衰减率 = Re μ = ln|λ| × 256（每秒），持续度 = |λ| = exp(衰减率 / 256)。K 是实矩阵，复特征值成对出现（共轭），一对共享同一个频率。实特征值频率为 0（正）或 128 Hz（负）。然后把 6 折、每折 16 个模式全部汇总，按 8 Hz 一格分到 0 到 128 Hz 的 16 格里，每格取平均。论文原话强调：这是潜空间模式的频率，编码器是非线性的，所以不一定等于脑电里同频率的活动。',
       '频率上的几个规律（他问过）：(1) 76 Hz 以上发作间期模型的模式持续度从约 0.93 掉到 0.40，发作前模型保持在 0.87 以上，这是图上最大的差别。SIENA 上差别在 28 Hz 以下和 76 到 92 Hz。(2) 两个模型在 12 到 20 Hz（beta）和 68 到 76 Hz 都有持续度接近 1 的峰，说明这些频段的模式在两种状态下都很持久。(3) 4 Hz 一格两者都最低（约 0.70 和 0.79），慢波模式消失得快。(4) 录音没有滤波，包含 60 Hz 工频（CHB-MIT 在美国），但 60 Hz 一格并不突出，这也说明潜空间频率不等于信号频率。',
       '一个快速核对（2026-12-01，我们自己做的，不在论文里）：直接看原始脑电 65 到 110 Hz 的功率，按论文的标签定义，CHB-MIT 23 人里 78% 发作前更高（平均 AUC 0.58），和图 3 的方向一致。但发作间期片段更多在夜里（42% 对 26%），而高频功率夜里低（睡眠时肌电少，相关 −0.45）。按钟点校正后，平均 AUC 掉到 0.51。所以高频差别很可能大部分来自睡眠和觉醒，也就是肌电，而不是发作前的大脑变化。头皮脑电 70 Hz 以上本来就主要是肌电。这正好接到下一页：片段划分下，时间信息会混进结果。被问到高频的生物学意义时可以这样回答。',
       '右图是什么（他问过）：论文图 3。做法：只用发作前片段训练一个 KSNet，只用发作间期片段训练另一个（这时没有分类任务，只有重建和预测），然后把两个模型的 K 的特征值都换算成频率和衰减率，按 8 Hz 一格分 16 格，对比每格的平均值。原图纵轴是衰减率 Re μ，这里按 |λ| = exp(Re μ / 256) 换成每步的持续度，和前面统一用语。结论：76 Hz 以上发作间期模型的模式衰减得快得多（持续度低），发作前的模式更持久。注意这是潜空间模式的频率，不是脑电本身的频率，而且是各折汇总后的定性比较。',
'潜空间频率有没有物理含义（他问过，诚实回答）：有一半。有的一半：时间是真的，K 每乘一次走 1 个采样 = 1/256 秒，所以“20 Hz 的模式”确实是每秒转 20 圈、持续度确实是每 3.9 毫秒保留多少，这是真实的时间尺度。没有的一半：转的不是脑电电压，而是编码器学出来的非线性坐标。非线性会搬动频率，比如把一个 10 Hz 的信号平方，就出现 20 Hz 和 0 Hz，所以潜空间的 20 Hz 不对应脑电的 beta 频带。论文原文也说 “distinct from the signal frequency of the EEG”。旁证：录音里有 60 Hz 工频，但 60 Hz 那一格并不突出。还有两条要小心：一，右图是两个分开训练的模型，编码器不同，坐标系不同。特征值对线性换坐标不变，对不同的非线性编码器就不保证，所以两条线只能定性比较。二，我们自己核对过，原始脑电 65 到 110 Hz 的差别按钟点校正后 AUC 从 0.58 掉到 0.51，大部分可能是睡眠和觉醒带来的肌电差别。怎么让它更有物理意义（未来工作，可以口头提）：把每个模式单独经过解码器 ψ 变回脑电，看它在哪些通道、像什么波形；或者约束编码器接近线性，让潜空间频率和脑电频带对齐；或者和直接在原始脑电上做的 DMD 频率对照。一句话：频率是真实的时间尺度，但还不是可以对应到脑区或频带的生理量。',
       'LOPO（论文 Table II）：每次留出一个病人，用其他病人训练。AUC CHB-MIT 0.48 ± 0.06，SIENA 0.57 ± 0.16，接近随机。召回高于特异度，说明对新病人倾向于都判成发作前。论文自己的结论是 KSNet 主要依赖病人内部的模式。',
       '模式选择的消融（不在页面上）：加模式选择后 F1 从 0.69 到 0.81（CHB-MIT）、0.72 到 0.82（SIENA）。KSNet* 是只做 1 步预测的版本，AUC 0.86 和 0.90，多步（H = 3）稍好。']))

# 8. live demo: a clock that never sees EEG
g = ''
g += F(3, keybox(0, 410, 1120, f'A predictor must beat its own {kw("fake seizure times")}. A clock cannot.'))
B_CLOCK = bslide('A clock alone can look like a seizure predictor, simulated', SVG(g) + demo('leak', 0, 0, 1130, 395) + steps(3),
      ref='Simulation computed live: 4 days of 5 min segments, 8 seizures mostly at night, a nearest neighbor model on time only',
      notes='A thought experiment, computed live. Four days of recording cut into five minute segments, eight seizures, most at night. The model never sees EEG, only when each segment was recorded. Click: shuffle the segments at random into train and test, the usual practice. AUC about 1.0, because every test segment has training neighbors from the same seizure. Click: train only on the past. It collapses to chance. Click: give it the hour of the day instead. Now 0.61, it looks like a weak predictor. Click: move every seizure by a whole day. It scores the same. That is a shortcut, not a predictor.')

# 9. new study design: from a segment split to patient-wise forecasting
g = ''
NCL, SW_, SH_ = 40, 740 / 40, 34
SZ_ = [9, 24, 35]
import random as _rnd
_r = _rnd.Random(7); TESTA = {k for k in range(NCL) if _r.random() < 0.25}
def strip(y, is_test, now=None):
    o = ''
    for k in range(NCL):
        x = k * SW_
        o += R(x + 1, y, SW_ - 2, SH_, '#FFFFFF' if is_test(k) else AXIS, 2, f'stroke="{ACC}" stroke-width="1.6"' if is_test(k) else '')
    for z in SZ_:
        o += L(z * SW_, y - 10, z * SW_, y + SH_ + 4, FAIL, 2.2)
    return o
# row A: the paper
g += T(0, 14, 'In the paper: segment split', 19, 600, INK) + T(290, 14, 'clips of one patient shuffled into training and test', 15.5, 400, INK2)
g += strip(40, lambda k: k in TESTA)
g += T(SZ_[0] * SW_ + 6, 36, 'seizure', 13.5, 400, FAIL) + T(0, 96, 'one patient’s recording, time', 14, 400, INK2) + arrow(200, 92, 260, 92, INK2, 1.3)
g += R(500, 86, 13, 13, AXIS, 2) + T(520, 97, 'training clip', 14, 400, INK2) + R(620, 86, 13, 13, '#FFFFFF', 2, f'stroke="{ACC}" stroke-width="1.6"') + T(640, 97, 'test clip', 14, 400, INK2)
g += T(800, 50, '0.98', 50, 400, INK) + T(800, 76, 'AUC of a clock with no EEG', 15.5, 400, INK) + T(800, 96, 'a test clip’s neighbors give it away', 14.5, 400, INK2)
# row B: the new design
rowB = T(0, 164, 'New: patient-wise, forward in time', 19, 600, ACC_T) + T(340, 164, 'learn from this patient’s past, warn before the next seizure', 15.5, 400, INK2)
rowB += strip(190, lambda k: k >= 26)
rowB += L(26 * SW_, 178, 26 * SW_, 240, INK, 1.5, 'stroke-dasharray="4 3"') + T(26 * SW_, 256, 'now', 14, 600, INK, 'middle')
rowB += T(13 * SW_, 256, 'train', 14, 400, INK2, 'middle') + T(33 * SW_, 256, 'test', 14, 400, ACC_T, 'middle')
g += F(0, rowB)
g += F(1, T(800, 200, '0.56', 50, 400, INK) + T(800, 226, 'the same clock', 15.5, 400, INK) + T(800, 246, 'every method we tried: 0.48 to 0.64', 14.5, 400, INK2))
g += F(2, keybox(0, 330, 1120, f'This is how a warning device works: {kw("one patient, learning from their own past")}') +
       T(0, 400, 'Also new: seizures at least 4 h apart, a warning 5 to 35 min ahead, and every method must score worse on fake seizure times.', 15.5, 400, INK2))
slide('From a segment split to forecasting each patient’s future | The new study design, after the paper', SVG(g), mark='After the paper', status='prog',
      ref='Our follow up, 17 CHB-MIT, 73 SeizeIT2, 13 SWEC patients, preregistered, details in backup',
      notes=withbg('After the paper we changed the question. In the paper, the clips of each patient were shuffled into training and test. So a test clip almost always has training clips from the same hour right next to it. A model that only knows the time of day and the place in the file, no EEG at all, scores 0.98. Click: the new design. One patient at a time, learn only from the past, and warn before the next seizure. Click: the same clock falls to 0.56, and every method we tried lands between 0.48 and 0.64. Click: this is how a real warning device would be used. So the question for the rest of the talk is where Koopman still helps under this design.',
      ['这页想干什么（他问过）：承上启下，也是新研究设计的起点。上一页论文结果是片段划分，最后点出论文自己的 LOPO 0.48 和 0.57。这页说明我们论文之后换了问题：从片段划分换成按病人、按时间往前预测。理由两条：片段划分会作弊（不看脑电的时钟 0.98），而且真实的预警设备就是对一个病人、用他过去的数据预测他下一次发作。',
       '上面一行（论文的做法）：一个病人的录音切成很多片段，随机分到训练和测试（白框橙边是测试片段）。测试片段两边几乎都是训练片段，来自同一小时。所以只用“几点钟、在文件里的位置”两个数、完全不看脑电的最近邻模型，CHB-MIT 上 AUC 0.981（SIENA 0.883），比论文 KSNet 的 0.87 还高。',
       '下面一行（新做法）：按病人分别建模，在同一个病人内部按时间顺序，只用“现在”之前的数据训练，预测之后的发作，每次发作后重新拟合（walk forward）。同一个时钟模型掉到 0.564。所有方法（频带功率、CNN、基础模型 CBraMod、Koopman）在三个数据集上都在 0.48 到 0.64 之间，没有处处最好的方法。具体表格在这页下面的备用页。',
       '是不是每个病人一个模型（他问过）：是，而且不止一个。每个病人在自己的时间线上 walk forward，每次发作后用到目前为止的数据重新训练，所以一个病人有好几个模型（每个窗口一个）。第一次发作之前没法训练，所以至少要有 2 次相隔 4 小时以上的发作才能评估。CNN 每个病人每个窗口都在 GPU 上重训。foundation model 是共享的冻结编码器，每个病人只训练上面一个小的逻辑回归。我们的特征模型额外叠加一个只用其他病人训练的先验，但从不使用测试病人的未来数据。代价：发作少的病人训练数据很少，这正是第 14 页“发作越少，Koopman 帮助越大”的背景。',
       '为什么不是 LOPO（留一个病人出去）：我们也试过跨病人，无模型特征 LOPO 只有 0.53，而且光凭特征就能 42% 认出是哪个病人（随机 4%），说明病人之间差异太大。真实设备也是为每个病人单独校准的，所以选了病人内部按时间预测。',
       '底部那行规则：发作至少相隔 4 小时才算独立发作（避免一串发作被算多次），预警窗口在发作前 5 到 35 分钟（SPH 5 分钟，SOP 30 分钟），校准用留出数据，最后加假发作时间检验（Andrzejak 2003）：把发作时间整天平移，真的预测器在假时间上应该变差，靠昼夜节律的模型不会变差。',
       '图里的片段是示意，不是真实数据。数字都是论文之后的跟进实验，不在论文里，标了 In progress。备用页：逐步变严的表、时钟模拟、假发作时间抓出的三个捷径、严格测试完整表。']))

# 10. the strict test and what it caught
g = ''
steps_ = [('Train on the past only', 'refit after each seizure'), ('Seizures 4 h apart', 'warn 5 to 35 min ahead'),
          ('Held out calibration', 'never trained on'), ('Fake seizure times', 'onsets moved by whole days')]
for k, (a, b) in enumerate(steps_):
    x = k * 285
    g += R(x, 0, 268, 76, GROUP) + R(x, 0, 5, 76, ACC if k == 3 else AXIS, 0) + T(x + 18, 32, a, 17.5, 600, INK) + T(x + 18, 58, b, 14.5, 400, INK2)
g += T(0, 112, 'What it caught, all from methods that looked fine before', 16, 400, INK2)
cards = [('Daily rhythm', 'SWEC, cycle model, intracranial', '0.556', 'real seizures', '0.563', 'fake seizures'),
         ('Recording structure', 'SeizeIT2, a model with no EEG', '0.659', 'real seizures', '0.666', 'fake seizures'),
         ('Calibration leak', 'CHB-MIT, our own baseline', '0.667', 'as first reported', '0.589', 'held out calibration')]
for k, (a, b, v1, l1, v2, l2) in enumerate(cards):
    x = k * 380
    g += F(k, R(x, 128, 360, 158, GROUP) + T(x + 18, 160, a, 18.5, 600, INK) + T(x + 18, 184, b, 14.5, 400, INK2)
           + T(x + 18, 240, v1, 36, 400, INK) + T(x + 18, 266, l1, 14, 400, INK2)
           + T(x + 190, 240, v2, 36, 400, FAIL if k < 2 else INK) + T(x + 190, 266, l2, 14, 400, INK2))
g += F(3, quote(28, 336, Q['andrzejak']['lines'], Q['andrzejak']['who'], 19))
B_FAKE = bslide('Fake seizure times caught three shortcuts', SVG(g), status='prog',
      ref='Andrzejak et al., Phys. Rev. E 2003 | Burrello et al. 2019 (SWEC) | SeizeIT2, OpenNeuro ds005873',
      notes='So we rebuilt the test. Train on the past only. Count seizures at least four hours apart and warn five to 35 minutes ahead. Calibrate on held out data. And Andrzejak 2003: move seizure times by whole days and demand the method does worse. Click: a cycle model on SWEC looked fine at 0.556, but scores 0.563 on fake seizures. Daily rhythm. Click: on SeizeIT2 a model with no EEG reached 0.659, 0.666 on fakes. Recording structure. Click: our own CHB-MIT baseline fell from 0.667 to 0.589 with honest calibration. Click: the rule from 2003, still the right one.')

# 11. honest level
g = ''
cols_ = ['band power', 'CNN', 'foundation model', 'Koopman']
dsets = [('SeizeIT2', '73 patients, behind the ear', [0.613, 0.560, 0.562, 0.621]), ('SWEC', '13 patients, intracranial', [0.523, 0.636, 0.578, 0.533]),
         ('CHB-MIT', '7 patients, scalp', [0.589, 0.483, 0.486, 0.590])]
CX = [470, 640, 810, 980]
g += R(CX[3] - 70, 0, 140, 300, TINT, 3, 'fill-opacity="0.45"')
for j, c in enumerate(cols_):
    g += T(CX[j], 34, c, 17, 600, INK, 'middle')
g += T(CX[2], 56, 'CBraMod, ICLR 2025', 13.5, 400, INK2, 'middle') + T(CX[3], 56, 'DMD eigenvalue', 13.5, 400, INK2, 'middle')
g += L(0, 70, 1110, 70, INK, 1.5)
for k, (name, sub_, vals) in enumerate(dsets):
    y = 112 + k * 72
    g += T(0, y, name, 20, 600, INK) + T(0, y + 22, sub_, 14.5, 400, INK2)
    best = max(range(4), key=lambda j: vals[j]) if k < 2 else -1
    for j, v in enumerate(vals):
        g += T(CX[j], y + 6, f'{v:.2f}', 26, 600 if j == best else 400, INK if j == best else INK2, 'middle')
    if k < 2:
        g += L(0, y + 38, 1110, y + 38, RULE, 1)
g += L(0, 300, 1110, 300, INK, 1.5)
g += T(0, 330, 'Calibrated AUC, 0.5 is chance. Bold: best per dataset. On CHB-MIT only the CNN passes the fake seizure gate, so no winner.', 15.5, 400, INK2)
g += F(1, keybox(0, 400, 1120, f'No method wins everywhere, and the {kw("foundation model")} does not rescue it'))
B_STRICT = bslide('Under the strict test, everything scores 0.48 to 0.64', SVG(g), status='prog',
      ref='Wang et al., CBraMod, ICLR 2025 | our round 11, held out calibration, shared windows and fake seizures',
      notes='The honest level. Three datasets, four kinds of model, one strict test. On SeizeIT2, 73 patients with two channels behind the ear, the Koopman feature is best at 0.62. On SWEC intracranial, the CNN at 0.64. On CHB-MIT nothing is reliably above chance. Click: no method wins everywhere. And the EEG foundation model, which our paper listed as future work, does not rescue it.')

# 12. Koopman as a plug-in
g = ''
CARDS13 = [('2D CNN', 'reads a spectrogram of each 10 s clip', 'after Truong et al. 2018', False),
           ('EEG foundation model', 'CBraMod, ICLR 2025, state of the art', 'pretrained on public EEG, kept frozen', False),
           ('Band power', 'EEG power in 6 frequency bands', 'e.g. alpha = power at 8 to 13 Hz', False),
           ('Koopman feature: DMD', 'top eigenvalue of K fit to 30 min', 'of band power. Not KSNet', True)]
for k, (a_, b_, c_, hot) in enumerate(CARDS13):
    x = k * 285
    g += R(x, 0, 268, 96, TINT if hot else GROUP, 3, 'fill-opacity="0.55"' if hot else '') + R(x, 0, 5, 96, ACC if hot else AXIS, 0)
    g += T(x + 16, 30, a_, 18, 600, ACC_T if hot else INK) + T(x + 16, 56, b_, 14.5, 400, INK) + T(x + 16, 78, c_, 14.5, 400, INK2)
g += T(0, 134, 'SeizeIT2, 73 patients, strict test. Scores are averaged, no weights fitted.', 15, 400, INK2)
rows = [('2D CNN alone', 0.560, AXIS, False), ('2D CNN + foundation model + band power', 0.587, AXIS, False),
        ('2D CNN + foundation model + same feature, no K', 0.571, AXIS, False), ('2D CNN + foundation model + DMD feature', 0.594, ACC, True)]
for k, (lab, v, col, b) in enumerate(rows):
    inner = hbar(0, 150 + k * 40, lab, f'{v:.3f}', 0.45, 0.65, 300, col, b, lw=400, val=v, h=24, size=16)
    g += F(0, inner) if k == 3 else inner
g += axis_ticks(400, 150 + 4 * 40 + 2, 300, 0.45, 0.65, [0.45, 0.5, 0.55, 0.6, 0.65], label='calibrated AUC')
g += F(1, bignum(860, 190, '+2.3%', 'AUC from fitting K itself', '0.571 to 0.594, same input') + T(860, 290, '90% CI +0.4% to +4.1%, preregistered', 14.5, 400, INK2))
g += F(2, keybox(0, 400, 1120, f'DMD does not need to win alone: it {kw("adds")} to a CNN and a foundation model'))
slide('As a plug-in, the Koopman feature still adds | Added to a 2D CNN and an EEG foundation model', SVG(g), mark='Where Koopman helps', status='prog',
      ref='Our round 11, preregistered, development set (these patients were seen in earlier rounds)',
      notes=withbg('Four ingredients. A 2D CNN that reads a spectrogram of each clip. An EEG foundation model, CBraMod from ICLR 2025, the current state of the art, which we keep frozen. Band power, how strong each brain rhythm is. And our Koopman feature. To be clear, this is plain DMD, not KSNet: fit K to the last 30 minutes of band power and take its top eigenvalue. Each system averages calibrated scores, nothing to fit. Click: add the DMD feature to the CNN and the foundation model, 0.594. Compare it with the same input and the same windows but no K, 0.571. Click: fitting K adds 2.3 points of AUC, preregistered. Click: DMD does not need to win alone. Under the strict test, it is the operator, not the learned coordinates, that helps.',
      ['每个病人怎么训练（他问过）：以 CNN 为例。一个病人的录音按时间排好。第 1 次发作之前什么都不做。到第 2 次发作时，用第 2 次发作之前的全部数据训练一个模型，然后用它给第 2 次到第 3 次发作之间的每个片段打分。到第 3 次发作时，用第 3 次之前的全部数据重新训练，再给第 3 次到第 4 次之间打分。以此类推。所以是每发作一次就重训一次，每个病人有好几个模型。所有方法都用同样的切分。',
       '数据怎么接进去：每个 10 秒片段是一个样本。2D CNN 输入这个片段的频谱图（每个通道一张，1 到 128 Hz）。foundation model 输入原始脑电（重采样到 200 Hz），输出 400 维向量，上面接逻辑回归。band power 是每个片段 6 个数（各通道取中位数）。DMD 特征看过去 30 分钟的 band power 序列，每个片段得到主特征值的持续度和频率两个数。',
       'band power 是什么（他问过）：把脑电分成 6 个频率段（0.5 到 4 Hz delta、4 到 8 theta、8 到 13 alpha、13 到 30 beta、30 到 55 低 gamma、65 到 110 高 gamma），算每段的平均功率再取对数，也就是每种节律有多强。脑电里最经典、最常用的特征。',
       '四个组件是什么（他问过）：(1) CNN：Truong 2018 风格，把每个 10 秒片段做对数短时傅里叶谱图（1 秒窗，1 到 128 Hz，去掉工频），输入一个小的 2D CNN，每个病人单独训练，每个 walk forward 窗口重训一次。它是已发表方法里在严格测试下最强的。(2) foundation model：CBraMod（ICLR 2025），在大规模公开脑电 TUEG 上预训练，我们冻结不动，每个片段取 400 维嵌入，再给每个病人训练一个 L1 逻辑回归。(3) band power：6 个频带的对数功率取通道中位数，加上“在本次录音里的时间”，每个病人一个逻辑回归，再叠加一个只用其他病人训练的先验（xstack）。(4) Koopman 特征：见下一条。',
       '我们的 Koopman 在哪儿（他问过）：这里的 Koopman 特征不是 KSNet，是更简单的 DMD。取过去 30 分钟的频带功率轨迹（PCA 到 8 维），拟合一个线性算子，取主特征值的持续度和频率，再和这个病人 2 小时前到 40 分钟前的值比较（相对变化）。它替换上面 band power 模型里的一部分进入组合。KSNet 那种深度版本我们也试过：用 foundation model 的嵌入当坐标再做 DMD（相当于学出来的坐标），比对照低 0.010，判死。这一点被问到要老实说。',
       'same feature, no Koopman（对照）：管道完全一样，同样 30 分钟窗口、同样和 2 小时前比较，只是不拟合算子、不取特征值，直接用频带功率的主成分。Koopman 行减对照行就是“算子本身”的贡献，+0.023。',
       '组合方式：每个组件先在留出数据上校准成百分位分数，然后简单平均，不训练任何权重，避免过拟合。',
       '老实的限制：在 SeizeIT2 上 Koopman 特征单独就有 0.621，比这个大组合 0.594 还高，CNN 和 foundation model 在这里反而拖后腿。所以能说的是“Koopman 加进去有帮助”，不能说“大组合是最好的系统”。这些病人在前几轮用过，是开发集，独立确认要等 TUSZ。']))

# 13. few labels
g = ''
grp = [('only 1 seizure to learn from', 41, [0.571, 0.467, 0.461, 0.519]), ('2 or more seizures', 44, [0.595, 0.557, 0.565, 0.600])]
nm = ['Koopman', 'CNN', 'control feature', 'band power']
for gi, (name, n_, vals) in enumerate(grp):
    x = gi * 570
    inner = T(x, 14, f'{name}, {n_} patients', 18, 600, INK)
    for j, v in enumerate(vals):
        inner += hbar(x - 40, 36 + j * 44, nm[j], v, 0.4, 0.65, 240, ACC if j == 0 else AXIS, j == 0, lw=200)
    inner += axis_ticks(x + 160, 36 + 4 * 44 + 4, 240, 0.4, 0.65, [0.4, 0.5, 0.6])
    g += F(1, inner) if gi == 1 else inner
g += F(2, keybox(0, 300, 1120, f'With one seizure to learn from, Koopman leads the CNN by {kw("0.10")}'))
g += F(3, T(0, 392, 'Why it fits: an eigenvalue relative to the same patient two hours ago has no units and needs almost no labels.', 17, 400, INK)
       + T(0, 420, 'Split after the fact, 11 SWEC patients do not repeat it. Confirmation: HUP Phase II, 42 patients with 2 or more lead seizures.', 15, 400, INK2))
slide('Fewer seizures to learn from, more Koopman helps | Exploratory, the split was made after the fact', SVG(g), mark='Where Koopman helps', status='pre',
      ref='Our analysis of round 11 scores, split after the fact. Confirmation on HUP Phase II (ieeg.org) is being set up',
      notes='The most interesting pattern, flagged as exploratory. Split SeizeIT2 patients by how much the model could learn from. One seizure before testing, 41 patients: Koopman 0.57, the CNN 0.47, below chance. Click: with two or more, the gap closes. Click: one seizure is the common clinical case, a new patient. Click: why it makes sense. An eigenvalue relative to the patient two hours ago has no units and needs almost no labels. We split after seeing the data, so it is a hypothesis, now under test on 42 HUP intracranial patients.')

# 14. critical slowing (open direction)
g = ''
g += IMG(0, 0, 56, 56, 'figs/people/marten-scheffer.jpg', 4) + (IMG(64, 0, 40, 56, Q['books']['scheffer'], 2) if Q['books'].get('scheffer') else '')
g += quote(136, 24, ['Complex dynamical systems … can have tipping points at which a sudden shift to a contrasting dynamical regime may occur.'], Q['scheffer']['who'], 17)
_top = g
g = ''
g += T(660, 118, 'Two long intracranial studies disagree', 18, 600, INK)
g += T(660, 144, 'Both: variance and lag-1 autocorrelation of iEEG, that is persistence', 15, 400, INK2)
g += T(750, 178, 'Maturana 2020', 16, 600, INK) + T(935, 178, 'Wilkat 2019', 16, 600, INK) + L(660, 188, 1120, 188, RULE)
for k, (lab, ma, wi) in enumerate([('data', '14 patients, long iEEG', '28 patients, long iEEG'),
                                   ('looks at', 'risk over hours to days', 'the time before each seizure'),
                                   ('checked by', 'tracked with seizure risk', 'compared with random times')]):
    y = 212 + k * 28
    g += T(660, y, lab, 15, 400, INK2) + T(750, y, ma, 15, 400, INK) + T(935, y, wi, 15, 400, INK)
g += L(660, 286, 1120, 286, RULE) + T(660, 310, 'finding', 15, 400, INK2) + T(750, 310, '“a reliable indicator”', 15, 600, ACC_T) + T(935, 310, '“no evidence”, 105 seizures', 15, 600, INK)
g += T(660, 338, 'Why they differ:', 15, 600, INK) + T(778, 338, 'a slow risk over days vs a warning before onset,', 15, 400, INK) + T(778, 358, 'and different tests against chance', 15, 400, INK)
g = _top + F(2, g)
g += F(3, T(660, 394, 'Ours, 120 scalp patients: no rise beyond fake seizure times', 15, 400, INK2)
       + keybox(0, 422, 1120, f'No conclusion yet. It may work in some settings, e.g. as a {kw("slow risk signal")} over days: worth exploring', 19))
slide('A tipping point before seizures? | Open direction: before a sudden switch, the brain may recover ever more slowly', SVG(g) + demo('tip', 0, 100, 620, 310) + steps(2), mark='Open directions',
      ref=Q['scheffer']['ref'] + ' | Maturana et al., Nat. Commun. 2020 | Wilkat, Rings, Lehnertz, Chaos 2019',
      notes=withbg('Two ideas I want to leave you with, as potential directions. First, a tipping point. In one sentence: before a sudden switch, a system recovers more and more slowly. Think of the brain state as a ball in a landscape, kicked around by noise. The left valley is the normal state, the right valley is a seizure. In a deep valley, a kick fades fast: persistence is low, 0.6. Click: as the valley flattens, the ball takes longer and longer to roll back. Scheffer and colleagues call this critical slowing down. In Koopman terms, persistence creeps toward one, here from 0.6 to 0.98, the orange curve. Click: and once the valley is gone, a small kick is enough, the ball falls into the seizure. Click: does the brain do this? Two long intracranial studies measure the same thing, variance and autocorrelation, and disagree. Maturana and colleagues, 14 patients, look at risk over hours to days and call it a reliable indicator. Wilkat, Rings and Lehnertz, 28 patients, look at the time before each seizure, compare with random times, and find no evidence. Why do they disagree? They ask different questions. Maturana asks whether risk is higher on some days than others, Wilkat asks whether a warning appears before each seizure, and Wilkat tests against random times. Click: our scalp data look like Wilkat. So no conclusion yet, but not a dead end. It may work in some settings, for example as a slow risk signal over days in long intracranial recordings, and persistence read from K gives it without any seizure labels. Worth exploring. A device could even probe it, send a tiny pulse and time how fast the brain recovers.',
      ['两篇文献具体是什么（他问过）：都在测同一件事，临界减速的两个经典信号：脑电的方差变大、lag-1 自相关变高（lag-1 自相关就是“这一刻和上一刻有多像”，等于动画里的持续度）。(1) Maturana 等 2020 Nature Communications（墨尔本，Cook 和 Freestone 组）：14 个局灶性癫痫病人，长期植入的颅内电极，连续记录数月以上。发现方差和自相关不是在发作前几分钟突然升，而是在几小时到几天的尺度上起伏（有日节律和多日节律），这两个指标高的时段发作风险更高，再加上发作间期放电，就能做风险预测。所以他们说临界减速是“可靠的指标”，但指的是慢变的风险高低，不是发作前的倒计时。DOI 10.1038/s41467-020-15908-3。(2) Wilkat、Rings、Lehnertz 2019 Chaos（波恩癫痫中心）：28 个病人的长时间多通道颅内记录，105 次发作。同样算方差和 lag-1 自相关，但用替代数据（surrogate）检验灵敏度和特异度，也就是先问“随便挑个时间点会不会也一样”。结论：发作前没有临界减速的证据。DOI 10.1063/1.5122759。两者为什么不一样：时间尺度不同（几天的风险起伏 vs 发作前的短窗口），检验方法不同（Wilkat 用替代数据，和我们的假发作时间是同一个思路）。我们的结果和 Wilkat 更像：头皮 120 人和假发作时间分不开。',
       '最白话版（他说还是不懂）：大脑像碗里的一个球，碗越深越稳。噪声不停地推它，推一下它就滚回碗底。如果碗在发作前慢慢变浅，球每次被推开后滚回来就越来越慢。持续度就是“推一下之后每一步还剩多少”：0.5 是马上消失，0.99 是几乎不消失。所以只要看到持续度一天天往 1 靠，就是预警，不需要任何发作标签。碗完全平掉的那一刻，一个小推就让球滚进旁边的发作碗。文献对大脑是否真这样还有争论（Maturana 说是，Wilkat 说不是）。',
       '是不是物理实验（他问过）：是一个思想实验的模拟，不是真实物理实验，也不是数据。小球在一个形状会变的山谷里，每一步被随机踢一下，按“往谷底滚 + 随机踢”的方程算位置（这就是 Scheffer 那类理论用的最简模型）。右边曲线是算出来的小球位置，持续度是对这条曲线拟合出的一步相关。它只是用来说明原理，大脑是不是这样要看真实数据，这正是右边两篇论文在争的事。',
       '小球和山谷是什么（他问过）：山谷不是崩溃，山谷是“稳定状态”。左边的谷 = 正常脑状态，右边更深的谷 = 发作。小球 = 大脑此刻的状态，噪声不停地踢它。谷深时踢一下马上滚回谷底，所以正常状态很稳。谷慢慢变浅（点击 1），踢一下要很久才回来，这就是“临界减速”，位置曲线变慢，持续度接近 1。谷完全消失（点击 2），一个小踢就把球推过山脊，掉进右边的发作谷，这一刻才是“突变”。所以：变浅 = 预警信号，翻过去 = 发作。',
       '为什么留在主线（他定的）：15 和 16 两页都是“潜在方向”，快速过，每页约 50 秒。页面和讲稿只讲“这是什么”和“可以怎么用”，不讲我们的结果。我们的结果在下面背景里，被问到再说。口径：我们这次没做出来，不代表在别的设定下不成立（例如颅内、更长记录、更多发作、按病人预注册方向）。不要展开讲动画细节，点完就走。',
       '动画是什么（他问过）：临界减速的示意，不是数据，也不是前面第 6 页单位圆里的特征值。小球代表系统状态，被随机推来推去。山谷深，推开后很快滚回，位置曲线抖得快。点击后山谷变浅，推开后很久才回来，曲线变得慢吞吞。对这条曲线拟合一个一步线性映射，它的特征值就是持续度，持续度从约 0.95 升到接近 1，减半所需步数从十几步变成几十步。理论（Scheffer）说系统崩溃前会这样，所以有人期待发作前持续度上升。',
       '我们的结果：SeizeIT2 120 个头皮病人，发作前 10 分钟持续度没有上升，和假发作时间一样（z −0.13 对 −0.10）。SWEC 13 个颅内病人，发作前确实有变化（+0.27），但只有 31% 的病人是上升。结论：没有普遍的临界点，变化因人而异，这支持按病人建模。']))

# 15. one family
g = ''
fam = [('figs/papers/schmid2010-p1.png', 'DMD', 'identity observables', 'fluid dynamics, Schmid 2010'),
       ('figs/papers/li2021-p1.png', 'Neural fragility', 'windowed DMD on iEEG', 'onset zone, Li et al. 2021'),
       ('figs/paper/flow_chart.png', 'KSNet', 'learned observables', 'prediction, ours 2026')]
for k, (src, a, b, c) in enumerate(fam):
    x = k * 380
    g += IMG(x, 0, 104, 134, src, 2, align='xMidYMin' if k < 2 else 'xMinYMid') + T(x + 120, 34, a, 21, 600, INK) + T(x + 120, 60, b, 15.5, 400, INK) + T(x + 120, 84, c, 14.5, 400, INK2)
    if k < 2:
        g += arrow(x + 300, 70, x + 366, 70)
g += quote(28, 176, Q['li']['lines'], Q['li']['who'], 16.5)
g += T(0, 262, 'Finding the onset electrodes, 56 HUP patients (AUC). Fragility code was not released, so we rebuilt it.', 15, 400, INK2)
for k, (a_, b_, v_, hot) in enumerate([('Line length', 'classic signal feature', '0.79', False), ('Neural fragility', 'our open rebuild of the DMD method', '0.81', False), ('Koopman, richer lift', 'delay embedding, then K', '0.81', True)]):
    x = k * 380
    card_ = R(x, 280, 360, 96, TINT if hot else GROUP, 3, 'fill-opacity="0.55"' if hot else '') + R(x, 280, 5, 96, ACC if hot else AXIS, 0)
    card_ += T(x + 18, 314, a_, 18, 600, ACC_T if hot else INK) + T(x + 18, 340, b_, 14.5, 400, INK2) + T(x + 340, 352, v_, 36, 400, INK, 'end')
    g += F(0 if k < 2 else 1, card_)
g += F(2, keybox(0, 400, 1120, f'Richer lifts {kw("tie")} with fragility: the operator matters more than the observables'))
B_FAM = bslide('KSNet, neural fragility and DMD: one operator family', SVG(g),
      ref='Schmid, J. Fluid Mech. 2010 | Li et al., Nat. Neurosci. 2021 | OpenNeuro ds004100, ds003029',
      notes=withbg('One connection I find useful. Dynamic mode decomposition, from fluid dynamics, fits a linear operator with the identity as observables. Neural fragility, Li and colleagues 2021, is windowed DMD on intracranial EEG and it localizes the seizure onset zone, in their data better than clinicians at predicting surgical failure. KSNet is the same operator with learned observables. Click: our open rebuild of fragility, 0.81 on 56 HUP patients against 0.79 for line length. Click: a richer Koopman lift, also 0.81, a tie. Click: the operator does most of the work.',
      ['这页讲什么（他问过）：上排是谱系。DMD 是流体力学里最朴素的 Koopman 方法（坐标就是原始信号）。neural fragility（Li 等 2021, Nature Neuroscience）把滑动窗口 DMD 用在颅内脑电上，看哪个电极的 K 最“脆弱”（小扰动就会变得不稳定），以此定位发作起源区，引文说它预测手术失败比临床医生准。KSNet 是同一个算子，坐标是学出来的。',
       '下排：任务换成找发作起源电极（电极级 AUC）。fragility 原代码没有公开，我们按论文开源重做。HUP 56 个病人：经典特征 line length 0.79，我们重做的 fragility 0.81，更丰富的 Koopman 提升（时延嵌入后再拟合 K）也是 0.81，打平。外部 29 个病人：0.71、0.72、0.73。结论和第 13 页一致：起作用的主要是算子，坐标换得更复杂收益很小。',
       '如果时间紧，这页可以移到备用页，它和论文主线（预测）关系较弱。']))

# 16. transient growth (open direction)
g = ''
g += IMG(0, 0, 56, 56, 'figs/people/lloyd-trefethen.jpg', 4) + (IMG(64, 0, 40, 56, Q['books']['trefethen'], 2) if Q['books'].get('trefethen') else '')
g += quote(136, 24, ['… testing for unstable eigenvalues of the linearized problem, but the results of such investigations agree poorly in many cases with experiments.'], Q['trefethen']['who'], 17)
g += T(700, 108, 'The toy model, in numbers', 18, 600, INK)
g += T(700, 136, 'A next = <tspan font-weight="600">0.85</tspan> × A', 17, 400, INK) + T(700, 160, 'B next = <tspan font-weight="600">0.92</tspan> × B + ' + f'<tspan font-weight="600" fill="{ACC_T}">1.4</tspan>' + ' × A', 17, 400, INK)
g += T(925, 149, 'K =', 17, 400, INK) + P('M972,118 L966,118 L966,166 L972,166') + P('M1078,118 L1084,118 L1084,166 L1078,166')
g += T(978, 136, '0.85', 17, 600, INK) + T(1046, 136, '0', 17, 400, INK2) + T(978, 160, '1.4', 17, 600, ACC_T) + T(1040, 160, '0.92', 17, 600, INK)
g += bl(188, '0.85 and 0.92 sit on the diagonal of K: its eigenvalues') + bl(211, '1.4 is off the diagonal: no eigenvalue changes with it', ACC_T)
g += F(0, T(700, 242, 'Why it matters for us', 18, 600, INK) + bl(266, 'KSNet and DMD read only the eigenvalues of K')
       + bl(289, 'a one way push in the brain would be invisible to them'))
g += F(1, T(700, 320, 'Seen before, not yet tested for seizures', 18, 600, INK) + bl(344, 'it explains turbulence that eigenvalues miss (1993)')
       + bl(367, 'cortex amplifies activity patterns this way (2009)') + bl(390, 'most real networks have such one way pushes (2018)')
       + T(1120, 412, 'our first look, 112 patients: no clear signal yet', 14, 400, INK2, 'end'))
g += F(2, keybox(0, 422, 1120, f'Worth studying: K already holds it, it has deep roots, and seizures are {kw("barely tested")}', 19))
slide('Non-normal dynamics: the signal can grow before it fades | Open direction: a one way push can make a signal grow first, unseen by eigenvalues', SVG(g) + demo('nonnormal', 0, 100, 660, 310), mark='Open directions',
      ref=Q['trefethen']['ref'] + ' | Murphy and Miller, Neuron 2009 | Asllani et al., Sci. Adv. 2018',
      notes=withbg('Second, non-normal dynamics. In one sentence: a one way push can make a signal grow before it fades, and the eigenvalues cannot see it. A toy model, two numbers. A next equals 0.85 times A. B next equals 0.92 times B plus 1.4 times A. As a matrix, 0.85 and 0.92 sit on the diagonal, and for this matrix they are exactly the eigenvalues, how fast each rhythm fades on its own. The 1.4 is off the diagonal, a one way push from A to B, and it does not enter any eigenvalue. Kick A once. Without the push, A fades and B stays at zero. Click: with the push, B grows to almost five times the kick, then fades, and the eigenvalues have not changed. Why this matters for us: KSNet and DMD read only the eigenvalues of K. If the brain has one way pushes, they cannot see this growth. Click: this is not new in science. Trefethen used it to explain why pipe flow turns turbulent when every eigenvalue says stable. Murphy and Miller showed cortex amplifies activity patterns this way. Asllani and colleagues found most real networks have such pushes. For seizures it is barely tested. Click: so it is worth studying. K already holds it, it has deep roots, and the seizure question is open.',
      ['A 和 B 到底是什么（他问过）：是两个变量，不是物理实验，数字是编的，用来演示。最直观的理解：A 和 B 是两个脑区（或两个通道）的活动强度，A 每步保留 85%，B 每步保留 92%，另外 A 每步把自己的 1.4 倍“推”给 B，B 不推回 A。放到 KSNet 里：A 和 B 就是潜空间里的两个坐标（两个模式），K 的对角线是各自的衰减，非对角线是谁推谁。真实的 K 是 16×16，有很多这样的非对角项。为什么页面上叫 rhythms：在 K 里每个坐标对应一个模式，可以振荡；玩具里为了简单，A 和 B 不振荡，只衰减。',
       'DMD 到底哪一步是谱分解（他问过）：DMD 是两步。第 1 步“拟合”：从数据求 K，K = X′X⁺，这是回归，不是分解（SVD 只是数值上求伪逆的技巧）。第 2 步“谱分解”：对 K 求特征值和特征向量，K = V Λ V⁻¹（numpy 的 eig）。名字里的 decomposition 指第 2 步：把数据拆成一个个模式。KSNet 也是这两步，只是第 1 步换成训练（编码器和 K 一起学），第 2 步完全一样，对学到的 K 做 eig。所以两者的谱分解相同，区别只在 K 怎么得到、作用在什么坐标上。',
       'DMD 不是 X*X 吗（他问过）：X*X 出现在 DMD 里，但不是 K 本身。DMD 用两个错开一步的矩阵：X = [x1 … x(m−1)]（现在），X′ = [x2 … xm]（下一步），求 K 使 X′ ≈ K X，最小二乘解 K = X′ X⁺，伪逆 X⁺ 展开就是 X*(X X*)⁻¹，所以 K = X′ X* (X X*)⁻¹，里面有 X X*（协方差）。实际计算先对 X 做截断 SVD（X = U Σ V*），算小矩阵 Ã = U* X′ V Σ⁻¹，Ã 的特征值就是 DMD 特征值（Schmid 2010）。单独对 X*X 或 X X* 求特征分解是 PCA，流体里叫 POD：它只看协方差，不看“下一步”，矩阵是对称的，模式一定互相垂直，也没有频率和时间方向，所以看不到单向推动。DMD 用了 X′（时间往前一步），K 一般不对称，才可能是非正规的。这正好是第 16 页的关键：方向性来自时间顺序。',
       'DMD 分成两个、我们分成三个吗（他问过）：不是。DMD 和 KSNet 用的是同一种分解，叫谱分解（特征分解）：K = V Λ V⁻¹。Λ 是特征值（对角矩阵），V 的每一列是一个模式形状，V⁻¹ 只是 V 的逆，不是新信息。所以 K 拆成“特征值 + 模式形状”两样。信号再按这个拆成模式之和 x(t) = Σ cᵢ φᵢ λᵢᵗ，每个模式三样：λ（特征值）、φ（形状，V 的一列）、c（幅度，由起点算出：c = V⁻¹ x(0)）。c 不属于 K，属于“此刻的信号”。DMD 和 KSNet 的区别不在分解，而在 K 作用的坐标：DMD 用原始电压，KSNet 用编码器学出的 16 维坐标，所以 KSNet 有 16 个模式。玩具例子：K 是 2×2，两个模式，λ = 0.85 和 0.92，两个形状只差 2.9 度，踢 A 一下时 c 约为 +20 和 −20，互相抵消，总和是 1。',
       '为什么我们的 K 有这个信息（他问过）：因为两种 K 都是满矩阵。DMD：K = X′X⁺，最小二乘解出所有元素，包括非对角线。KSNet：K 是可学习的 16×16 实数满矩阵（论文特意不用对角矩阵）。满矩阵的非对角元素就是“第 j 个坐标这一步对第 i 个坐标下一步的推动”，单向推动就体现为不对称（K[i][j] ≠ K[j][i]）。分解 K = V Λ V⁻¹：Λ 是特征值（我们读的频率和持续度），V 是模式形状；单向推动全在 V 里（模式不垂直）。如果 K 被限制成对角矩阵或正交旋转加缩放，就是“正规”的，信息就没了，我们没有这样限制。我们丢信息的地方是读特征的那一步：第 13 页 DMD 特征只取主特征值；KSNet 的模式选择按特征值的频率加权，分类器看的是投影到模式上的潜表示，用到了 V 做变换，但没有显式计算放大倍数或模式夹角。所以“K 有、特征没读出来”。读出来只需要对已有的 K 算 max‖K^t‖ 或特征向量条件数，不用重新训练。',
       'DMD 全称，以及 Koopman 是不是只是频率相加所以看不到互动（他问过）：DMD = Dynamic Mode Decomposition，动态模态分解（Schmid 2010，流体力学），是最朴素的从数据拟合 K 的方法。Koopman 把信号写成若干模式的和：x(t) = Σ c_i φ_i λ_i^t。每个模式有三样东西：特征值 λ_i（频率 + 持续度）、形状 φ_i（在各通道上的分布）、幅度 c_i。所以“只是加和”这个说法一半对：在特征坐标下各模式各走各的，互动不会以“推动”的形式出现，而是藏在模式形状之间的夹角里（形状接近平行，就会出现大幅度的 c_i 互相抵消，抵消被打破就先放大）。完整的 K 里有这个信息。问题出在我们用的特征：KSNet 的频谱和第 13 页的 DMD 特征只保留了 λ（频率和持续度），把形状 φ 和夹角都丢了，所以看不到互动。这正是这页的方向：从同一个 K 里把夹角或放大倍数也读出来。',
       '特征值为什么不变，是什么技术（他问过）：不是一种技术，是一个数学事实。特征值就是 KSNet 和 DMD 从 K 里读出来的东西（频率 + 持续度），也是我们前面所有页用的特征。本例 K = [[0.85, 0], [1.4, 0.92]] 是三角矩阵，三角矩阵的特征值恰好等于对角线上的数，0.85 和 0.92。推动强度 1.4 在对角线外面，所以不管它是 0 还是 3，特征值都不变。直观说：特征值只描述“每个模式自己衰减多快”，不描述“模式之间往哪个方向推”。看得到瞬时放大的技术有：(1) 最大瞬时放大倍数，算 K 的 t 次方的范数随 t 的最大值，本例 4.8；(2) 伪谱 pseudospectra（Trefethen 和 Embree 的书），看 K 被轻微扰动后特征值能跑多远；(3) 非正规程度，如 Henrici 偏离度、特征向量的条件数（模式越接近平行越大）。neural fragility 本质上也是伪谱一类的量。',
       '左边是什么在变（他问过）：和 15 页一样，是一个玩具模型的模拟，不是数据，也不是物理实验。只有两个数：A 和 B，代表两个节律（或两个脑区）的活动强度。每一步按 K 更新一次：新 A = 0.85 × 旧 A，新 B = 0.92 × 旧 B + 1.4 × 旧 A。左边两根柱子是“此刻”的 A 和 B，右边曲线是它们随步数的历史（灰 = A，橙 = B），标题里的 step 是走到第几步。开始时 A = 1、B = 0（只踢 A 一下）。没打开推动时：A 慢慢变小，B 一直是 0。点击后打开 A 推 B：B 先涨到 4.8 再落。40 步放完会自动重播。',
       '为什么对称耦合不会先放大（他问过）：关键看模式之间的夹角。对称矩阵的两个模式互相垂直，任何扰动都能拆成两个垂直的分量，总大小的平方 = 两个分量大小的平方和。每一步每个分量都乘以自己的特征值（小于 1），各自变小，平方和也就只能变小，所以一路下降。例：K = [[0.85, 0.1], [0.1, 0.92]]，特征值变成 0.78 和 0.99（耦合确实改变了特征值），最大放大倍数 0.99，没有放大。非正规时两个模式几乎平行（本例只差 2.9 度）。踢 A 一下 = 两个很大的分量（各约 20）方向几乎相反，互相抵消，总和只有 1。两个分量衰减速度不同（0.85 和 0.92），抵消就被打破，总和先变大到 4.8，最后两个都衰减完才回落。所以“先放大”来自模式不垂直造成的抵消被打破。特征值只告诉每个分量缩多快，不告诉它们之间的夹角，所以看不到。相关工作（PubMed 核对过）：Trefethen 等 1993 Science 用它解释管流在特征值都稳定时仍会湍流；Murphy 和 Miller 2009 Neuron（balanced amplification，兴奋被抑制稳定时，隐藏的前馈连接放大特定活动模式，DOI 10.1016/j.neuron.2009.02.005）；Hennequin、Vogels、Gerstner 2014 Neuron（运动皮层运动时的大幅瞬时活动，DOI 10.1016/j.neuron.2014.04.045）；Asllani、Lambiotte、Carletti 2018 Science Advances（大多数真实网络强非正规，小扰动可在线性稳定系统中被强烈放大，DOI 10.1126/sciadv.aau9403）。另有 Goldman 2009 Neuron，前馈链实现短时记忆。癫痫里最接近的是 Li 等 2021 的 neural fragility（见备用页）。',
       '这是不是变量间的相互作用（他问过）：是，但关键是“单向的”。写成矩阵 K = [[0.85, 0], [1.4, 0.92]]：对角线是每个变量自己保留多少（自己的衰减），非对角线是互相作用（B 从 A 收到 1.4，A 从 B 收到 0）。三角矩阵的特征值就是对角线，所以 0.85 和 0.92 完全不受这个 1.4 影响，只看特征值就看不到这个相互作用。如果是对称的相互作用（A 推 B 多少，B 就推 A 多少），特征值会变，而且不会出现先放大再衰减（对称矩阵的模式互相垂直，总能量只会单调下降）。所以瞬时放大来自“单向、不对称的相互作用”，数学名词叫非正规（non normal）。脑电里 A 和 B 是 K 的两个模式，比如左颞叶的 theta 节律强度和旁边区域的 gamma 强度，单向作用就是“这一分钟 A 的变化能推高下一分钟的 B，反过来不行”。大脑里这种单向驱动很常见（一个区驱动另一个区，兴奋性神经元驱动抑制性神经元）。',
       '最白话版（他说还是不懂）：一个房间里两个人。A 喊了一声，他自己的声音每秒变小（保留 85%）。B 本来安静，但 B 每听到 A 一次就跟着喊，而且喊得比 A 大，B 自己的声音也在慢慢变小（保留 92%）。结果：A 喊一声之后，房间先越来越吵（B 最多到 A 那一声的 4.8 倍），然后才安静。如果只看“每个人自己多快安静下来”（85% 和 92%，也就是特征值），你会以为房间一直在变安静，完全看不到中间那段变吵。对应到大脑：A 是一个小的异常放电，B 是它驱动的周围脑区，中间那段“变吵”可能就是发作的起点。KSNet 和 DMD 特征只看特征值，所以看不到。用法：从同一个 K 算“一次小扰动最多能被放大几倍”当新特征，再找放大最多的方向，指出哪个脑区最危险，可以作为刺激的靶点。',
       '动画怎么看（他说看不懂，重做了）：左边两根柱子是 K 的两个模式 A 和 B（可以理解为两种节律的强度）。A 每步保留 85%，B 每步保留 92%，这就是两个特征值 0.85 和 0.92，都小于 1，单独看都在衰减。开始只踢 A 一下（A = 1）：没有推动时，A 慢慢衰减，B 一直是 0，什么都不发生。点击后打开“A 推 B”：每一步 B 都收到 1.4 × A。逐步数字：第 1 步 B = 1.4，第 2 步 2.48，第 3 步 3.29，第 5 步 4.31，第 8 步约 4.81（峰值，踢的 4.8 倍），之后慢慢衰减（第 15 步 3.98）。原因：A 还没衰减完的时候，一直往 B 里灌，灌入比 B 自己的流失多，所以先涨。等 A 快没了，B 只剩自己的 92%，才开始降。特征值仍是 0.92 和 0.85（三角矩阵的特征值就是对角线，和推动大小无关）。放大的是“信号的总体大小”，在脑电里就是某个模式（某种节律在各通道上的组合）的能量。',
       '为什么留在主线（他定的）：和上一页一样，作为潜在方向快速过，页面上不放我们的结果。口径：快速检验没看到，不等于不存在，可能需要颅内数据、按病人预注册方向，或把放大量和持续度一起用。',
       '这页讲什么（他问过）：一个开放问题。两个模式的特征值都在圆内（0.92 和 0.85，持续度都小于 1，各自都在衰减）。如果两个模式之间有耦合（矩阵非正规，特征向量不正交），一个小扰动会先放大好几倍（图中约 4.8 倍）再衰减。打开推动后特征值完全不变，但峰值变了。所以只看特征值的方法（包括 KSNet 和第 13 页的 DMD 特征）看不到这种瞬时放大，而发作可能正是这样被触发的。出处 Trefethen 等 1993 Science，和 Trefethen 与 Embree 的书 Spectra and Pseudospectra。',
       '耦合是什么（他问过）：一个节律的输出会推动另一个节律。数学上 x1 ← 0.92 x1 + c x2，x2 ← 0.85 x2。x2 自己在衰减，但每一步都往 x1 里“倒”一点，x1 一边自己衰减一边被灌入，开始时灌入比流失多，于是先涨后落。类比：两个都在漏水的桶，上面的桶往下面的桶倒水，下面的桶水位先升后降。c 就是倒水的多少（滑块）。c 改变时 K 的特征值仍然是 0.92 和 0.85（三角矩阵的特征值就是对角线），但峰值随 c 变大。这种 K 叫非正规矩阵，它的特征向量不正交。',
       '和癫痫有什么关系（他问过）：这是假设，没有我们的数据。(1) 大脑网络的连接是有方向的，A 区驱动 B 区、兴奋性神经元驱动抑制性神经元，这正是“一个桶往另一个桶倒水”的结构，所以大脑的 K 很可能是非正规的。皮层网络的非正规放大在计算神经科学里有人研究过（如 balanced amplification），但在癫痫预测里很少有人测。(2) 发作起源区像上面的桶，一个小的发作间期放电就是一次小扰动，经过网络耦合被放大，放大到一定程度就可能变成发作。这时每个特征值都在圆内，看起来“稳定”。(3) 这和第 15 页呼应：我们没看到持续度普遍靠近 1（没有临界减速），也许因为发作的路径不是特征值走到 1，而是特征值不变、耦合变强，扰动先被放大。只看特征值的特征（包括 KSNet）对此是盲的。(4) 可以怎么测：从数据拟合的 K 算瞬时放大倍数（K 的 t 次方的范数的最大值），比较发作前和发作间期，并用假发作时间检验。',
       '我们的初步观察（已从页面去掉，被问到再说）：每个点是一个病人，横轴是“发作前放大倍数是否高于发作间期”的 AUC。橙色是真实发作时间，灰色是把发作时间整天平移后的假发作。真实的点从 0.23 散到 0.91，看起来每个病人模式不同，有人发作前放大变大，有人变小。但假发作时间下散得一样开（标准差 0.141 对 0.145，偏离 0.5 超过 0.15 的病人 27% 对 30%）。所以这种个体差异目前和噪声分不开。更正：之前说“个体层面偏离大于假发作”是我的统计错误，当时把 3 次假发作的 AUC 先平均再比，平均会把数值往 0.5 拉，造成假的差距。逐个比较后差距消失（SWEC 14 人略大，0.111 对 0.074，人太少）。持续度也一样（0.175 对 0.173）。',
       '快速检验（2026-12-01，探索性，未预注册）：三个数据集（CHB 23、SWEC 16、SeizeIT2 125 人），按病人比较发作前 5 到 35 分钟和发作间期。快尺度 = 10 秒片段内多通道 DMD 的 Henrici 非正规度，慢尺度 = 30 分钟频带功率 DMD 的最大瞬时放大倍数。结果：没有统一方向，平均 AUC 都在 0.45 到 0.54，没有一个显著不同于 0.5，和持续度一样。个体差异和假发作时间一样大（见上一条更正）。要成为结论需要预注册、按病人方向的检验，以及看它和持续度是否独立。如果被问到“你们测过吗”：测过一次快速版本，没有普遍的发作前放大，个体差异也没有超过假发作时间。',
       '用途：作为结尾前的未来方向，例如用伪谱或瞬时增长量做特征。这页没有我们自己的数据。']))

# 17. close
qr_svg = ''
try:
    import segno
    qr_svg = segno.make('https://zhiqian.ai/talks', error='m').svg_inline(scale=5, dark=INK, light=BG, border=2, omitsize=True)
except Exception:
    qr_svg = f'<div style="width:190px;height:190px;border:1px dashed {AXIS}"></div>'
MUSIC_URL = 'https://aquastar.github.io/talks/music-to-brain/2026-12-bibm-dallas/'
try:
    qr2_svg = segno.make(MUSIC_URL, error='m').svg_inline(scale=3, dark=INK, light=GROUP, border=1)
except Exception:
    qr2_svg = ''
g = ''
TAKE = ['KSNet reads EEG as frequency and persistence', 'On new patients, every method is near chance', 'As a plug-in, Koopman still adds 2.3%']
for j, t_ in enumerate(TAKE):
    y = 40 + j * 78
    g += C(18, y - 10, 18, ACC) + T(18, y - 2, str(j + 1), 20, 700, '#fff', 'middle') + T(52, y, t_, 32, 600, INK)
g += T(0, 262, 'Let us talk if you have long intracranial EEG or run forecasting trials.', 20, 400, ACC_T)
g += R(0, 318, 640, 104, GROUP, 3) + R(0, 318, 6, 104, ACC, 0)
g += T(28, 346, 'ALSO AT BIBM, ANOTHER TALK', 13, 600, ACC_T, 'start', 'letter-spacing="2"')
g += T(28, 382, 'The Music That Plays the Brain', 28, 400, INK)
g += T(28, 408, 'AI4BioSig workshop, Reunion E to F', 16, 400, INK2)
SLIDES.append(f'''<section class="close"><span class="mark">Close</span>
  <h2>Three things to take home</h2>
  {SVG(g)}
  <div class="qr">{qr_svg}<div class="qr-cap">zhiqian.ai/talks</div><div class="qr-sub">slides of both talks</div></div>
  <aside class="notes">Three things to take home. One, KSNet reads EEG as rhythms, each with a frequency and a persistence. Two, tested on patients it has never seen, every method falls near chance, ours included. Three, as a plug-in, a simple Koopman feature still adds 2.3 percent. If you have long intracranial recordings or run forecasting trials, I would love to talk. The QR code, zhiqian.ai/talks, has the slides of both talks. And if you like music, I also give a talk at the AI4BioSig workshop, on how music moves brain rhythms and how EEG can steer the music. Thank you.</aside>
</section>''')

# ---------------- backups ----------------
B_LADDER = bslide('The audit ladder in numbers', SVG(
    T(0, 20, 'Mean AUC, CHB-MIT core patients (n per level 17, 10, 8, 6)', 17, 400, INK2) +
    ''.join(T(j * 210 + (0 if j == 0 else 160), 60, h, 16, 600, INK, 'start' if j == 0 else 'middle') for j, h in enumerate(['method', 'random split', 'leave one seizure out', 'walk forward', 'walk forward, clock matched'])) +
    ''.join(T(0, 96 + i * 36, r[0], 17, 400, INK) + ''.join(T((j + 1) * 210 + 160, 96 + i * 36, f'{v:.3f}', 17, 400, INK, 'middle') for j, v in enumerate(r[1:]))
            for i, r in enumerate([('time + position, no EEG', 0.981, 0.582, 0.564, 0.547), ('band power median', 0.787, 0.544, 0.508, 0.402), ('all 138 band powers', 0.968, 0.497, 0.435, 0.312),
                                   ('Koopman clip summary', 0.836, 0.588, 0.536, 0.415), ('slow scale Koopman', 0.893, 0.653, 0.600, 0.595)])) +
    T(0, 310, 'SIENA, 12 patients: no EEG 0.883 random, 0.837 with whole files held out (files are cut around seizures).', 17, 400, INK2) +
    T(0, 340, 'Two seizure free files of the same patient separate at 0.72, close to pre vs inter at 0.75.', 17, 400, INK2)),
    ref='Our follow up, run 2026-11-17, preregistered predictions A1 to A3 all held')
B_SPEC = bslide('The paper figure for both datasets', f'<img class="figimg" src="figs/paper/pre_inter_chbmit_new.png" style="left:60px;width:560px"><img class="figimg" src="figs/paper/pre_inter_siena_new.png" style="left:640px;width:560px">',
    ref='Chen, Sun, Chen, Lu, KSNet, IEEE BIBM 2026, Fig. 3', status='pub')
B_MODES = bslide('Mode selection ablation, paper figure', '<img class="figimg" src="figs/paper/modes_selection_chbmit_mod.png" style="left:140px;width:1000px">',
    ref='Chen, Sun, Chen, Lu, KSNet, IEEE BIBM 2026, Fig. 4', status='pub')
B_HUP = bslide('Confirmation set: HUP Phase II on ieeg.org', SVG(
    T(0, 20, '151 patients, about 35,600 hours of intracranial EEG, median 128 channels', 19, 400, INK) +
    T(0, 56, 'Seizures from annotations of type Seizure, end and uncertain marks removed, merged within 5 min', 17, 400, INK2) +
    ''.join(hbar(0, 86 + k * 38, f'{lab} lead seizures', v, 0, 80, 500, ACC if lab in ('2', '3', '4', '5+') else AXIS, False, lw=230) for k, (lab, v) in enumerate([('0', 79), ('1', 30), ('2', 19), ('3', 9), ('4', 8), ('5+', 6)])) +
    T(0, 340, '42 patients with 2 or more lead seizures (4 h apart), 23 with 3 or more. Stimulation sessions are still to be excluded.', 17, 400, INK2)),
    ref='Our scan 2026-11-25, metadata only, prereg amendment pending', status='prog')

NMAIN = len(SLIDES)
def pg(sec, label):
    i = sec.index('>') + 1
    return sec[:i] + f'<span class="pg">{label}</span>' + sec[i:]
SLIDES[:] = [pg(x, f'{k + 1} / {NMAIN}') for k, x in enumerate(SLIDES)]
def attach(idx, *bs):
    bs = [pg(b, f'Backup {idx + 1}.{j + 1}') for j, b in enumerate(bs)]
    SLIDES[idx] = '<section>' + SLIDES[idx] + ''.join(bs) + '</section>'
attach(9, B_SPEC, B_MODES)  # KSNet method: paper figures below it
attach(11, B_LADDER, B_CLOCK, B_FAKE, B_STRICT)
attach(13, B_HUP, B_FAM)

# ---------------- page ----------------
FONTS = ''.join(f'@font-face{{font-family:"et-book";src:url(figs/fonts/{f}) format("woff");font-weight:{w};font-style:{s};font-display:swap}}'
                for f, w, s in [('etbook-roman-lf.woff', 400, 'normal'), ('etbook-bold-lf.woff', '600 800', 'normal'), ('etbook-italic.woff', 400, 'italic')])
CSS = FONTS + f'''
html,body,.reveal-viewport{{background:{BG} !important}}
.reveal{{font-family:{FONT};color:{INK}}}
.reveal .controls,.reveal .progress{{display:none !important}}
.reveal .slide-number{{display:none !important}}
.reveal .pg{{position:absolute;left:64px;bottom:20px;font:400 17px/1 {FONT};color:{INK2};letter-spacing:.04em}}
.reveal .slides{{text-align:left}}
.reveal .slides section{{padding:0 !important;height:720px;box-sizing:border-box}}
.reveal .slides>section,.reveal .slides>section>section{{top:0 !important}}
.reveal h2{{position:absolute;top:46px;left:64px;right:56px;white-space:nowrap;margin:0 !important;font-family:{FONT} !important;font-weight:400 !important;font-size:40px !important;
  line-height:1.12;color:{INK} !important;text-transform:none !important;letter-spacing:0 !important;text-wrap:balance}}
.reveal .sub{{position:absolute;top:102px;left:66px;right:56px;font:400 23px/1.3 {FONT};color:{INK2};text-wrap:balance}}
.reveal .mark{{position:absolute;top:18px;left:66px;font:400 13px/1 {FONT};color:{INK2};text-transform:uppercase;letter-spacing:.14em}}
.reveal .status{{position:absolute;top:14px;right:44px;background:{ACC};color:#fff;border-radius:4px;padding:6px 12px;font:700 14px/1 {FONT};text-transform:uppercase;letter-spacing:.1em}}
.reveal svg.fig{{position:absolute;top:168px;left:50px;width:1180px;height:470px;overflow:visible}}
.reveal .ref{{position:absolute;bottom:22px;right:64px;max-width:80%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font:400 13.5px/1.3 {FONT};color:{REF};text-align:right}}
.reveal .ref a{{color:inherit;text-decoration:none}} .reveal .ref a:hover{{text-decoration:underline}}
.reveal .ref .rsep{{display:inline-block;width:1px;height:.85em;background:{AXIS};margin:0 .65em;vertical-align:-.1em}}
.reveal .fragment{{transition:opacity 250ms ease}}
.reveal .fragment.stepper{{position:absolute;width:0;height:0;overflow:hidden}}
.reveal img.figimg{{position:absolute;top:170px;margin:0;border:0;box-shadow:none}}
.reveal .demo{{position:absolute}}
.reveal .demo canvas{{display:block;margin:0}}
.reveal .demo-btn{{font:400 14px/1 {FONT};color:{INK2};background:{GROUP};border:0;border-radius:3px;padding:6px 12px;cursor:pointer}}
.reveal .demo-range{{accent-color:{ACC}}}
.reveal section.cover .cv-left{{position:absolute;top:96px;left:64px;width:700px}}
.reveal section.cover .cv-kicker{{font:400 14px/1 {FONT};color:{INK2};text-transform:uppercase;letter-spacing:.16em;margin-bottom:28px}}
.reveal section.cover h1{{text-wrap:balance;font-family:{FONT};font-weight:400;margin:0;text-transform:none;color:{INK};text-align:left;letter-spacing:0}}
.reveal section.cover .cv-small{{display:block;font-size:36px;line-height:1.2;color:{INK}}}
.reveal section.cover .cv-big{{display:block;font-size:150px;line-height:1;color:{ACC};margin:6px 0 10px -6px}}
.reveal section.cover .cv-rule{{width:120px;height:3px;background:{ACC};margin:30px 0 22px}}
.reveal section.cover .cv-author{{font:400 21px/1.45 {FONT};color:{INK2}}}
.reveal section.cover .cv-author b{{color:{INK};font-weight:600}}
.reveal section.cover .cv-logos{{display:flex;align-items:center;gap:36px;margin-top:30px}}
.reveal section.cover .cv-logos img{{margin:0;border:0;box-shadow:none;background:none}}
.reveal section.cover .cv-cap{{position:absolute;left:770px;top:640px;width:480px;white-space:nowrap;font:400 15px/1.45 {FONT};color:{INK2}}}
.reveal .slides section p,.reveal .slides section li{{text-wrap:pretty}}
.reveal section.cover.present .eig{{animation:eigp 3.2s ease-in-out infinite}}
@keyframes eigp{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.reveal section.cover .eig{{animation:none !important}}}}
.reveal section.close .qr{{position:absolute;right:40px;top:150px;width:420px;text-align:center}}
.reveal section.close .qr svg{{width:400px;height:400px;display:block;margin:0 auto}}
.reveal section.close .qr2{{position:absolute;right:120px;top:478px;line-height:0}}
.reveal section.close .qr2 svg{{width:98px;height:98px}}
.reveal section.close .qr-cap{{font:600 26px/1.3 {FONT};color:{INK};margin-top:6px}}.reveal section.close .qr-sub{{font:400 17px/1.3 {FONT};color:{INK2}}}
.reveal .ov-grid{{position:fixed;inset:0;z-index:50;background:{BG};display:none;overflow:auto;padding:24px;box-sizing:border-box}}
.reveal .ov-grid.on{{display:block}}
.reveal .ov-g{{display:grid;grid-template-columns:repeat(6,var(--tw));gap:14px;justify-content:center}}
.reveal .ov-h{{font:400 13px/1 {FONT};color:{INK2};text-transform:uppercase;letter-spacing:.14em;text-align:center;margin:18px 0 10px}}
.reveal .ov-t{{cursor:pointer}}
.reveal .ov-s{{position:relative;width:var(--tw);height:calc(var(--tw)*0.5625);overflow:hidden;background:{BG};outline:1px solid {RULE};border-radius:2px}}
.reveal .ov-s>section{{position:absolute;left:0;top:0;width:1280px;height:720px;transform:scale(var(--k));transform-origin:0 0;display:block;pointer-events:none;text-align:left}}
.reveal .ov-t:hover .ov-s{{outline:2px solid {AXIS}}}
.reveal .ov-t.ov-sel .ov-s{{outline:3px solid {ACC}}}
.reveal .ov-cap{{font:400 14px/22px {FONT};color:{INK2};text-align:center}}
.reveal .ov-t.ov-sel .ov-cap{{color:{ACC_T};font-weight:600}}
.reveal .ov-demo{{background:{GROUP};border-radius:3px}}
.reveal .ov-demo-lab{{position:absolute;right:12px;bottom:10px;font:400 26px/1 {FONT};color:{INK2};text-transform:uppercase;letter-spacing:.14em}}
'''

def linkify(ref):
    parts = [p.strip() for p in ref.split('|')]
    out = []
    for p in parts:
        if p.lower().startswith(('our', 'simulation', 'chb-mit chb01')):
            out.append(esc(p))
        else:
            q = re.sub(r'\s+', '+', re.sub(r'[^\w\s.,]', ' ', p))
            out.append(f'<a href="https://scholar.google.com/scholar?q={q}" target="_blank" title="{esc(p)}">{esc(p)}</a>')
    return '<span class="rsep" aria-hidden="true"></span>'.join(out)

body = '\n'.join(SLIDES)
body = re.sub(r'<div class="ref">(.*?)</div>', lambda m: f'<div class="ref">{linkify(m.group(1))}</div>', body)

# ---------------- gates ----------------
for bad, name in (('—', 'em dash'), ('–', 'en dash')):
    assert bad not in body, f'{name} found'
txt_only = re.sub(r'<[^>]+>', ' ', body)
txt_only = re.sub(r'&[a-z]+;|&#\d+;', ' ', txt_only)
txt_only = re.sub(r'<polyline[^>]*>', ' ', txt_only)
assert ';' not in txt_only, 'semicolon: ' + txt_only[max(0, txt_only.find(';') - 60):txt_only.find(';') + 20]
for sec_ in re.findall(r'<section[^>]*>(?:(?!<section).)*?</section>', body, re.S):
    nf = len(set(re.findall(r'data-fragment-index="(\d+)"', sec_)))
    assert nf <= 4, 'more than 4 fragment steps'

try:
    from PIL import ImageFont
    _f = ImageFont.truetype(os.path.expanduser('~/.local/share/fonts/etbook-roman-lf.ttf'), 40)
    for _t in TITLES:
        _w = _f.getlength(re.sub(r'<[^>]+>', '', html.unescape(_t)))
        assert _w <= 1150, f'title too long for one line ({_w:.0f} px): {_t}'
except OSError:
    pass
DATA = json.load(open(os.path.join(HERE, 'chb01_03_t8p8.json')))
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>KSNet: Koopman Spectra for Seizure Prediction</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/reveal.js/5.1.0/reveal.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/reveal.js/5.1.0/theme/white.min.css">
<style>{CSS}</style></head>
<body><div class="reveal"><div class="slides">
{body}
</div></div>
<script>window.CHB01_T8P8={json.dumps(DATA, separators=(',', ':'))}</script>
<script>window.CHB01_3CH={json.dumps(json.load(open(os.path.join(HERE, 'chb01_3ch.json'))), separators=(',', ':'))}</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/reveal.js/5.1.0/reveal.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/reveal.js/5.1.0/plugin/notes/notes.min.js"></script>
<script src="demos.js"></script>
<script src="overview.js"></script>
<script>Reveal.initialize({{hash:true,overview:false,center:false,width:1280,height:720,margin:0.03,transition:'fade',transitionSpeed:'fast',backgroundTransition:'fade',plugins:[RevealNotes]}}).then(function(){{DEMOS.init();DEMOS.sync();}});
['slidechanged','fragmentshown','fragmenthidden'].forEach(function(ev){{Reveal.on(ev,function(){{DEMOS.sync();}});}});</script>
</body></html>
'''
open(os.path.join(DECK, 'index.html'), 'w').write(page)
print('main slides', len(SLIDES), 'bytes', len(page))
if MISSING:
    print('MISSING images:', sorted(set(MISSING)))
