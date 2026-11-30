"""Real chb01 data for the 'predict 30 min ahead' slide: 3 h activity strip and two 10 s clips."""
import numpy as np, json, sys, os
from scipy.signal import butter, sosfiltfilt
E = sys.argv[1]; OUT = sys.argv[2]
def read_edf(p):
    f = open(p, 'rb'); h = f.read(256); ns = int(h[252:256]); nrec = int(h[236:244]); dur = float(h[244:252])
    hh = f.read(256 * ns)
    def fld(off, w): return [hh[off * ns + i * w: off * ns + (i + 1) * w].decode().strip() for i in range(ns)]
    lab = fld(0, 16); pmin = np.array(fld(104, 8), float); pmax = np.array(fld(112, 8), float)
    dmin = np.array(fld(120, 8), float); dmax = np.array(fld(128, 8), float); spr = np.array(fld(216, 8), int)
    raw = np.frombuffer(f.read(), '<i2')[: nrec * spr.sum()].reshape(nrec, spr.sum())
    sig = {}; o = 0
    for i in range(ns):
        x = raw[:, o:o + spr[i]].ravel().astype(float); o += spr[i]
        sig.setdefault(lab[i], (x - dmin[i]) / (dmax[i] - dmin[i]) * (pmax[i] - pmin[i]) + pmin[i])
    return sig, spr[0] / dur
starts = {'01': 0.0, '02': 3603.0, '03': 7210.0}  # 11:42:54, 12:42:57, 13:43:04 relative to file 01 start
fs = 256; sos = butter(4, [1, 40], 'bandpass', fs=fs, output='sos')
CH = ['FP1-F7', 'F7-T7', 'T7-P7', 'P7-O1', 'FP2-F8', 'F8-T8', 'T8-P8', 'P8-O2']
strip = []; clips = {}
for k, t0 in starts.items():
    sig, fs_ = read_edf(os.path.join(E, f'chb01_{k}.edf')); assert fs_ == fs
    X = np.array([sosfiltfilt(sos, sig[c]) for c in CH])
    n10 = (X.shape[1] - 1) // (10 * fs)
    ll = np.abs(np.diff(X[:, : n10 * 10 * fs + 1], axis=1)).reshape(len(CH), n10, -1).mean(axis=(0, 2))
    strip += [[round(t0 + 10 * i + 5, 1), round(float(v), 3)] for i, v in enumerate(ll)]
    if k == '01': clips['inter'] = (X, 1500)
    if k == '03': clips['pre'] = (X, 2996 - 1200)
out = {'onset': 7210.0 + 2996, 'strip': strip, 'clip': {}, 'ch': CH, 'clock0': '11:42:54'}
for name, (X, s) in clips.items():
    seg = X[:, s * fs:(s + 10) * fs]; m = seg.shape[1] // 2  # min/max pairs over 4 samples, 640 pairs
    mm = []
    for c in range(len(CH)):
        r = seg[c].reshape(-1, 4); mm.append([round(float(v), 1) for p in zip(r.min(1), r.max(1)) for v in p])
    out['clip'][name] = {'t': s, 'uV': mm}
json.dump(out, open(OUT, 'w'), separators=(',', ':'))
ll = np.array([v for _, v in strip]); print('strip', len(strip), 'll median', np.median(ll), 'max', ll.max())
for n in clips: print(n, np.abs(np.array(out['clip'][n]['uV'])).max())
