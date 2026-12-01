"""3 channel DMD worked example for the slide 'from EEG to K to eigenvalues'.
CHB-MIT chb01 file 03, channels FP1-F7, FP2-F8, T8-P8, 1 to 25 Hz, 64 samples per second,
two 4 s windows: before onset (2960 s) and in the seizure (3005 s). K = X' pinv(X).
usage: make_chb01_3ch.py EDF_DIR STRIP_PY OUT_JSON   (STRIP_PY provides read_edf, see make_chb01_3h.py)"""
import sys, json, numpy as np
from scipy.signal import butter, sosfiltfilt, decimate
edf_dir, strip_py, out = sys.argv[1:4]
exec(open(strip_py).read().split('starts =')[0].replace('E = sys.argv[1]; OUT = sys.argv[2]', ''))
CH = ['FP1-F7', 'FP2-F8', 'T8-P8']
sig, fs0 = read_edf(edf_dir + '/chb01_03.edf')
sos = butter(4, [1, 25], 'bandpass', fs=256, output='sos')
X = decimate(np.array([sosfiltfilt(sos, sig[c]) for c in CH]), 4, axis=1, zero_phase=True); fs = 64
res = {'ch': CH, 'fs': fs, 'win': {}}
for name, t0 in (('before', 2960), ('seizure', 3005)):
    W = X[:, t0 * fs:(t0 + 4) * fs]
    K = W[:, 1:] @ np.linalg.pinv(W[:, :-1])
    lam = np.linalg.eigvals(K)
    lam = sorted(lam, key=lambda z: -abs(z))
    res['win'][name] = {'t0': t0, 'x': W.round(1).tolist(), 'K': K.round(2).tolist(),
                        'lam': [[round(float(z.real), 3), round(float(z.imag), 3)] for z in lam]}
    print(name, K.round(2).tolist(), [(round(abs(z), 3), round(abs(np.angle(z)) * fs / 2 / np.pi, 2)) for z in lam])
json.dump(res, open(out, 'w'), separators=(',', ':'))
