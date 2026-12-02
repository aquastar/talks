/* Live demos for the KSNet BIBM 2026 talk. Plain canvas, no libraries.
   Each <div class="demo" data-demo="NAME"> gets a canvas. Demos start when their slide is shown,
   stop when it is left, and advance with the slide's fragments (Reveal fragment index).
   Pure math lives in DM (testable without a browser). */
(function (root) {
  'use strict';
  var DM = {};
  // ---------- math ----------
  DM.rng = function (seed) { // mulberry32
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  };
  DM.gauss = function (r) { var u = 1 - r(), v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
  DM.solve = function (A, b) { // Gaussian elimination with partial pivoting, A is n x n (copied)
    var n = b.length, M = A.map(function (r, i) { return r.slice().concat([b[i]]); });
    for (var c = 0; c < n; c++) {
      var p = c; for (var r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
      var t = M[c]; M[c] = M[p]; M[p] = t;
      for (r = c + 1; r < n; r++) { var f = M[r][c] / M[c][c]; for (var k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
    }
    var x = new Array(n);
    for (r = n - 1; r >= 0; r--) { var s = M[r][n]; for (k = r + 1; k < n; k++) s -= M[r][k] * x[k]; x[r] = s / M[r][r]; }
    return x;
  };
  // delay embedded DMD with identity observables = AR(m) fit, x[k+m] = sum a_i x[k+i]
  DM.arfit = function (seg, m, ridge) {
    var n = seg.length, mu = 0, sd = 0, i, j, k;
    for (i = 0; i < n; i++) mu += seg[i]; mu /= n;
    for (i = 0; i < n; i++) sd += (seg[i] - mu) * (seg[i] - mu); sd = Math.sqrt(sd / n) + 1e-9;
    var z = seg.map(function (v) { return (v - mu) / sd; });
    var G = [], h = new Array(m).fill(0);
    for (i = 0; i < m; i++) G.push(new Array(m).fill(0));
    for (k = 0; k + m < n; k++) {
      for (i = 0; i < m; i++) { h[i] += z[k + i] * z[k + m]; for (j = 0; j < m; j++) G[i][j] += z[k + i] * z[k + j]; }
    }
    for (i = 0; i < m; i++) G[i][i] += ridge * (n - m);
    return DM.solve(G, h);
  };
  // roots of z^m - a_{m-1} z^{m-1} - ... - a_0 by Durand Kerner, complex as [re, im]
  DM.roots = function (a) {
    var m = a.length, i, j, it;
    var c = []; for (i = 0; i < m; i++) c.push(-a[i]); // monic poly coeffs c_0..c_{m-1}, leading 1
    function ev(re, im) { // Horner
      var pr = 1, pi = 0;
      for (var k = m - 1; k >= 0; k--) { var nr = pr * re - pi * im + c[k], ni = pr * im + pi * re; pr = nr; pi = ni; }
      return [pr, pi];
    }
    var z = []; for (i = 0; i < m; i++) { var ang = 2 * Math.PI * i / m + 0.4; z.push([0.9 * Math.cos(ang), 0.9 * Math.sin(ang)]); }
    for (it = 0; it < 300; it++) {
      var delta = 0;
      for (i = 0; i < m; i++) {
        var num = ev(z[i][0], z[i][1]), dr = 1, di = 0;
        for (j = 0; j < m; j++) if (j !== i) { var er = z[i][0] - z[j][0], ei = z[i][1] - z[j][1], nr = dr * er - di * ei, ni = dr * ei + di * er; dr = nr; di = ni; }
        var den = dr * dr + di * di + 1e-30, qr = (num[0] * dr + num[1] * di) / den, qi = (num[1] * dr - num[0] * di) / den;
        z[i] = [z[i][0] - qr, z[i][1] - qi]; delta = Math.max(delta, Math.abs(qr) + Math.abs(qi));
      }
      if (delta < 1e-12) break;
    }
    return z;
  };
  // frequency (Hz) of the AR spectral peak between f0 and f1, and the pole closest to it
  DM.peak = function (a, poles, fs, f0, f1) {
    var m = a.length, best = -1, bf = f0;
    for (var f = f0; f <= f1; f += 0.1) {
      var w = 2 * Math.PI * f / fs, re = Math.cos(m * w), im = Math.sin(m * w);
      for (var i = 0; i < m; i++) { re -= a[i] * Math.cos(i * w); im -= a[i] * Math.sin(i * w); }
      var s = 1 / (re * re + im * im); if (s > best) { best = s; bf = f; }
    }
    var wt = 2 * Math.PI * bf / fs, bi = 0, bd = 1e9;
    poles.forEach(function (p, i) { var d = Math.abs(Math.abs(Math.atan2(p[1], p[0])) - wt); if (d < bd) { bd = d; bi = i; } });
    return { f: bf, i: bi, r: Math.hypot(poles[bi][0], poles[bi][1]) };
  };
  DM.auc = function (scores, labels) { // Mann Whitney with ties
    var idx = scores.map(function (s, i) { return i; }).sort(function (p, q) { return scores[p] - scores[q]; });
    var ranks = new Array(scores.length), i = 0;
    while (i < idx.length) { var j = i; while (j + 1 < idx.length && scores[idx[j + 1]] === scores[idx[i]]) j++; for (var k = i; k <= j; k++) ranks[idx[k]] = (i + j) / 2 + 1; i = j + 1; }
    var np = 0, nn = 0, rs = 0; labels.forEach(function (l, i) { if (l) { np++; rs += ranks[i]; } else nn++; });
    return np && nn ? (rs - np * (np + 1) / 2) / (np * nn) : 0.5;
  };
  // ---- leakage simulation: 4 days of 5 min segments, seizures at night, model sees only the clock ----
  DM.leakSim = function () {
    var r = DM.rng(7), seg = 5, n = 4 * 24 * 60 / seg, onsets = [], i;
    var plan = [[0, 3.1], [0, 22.5], [1, 4.2], [1, 21.0], [2, 2.4], [2, 23.2], [3, 3.6], [3, 20.5]]; // day, hour
    plan.forEach(function (p) { onsets.push(Math.round((p[0] * 24 + p[1] + 0.3 * DM.gauss(r)) * 60 / seg)); });
    onsets.sort(function (a, b) { return a - b; });
    function labelsFor(on) { var L = new Array(n).fill(0); on.forEach(function (o) { for (var k = o - 6; k < o; k++) if (k >= 0) L[k] = 1; }); return L; }
    var lab = labelsFor(onsets);
    var t = []; for (i = 0; i < n; i++) t.push(i);
    var tod = t.map(function (k) { return (k * seg / 60) % 24; });
    function knn(trainIdx, testIdx, dist, K, L) {
      return testIdx.map(function (q) {
        var d = trainIdx.map(function (p) { return [dist(p, q), L[p]]; }).sort(function (x, y) { return x[0] - y[0]; });
        var s = 0; for (var k = 0; k < K; k++) s += d[k][1]; return s / K;
      });
    }
    var dAbs = function (p, q) { return Math.abs(p - q); };
    var dTod = function (p, q) { var x = Math.abs(tod[p] - tod[q]); return Math.min(x, 24 - x); };
    var all = t.slice(), rr = DM.rng(11), shuf = all.slice().sort(function () { return rr() - 0.5; });
    var nTest = Math.round(n * 0.2), testR = shuf.slice(0, nTest).sort(function (a, b) { return a - b; }), trainR = shuf.slice(nTest);
    var half = n / 2, trainP = t.filter(function (k) { return k < half; }), testP = t.filter(function (k) { return k >= half; });
    var res = {};
    var s1 = knn(trainR, testR, dAbs, 4, lab); res.random = { test: testR, score: s1, auc: DM.auc(s1, testR.map(function (k) { return lab[k]; })) };
    var s2 = knn(trainP, testP, dAbs, 12, lab); res.pastAbs = { test: testP, score: s2, auc: DM.auc(s2, testP.map(function (k) { return lab[k]; })) };
    var s3 = knn(trainP, testP, dTod, 24, lab); res.pastTod = { test: testP, score: s3, auc: DM.auc(s3, testP.map(function (k) { return lab[k]; })) };
    // fake onsets: test half onsets moved by whole days inside the test half (day 3 <-> day 4), clock of day kept
    var fake = onsets.map(function (o) { if (o < half) return o; var d = o < half + n / 4 ? n / 4 : -n / 4; return o + d; });
    var labF = labelsFor(fake);
    res.fake = { test: testP, score: s3, auc: DM.auc(s3, testP.map(function (k) { return labF[k]; })), onsets: fake, lab: labF };
    return { n: n, seg: seg, onsets: onsets, lab: lab, tod: tod, half: half, res: res };
  };
  root.DM = DM;

  if (typeof document === 'undefined') return;
  // ---------- drawing ----------
  var C = { bg: '#FBFAF7', ink: '#1F1E1B', ink2: '#5F5D50', axis: '#ACA39A', rule: '#D7D2CB', group: '#F1EDE7', acc: '#F76902', accT: '#C45200', tint: '#FAD6BA', slate: '#4C5B66', fail: '#DA291C' };
  var FONT = 'et-book, Georgia, serif';
  function canvasFor(el) {
    var w = el.clientWidth || parseInt(el.style.width), h = el.clientHeight || parseInt(el.style.height), dpr = 2;
    var cv = document.createElement('canvas'); cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px';
    el.appendChild(cv); var g = cv.getContext('2d'); g.scale(dpr, dpr); return { cv: cv, g: g, w: w, h: h };
  }
  function txt(g, s, x, y, size, col, align, weight, italic) {
    g.font = (italic ? 'italic ' : '') + (weight || 400) + ' ' + size + 'px ' + FONT; g.fillStyle = col || C.ink; g.textAlign = align || 'left'; g.fillText(s, x, y);
  }
  function line(g, x1, y1, x2, y2, col, w, dash) { g.beginPath(); g.setLineDash(dash || []); g.strokeStyle = col; g.lineWidth = w || 1; g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); g.setLineDash([]); }
  function dot(g, x, y, r, col, alpha) { g.globalAlpha = alpha == null ? 1 : alpha; g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fillStyle = col; g.fill(); g.globalAlpha = 1; }
  function unitCircle(g, cx, cy, R) {
    line(g, cx - R - 16, cy, cx + R + 16, cy, C.rule, 1); line(g, cx, cy - R - 16, cx, cy + R + 16, C.rule, 1);
    g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.strokeStyle = C.axis; g.lineWidth = 1.5; g.stroke();
    txt(g, '|λ| = 1', cx + R * 0.72 + 6, cy - R * 0.72 - 6, 14, C.ink2);
  }
  var REG = {};

  // ===== D1: sliding window DMD on real chb01 EEG =====
  REG.dmd = function (el) {
    var D = root.CHB01_T8P8, x = D.x, fs = D.fs, T = x.length / fs, onset = D.onset - D.t0;
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h;
    var tx0 = 10, tx1 = 590, ty = 36, th = 110, R = 112, cx = 850, cy = 32 + R;
    var yA = 178, hA = 58, yB = 268, hB = 68;
    var win = 4, m = 10, t = 0, playing = false, last = 0, raf = 0, trail = [], TRACK = [];
    function rhythms(poles) { return poles.filter(function (q) { return q[1] >= -1e-9; }).map(function (q) { return { f: Math.abs(Math.atan2(q[1], q[0])) * fs / (2 * Math.PI), p: Math.hypot(q[0], q[1]) }; }); }
    for (var tt = 0; tt <= T - win; tt += 0.5) {
      var sg = x.slice(Math.round(tt * fs), Math.round(tt * fs) + win * fs), aa = DM.arfit(sg, m, 1e-2), pp = DM.roots(aa), pk0 = DM.peak(aa, pp, fs, 0.5, 20), q0 = pp[pk0.i];
      TRACK.push({ t: tt, p: pk0.r, f: Math.abs(Math.atan2(q0[1], q0[0])) * fs / (2 * Math.PI), all: rhythms(pp) });
    }
    var btn = document.createElement('button'); btn.className = 'demo-btn'; btn.textContent = 'Pause'; btn.style.cssText = 'position:absolute;left:' + (tx1 - 64) + 'px;top:0px';
    el.appendChild(btn);
    btn.onclick = function () { playing = !playing; btn.textContent = playing ? 'Pause' : 'Play'; if (playing) { last = 0; raf = requestAnimationFrame(loop); } };
    c.cv.addEventListener('click', function (e) { var r = c.cv.getBoundingClientRect(), px = (e.clientX - r.left) * (W / r.width); if (px >= tx0 && px <= tx1) { t = Math.max(0, Math.min(T - win, (px - tx0) / (tx1 - tx0) * T - win / 2)); trail = []; draw(); } });
    function X(s) { return tx0 + s / T * (tx1 - tx0); }
    function YA(r) { return yA + hA - (Math.max(0.5, Math.min(1.0, r)) - 0.5) / 0.5 * hA; }
    var LF0 = Math.log(0.5), LF1 = Math.log(32);
    function YB(f) { return yB + hB - (Math.log(Math.max(0.5, Math.min(32, f))) - LF0) / (LF1 - LF0) * hB; }
    function chart(y0, h, ticks, Y, label, unit, key) {
      g.fillStyle = C.group; g.globalAlpha = 0.6; g.fillRect(X(onset), y0, tx1 - X(onset), h); g.globalAlpha = 1;
      line(g, tx0, y0 + h, tx1, y0 + h, C.axis, 1); txt(g, label, tx0, y0 - 6, 15, C.ink2);
      ticks.forEach(function (v) { var yy = Y(v); line(g, tx0, yy, tx1, yy, C.rule, 1, [3, 3]); txt(g, v + unit, tx1 + 6, yy + 4, 13, C.ink2); });
      TRACK.forEach(function (q) { if (q.t > t) return; var xx = X(q.t + win / 2); q.all.forEach(function (z) { if (key === 'f' && z.f < 0.5) return; dot(g, xx, Y(z[key]), 1.6, C.ink2, 0.28); }); });
      g.beginPath(); g.strokeStyle = C.acc; g.lineWidth = 2; var first = true;
      TRACK.forEach(function (q) { if (q.t > t) return; var xx = X(q.t + win / 2), yy = Y(q[key]); if (first) { g.moveTo(xx, yy); first = false; } else g.lineTo(xx, yy); }); g.stroke();
      var hx = X(t + win / 2); line(g, hx, y0, hx, y0 + h, C.acc, 1, [2, 2]);
    }
    function draw() {
      g.clearRect(0, 0, W, H);
      // trace
      var mid = ty + th / 2, sc = th / 2 / 260;
      g.fillStyle = C.group; g.fillRect(X(onset), ty - 8, tx1 - X(onset), th + 16);
      txt(g, 'seizure, as annotated', tx1 - 6, ty + 8, 14, C.accT, 'right');
      g.beginPath(); g.strokeStyle = C.ink2; g.lineWidth = 0.8;
      for (var i = 0; i < x.length; i++) { var px = X(i / fs), py = mid - Math.max(-260, Math.min(260, x[i])) * sc; if (i) g.lineTo(px, py); else g.moveTo(px, py); }
      g.stroke();
      line(g, X(onset), ty - 12, X(onset), yB + hB, C.acc, 1.5);
      txt(g, 'chb01, file 03, channel T8 to P8, real recording', tx0, 18, 15, C.ink2);
      g.globalAlpha = 0.22; g.fillStyle = C.acc; g.fillRect(X(t), ty - 4, X(t + win) - X(t), th + 8); g.globalAlpha = 1;
      g.strokeStyle = C.acc; g.lineWidth = 1.5; g.strokeRect(X(t), ty - 4, X(t + win) - X(t), th + 8);
      // the two tracks: radius and frequency of every rhythm over time, the strongest in orange
      chart(yA, hA, [0.6, 0.8, 1.0], YA, 'persistence of each rhythm: closer to 1 = lasts longer', '', 'p');
      chart(yB, hB, [1, 3, 10, 30], YB, 'frequency of each rhythm', ' Hz', 'f');
      for (var s2 = -50; s2 <= 40; s2 += 10) { var xx = X(s2 + onset); line(g, xx, yB + hB, xx, yB + hB + 5, C.axis, 1); txt(g, (s2 > 0 ? '+' : s2 < 0 ? '−' : '') + Math.abs(s2) + ' s', xx, yB + hB + 21, 14, C.ink2, 'center'); }
      // dmd on the current window
      var a0 = Math.round(t * fs), seg = x.slice(a0, a0 + win * fs);
      var a = DM.arfit(seg, m, 1e-2), poles = DM.roots(a), pk = DM.peak(a, poles, fs, 0.5, 20);
      trail.push(poles); if (trail.length > 10) trail.shift();
      unitCircle(g, cx, cy, R);
      trail.forEach(function (ps, k) { if (k < trail.length - 1) ps.forEach(function (p) { dot(g, cx + p[0] * R, cy - p[1] * R, 3, C.ink2, 0.08 + 0.03 * k); }); });
      poles.forEach(function (p) { dot(g, cx + p[0] * R, cy - p[1] * R, 5, C.ink2, 0.9); });
      var p = poles[pk.i]; dot(g, cx + p[0] * R, cy - p[1] * R, 8, C.acc); dot(g, cx + p[0] * R, cy + p[1] * R, 8, C.acc);
      var rel = t + win / 2 - onset, pf = Math.abs(Math.atan2(p[1], p[0])) * fs / (2 * Math.PI);
      txt(g, 'all 10 eigenvalues of this window’s K', cx, 18, 16, C.ink2, 'center');
      txt(g, (rel >= 0 ? '+' : '−') + Math.abs(rel).toFixed(0) + ' s from onset', cx, cy + R + 34, 20, rel >= 0 ? C.accT : C.ink, 'center', 600);
      txt(g, 'strongest rhythm: ' + pf.toFixed(1) + ' Hz, persistence ' + pk.r.toFixed(2), cx, cy + R + 58, 16, C.accT, 'center');
      txt(g, 'orange: the strongest rhythm (most power), gray: the others', cx, cy + R + 82, 14, C.ink2, 'center');
    }
    function loop(ts) {
      if (!playing) return;
      if (last) { t += (ts - last) / 1000 * 6; if (t > T - win) t = 0, trail = []; }
      last = ts; draw(); raf = requestAnimationFrame(loop);
    }
    return {
      start: function () { if (!playing) { playing = true; btn.textContent = 'Pause'; last = 0; raf = requestAnimationFrame(loop); } },
      stop: function () { playing = false; cancelAnimationFrame(raf); },
      step: function () {}, draw: draw
    };
  };

  // ===== D2: a clock that never sees EEG, under four tests =====
  REG.leak = function (el) {
    var S = DM.leakSim(), c = canvasFor(el), g = c.g, W = c.w, H = c.h, state = 0, anim = 0, raf = 0;
    var x0 = 10, x1 = W - 300, n = S.n;
    function X(k) { return x0 + k / n * (x1 - x0); }
    var MODES = [null,
      { key: 'random', name: 'Random split', feat: 'feature: time stamp', note: 'every test segment has neighbors from the same seizure' },
      { key: 'pastAbs', name: 'Train on the past only', feat: 'feature: time stamp', note: 'no neighbors left in the future' },
      { key: 'pastTod', name: 'Past only, clock of day', feat: 'feature: hour of the day', note: 'seizures here come mostly at night' },
      { key: 'fake', name: 'Same model, fake seizure times', feat: 'onsets moved by whole days', note: 'it scores just as well: a shortcut' }];
    function draw(prog) {
      g.clearRect(0, 0, W, H);
      var yL = 40, yS = 120, hS = 190, mode = MODES[state];
      // nights
      for (var d = 0; d < 4; d++) { var a = X(d * 288), b = X(d * 288 + 72); g.fillStyle = '#EEF0F2'; g.fillRect(a, yL - 18, b - a, yS + hS - yL + 26); txt(g, 'day ' + (d + 1), X(d * 288 + 144), yL - 24, 14, C.ink2, 'center'); }
      txt(g, 'night', X(36), yS + hS + 22, 13, C.ink2, 'center');
      var lab = state === 4 ? S.res.fake.lab : S.lab, ons = state === 4 ? S.res.fake.onsets : S.onsets;
      for (var k = 0; k < n; k++) { if (lab[k]) { g.fillStyle = C.acc; g.fillRect(X(k), yL, Math.max(1.2, X(k + 1) - X(k)), 22); } }
      g.strokeStyle = C.axis; g.lineWidth = 1; g.strokeRect(x0, yL, x1 - x0, 22);
      ons.forEach(function (o) { line(g, X(o), yL - 6, X(o), yL + 28, state === 4 ? C.fail : C.ink, 1.5); });
      txt(g, state === 4 ? 'labels from fake seizure times' : 'orange: the 30 min before each seizure', x0, yL + 44, 14, state === 4 ? C.fail : C.ink2);
      if (!mode) { txt(g, 'A model that only knows when each 5 minute segment was recorded', x0, yS + 40, 18, C.ink); return; }
      var r = S.res[mode.key], show = Math.floor(r.test.length * prog);
      if (mode.key !== 'random') { g.globalAlpha = 0.5; g.fillStyle = C.group; g.fillRect(x0, yS, X(S.half) - x0, hS); g.globalAlpha = 1; txt(g, 'training data', (x0 + X(S.half)) / 2, yS + hS / 2 + 5, 15, C.ink2, 'center'); }
      line(g, x0, yS + hS, x1, yS + hS, C.axis, 1);
      for (var i = 0; i < show; i++) {
        var q = r.test[i], s = r.score[i], hh = Math.max(1, s * hS);
        g.fillStyle = lab[q] ? C.acc : C.slate; g.globalAlpha = lab[q] ? 1 : 0.35; g.fillRect(X(q), yS + hS - hh, Math.max(1.2, X(q + 1) - X(q)), hh); g.globalAlpha = 1;
      }
      txt(g, 'bars: the model’s warning score on test segments', x0, yS + hS + 40, 14, C.ink2);
      // readout
      var rx = W - 270;
      txt(g, mode.name, rx, 48, 20, C.ink, 'left', 600); txt(g, mode.feat, rx, 72, 15, C.ink2);
      var aucShown = 0.5 + (r.auc - 0.5) * prog;
      txt(g, aucShown.toFixed(2), rx, 150, 64, state === 4 ? C.fail : (r.auc > 0.8 ? C.accT : C.ink), 'left', 400);
      txt(g, 'AUC, 0.5 is chance', rx, 176, 15, C.ink2);
      if (state === 4) txt(g, 'real seizures: ' + S.res.pastTod.auc.toFixed(2), rx, 202, 16, C.ink);
      txt(g, mode.note, rx, 232, 15, C.ink2, 'left', 400, true);
    }
    function play() { cancelAnimationFrame(raf); var t0 = 0; function f(ts) { if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 1400); draw(p); if (p < 1) raf = requestAnimationFrame(f); } raf = requestAnimationFrame(f); }
    return { start: function () { draw(1); }, stop: function () { cancelAnimationFrame(raf); }, step: function (f) { var ns = f + 1; if (ns !== state) { state = Math.max(0, Math.min(4, ns)); play(); } }, draw: function () { draw(1); } };
  };

  // ===== D3: a ball in a flattening valley (critical slowing down) =====
  REG.tip = function (el) {
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h, r = DM.rng(5), k = 1, kT = 1, xs = [], xv = 0, raf = 0, on = false, tipped = false, ph = 0, phT = 0;
    var dt = 0.05, sig = 0.35, UH = 1.8, UR = 3.6, D = 2.2, cx = 95, sx = 36, sy = 34, base = H - 110;
    function V(u) { var vh = 0.5 * k * UH * UH; if (u <= UH) return 0.5 * k * u * u; var z = (u - UR) / (UR - UH); return vh - D * (1 - z * z); }
    function Y(u) { return base - V(u) * sy; }
    function draw() {
      g.clearRect(0, 0, W, H);
      txt(g, 'A toy: a ball in a landscape', 0, 22, 17, C.ink, 'left', 600);
      txt(g, 'simulated: ball = brain state, kicked by noise', 0, 44, 14, C.ink2);
      txt(g, tipped ? 'the valley is gone: the ball falls into a seizure' : k > 0.5 ? 'deep valley: kicks fade fast' : 'shallow valley: kicks fade slowly', 0, 68, 15, tipped || k < 0.5 ? C.accT : C.ink2, 'left', 600);
      g.beginPath(); g.strokeStyle = C.ink2; g.lineWidth = 2;
      for (var u = -2.3; u <= 5.41; u += 0.05) { var px = cx + u * sx, py = Y(u); if (u === -2.3) g.moveTo(px, py); else g.lineTo(px, py); }
      g.stroke();
      txt(g, 'normal', cx, base + 26, 15, C.ink2, 'center');
      txt(g, 'seizure', cx + UR * sx, Y(UR) + 26, 15, C.accT, 'center', 600);
      var u0 = tipped ? xv : Math.max(-2.3, Math.min(UH - 0.05, xv));
      dot(g, cx + u0 * sx, Y(u0) - 11, 11, C.acc);
      var x0 = 340, x1 = W - 10, mid = 78;
      txt(g, 'position of the ball over time', x0, 22, 14, C.ink2);
      line(g, x0, mid, x1, mid, C.rule, 1);
      g.beginPath(); g.strokeStyle = C.ink2; g.lineWidth = 1.2;
      xs.forEach(function (v, i) { var px = x0 + i / 300 * (x1 - x0), py = mid - Math.max(-3, Math.min(3, v)) * 16; if (i) g.lineTo(px, py); else g.moveTo(px, py); });
      g.stroke();
      // persistence across the three stages
      var cy0 = 160, cy1 = H - 40, cxA = x0 + 30, cxB = x1 - 40;
      function PX(s_) { return cxA + s_ / 2 * (cxB - cxA); } function PY(v) { return cy1 - (v - 0.5) / 0.52 * (cy1 - cy0); }
      function pv(s_) { return s_ <= 1 ? 0.6 + 0.38 * (1 - Math.pow(1 - s_, 2)) : 0.98 + 0.02 * (s_ - 1); }
      txt(g, 'persistence', x0, cy0 - 22, 18, C.accT, 'left', 700); txt(g, 'share of a kick kept per step', x0 + 98, cy0 - 22, 14, C.ink2);
      line(g, x0, PY(1), x1, PY(1), C.axis, 1, [4, 4]); txt(g, '1 = never fades', PX(0) - 8, PY(1) - 6, 13, C.ink2, 'left');
      txt(g, '0.6', x0 + 2, PY(0.6) + 4, 12, C.ink2);
      g.beginPath(); g.strokeStyle = C.acc; g.lineWidth = 3;
      for (var q = 0; q <= ph + 1e-6; q += 0.02) { var X_ = PX(q), Y_ = PY(pv(q)); if (q) g.lineTo(X_, Y_); else g.moveTo(X_, Y_); }
      g.stroke();
      dot(g, PX(ph), PY(pv(ph)), 7, C.acc);
      txt(g, pv(ph).toFixed(2), PX(ph), PY(pv(ph)) + 26, 20, C.accT, 'center', 700);
      ['deep valley', 'flattening', 'tipped'].forEach(function (lab, j) { var on_ = Math.abs(ph - j) < 0.5; txt(g, lab, PX(j), H - 8, 15, on_ ? C.accT : C.ink2, 'center', on_ ? 700 : 400); line(g, PX(j), cy1 + 4, PX(j), cy1 + 10, C.axis, 1); });
    }
    function loop() {
      if (!on) return;
      k += (kT - k) * 0.01; ph += (phT - ph) * 0.02;
      if (tipped) { xv += (UR - xv) * 0.04; }
      else for (var s = 0; s < 2; s++) { xv += -k * xv * dt + sig * Math.sqrt(dt) * DM.gauss(r); xv = Math.max(-2.3, Math.min(UH - 0.05, xv)); xs.push(xv); if (xs.length > 300) xs.shift(); }
      draw(); raf = requestAnimationFrame(loop);
    }
    return { start: function () { on = true; loop(); }, stop: function () { on = false; cancelAnimationFrame(raf); },
      step: function (f) { kT = f >= 0 ? 0.04 : 1; phT = Math.max(0, Math.min(2, f + 1)); var tp = f >= 1; if (tipped && !tp) xv = 0; tipped = tp; }, draw: function () { ph = phT; draw(); } };
  };

  // ===== D4: all eigenvalues decay, the signal still grows first (non normal operator) =====
  REG.nonnormal = function (el) {
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h, coup = 0, target = 0, raf = 0, on = false, l1 = 0.92, l2 = 0.85, t = 0, N = 40, hold = 0, MX = 5;
    function sim(cp) { var a = 1, b = 0, A = [], B = []; for (var k = 0; k <= N; k++) { A.push(a); B.push(b); var nb = l1 * b + cp * a; a = l2 * a; b = nb; } return [A, B]; }
    function draw() {
      g.clearRect(0, 0, W, H);
      var s = sim(coup), A = s[0], B = s[1], i = Math.min(N, Math.floor(t)), by = H - 90, bh = Math.min(200, H - 170), bw = 64;
      txt(g, 'A toy model, not data: two rhythms A and B', 0, 22, 17, C.ink, 'left', 600); txt(g, 'kick A once, then step forward, step ' + i, 0, 44, 14, C.ink2);
      [[30, A[i], 'A', 'keeps 85%', C.slate], [190, B[i], 'B', 'keeps 92%', C.acc]].forEach(function (q) {
        g.strokeStyle = C.rule; g.lineWidth = 1; g.strokeRect(q[0], by - bh, bw, bh);
        var hh = Math.min(MX, q[1]) / MX * bh; g.fillStyle = q[4]; g.fillRect(q[0], by - hh, bw, hh);
        txt(g, q[1].toFixed(2), q[0] + bw / 2, by - hh - 8, 15, C.ink, 'center');
        txt(g, q[2], q[0] + bw / 2, by + 24, 20, q[4], 'center', 600); txt(g, q[3] + ' per step', q[0] + bw / 2, by + 44, 14, C.ink2, 'center');
      });
      if (coup > 0.05) {
        var ax0 = 30 + bw + 8, ax1 = 190 - 8, ay = by - bh / 2;
        line(g, ax0, ay, ax1, ay, C.acc, 2.5); g.beginPath(); g.moveTo(ax1, ay); g.lineTo(ax1 - 10, ay - 6); g.lineTo(ax1 - 10, ay + 6); g.closePath(); g.fillStyle = C.acc; g.fill();
        txt(g, 'A pushes B', (ax0 + ax1) / 2, ay - 12, 15, C.accT, 'center', 600); txt(g, '×' + coup.toFixed(1), (ax0 + ax1) / 2, ay + 22, 15, C.accT, 'center', 600);
      }
      var x0 = 340, x1 = W - 10, y0 = by, y1 = 50;
      function P(v) { return y0 - Math.min(MX, v) / MX * (y0 - y1); }
      function X(k) { return x0 + k / N * (x1 - x0); }
      line(g, x0, y0, x1, y0, C.axis, 1); line(g, x0, y0, x0, y1, C.axis, 1);
      line(g, x0, P(1), x1, P(1), C.rule, 1, [4, 4]); txt(g, 'size of the kick', x1, P(1) - 6, 13, C.ink2, 'right');
      [[A, C.slate], [B, C.acc]].forEach(function (q) {
        g.beginPath(); g.strokeStyle = q[1]; g.lineWidth = 2.5;
        for (var k = 0; k <= i; k++) { if (k) g.lineTo(X(k), P(q[0][k])); else g.moveTo(X(k), P(q[0][k])); }
        g.stroke(); dot(g, X(i), P(q[0][i]), 5, q[1]); txt(g, q[1] === C.acc ? 'B' : 'A', X(i) + 9, P(q[0][i]) - 7, 16, q[1], 'left', 600);
      });
      txt(g, 'steps', x1, y0 + 20, 13, C.ink2, 'right'); txt(g, 'strength', x0 + 6, y1 + 4, 13, C.ink2);
      var pk = Math.max.apply(null, B);
      if (pk > 1.05 && i >= 8) txt(g, 'B grows to ×' + pk.toFixed(1) + ', then fades', x1, y1 - 14, 20, C.accT, 'right', 600);
      txt(g, 'eigenvalues of K: 0.85 and 0.92, with or without the push', 0, H - 8, 15, C.ink2);
    }
    function loop() {
      if (!on) return;
      coup += (target - coup) * 0.15;
      if (t < N) t += 0.12; else if (++hold > 90) { hold = 0; t = 0; }
      draw(); raf = requestAnimationFrame(loop);
    }
    return { start: function () { on = true; loop(); }, stop: function () { on = false; cancelAnimationFrame(raf); },
      step: function (f) { var nt = f >= 0 ? 1.4 : 0; if (nt !== target) { t = 0; hold = 0; } target = nt; }, draw: draw };
  };

  // ===== D0: cover, real EEG around a seizure drawn in delay coordinates, slowly turning =====
  REG.attractor = function (el) {
    var D = root.CHB01_T8P8, fs = D.fs, on0 = Math.round((D.onset - D.t0) * fs), PRE = 10, POST = 10, SPEED = 2.5;
    var x = D.x.slice(on0 - PRE * fs, on0 + POST * fs), on = PRE * fs;  // 10 s before to 10 s after onset, played at 2.5x: one pass in 8 s
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h, tau = 5, raf = 0, live = false, ang = 0.6;
    var xs = x.map(function (v, i) { var s = 0, w = 0; for (var j = -4; j <= 4; j++) { var k = i + j; if (k < 0 || k >= x.length) continue; var ww = 5 - Math.abs(j); s += ww * x[k]; w += ww; } return s / w; });
    var sorted = xs.map(Math.abs).sort(function (a, b) { return a - b; }), sc = sorted[Math.floor(sorted.length * 0.995)] * 1.05;
    var P = []; for (var i = 2 * tau; i < xs.length; i++) P.push([Math.tanh(1.3 * xs[i] / sc), Math.tanh(1.3 * xs[i - tau] / sc), Math.tanh(1.3 * xs[i - 2 * tau] / sc), i >= on]);
    function proj(p, a) {
      var ca = Math.cos(a), sa = Math.sin(a), X = p[0] * ca + p[2] * sa, Z = -p[0] * sa + p[2] * ca, Y = p[1];
      var tilt = 0.35, Y2 = Y * Math.cos(tilt) - Z * Math.sin(tilt), Z2 = Y * Math.sin(tilt) + Z * Math.cos(tilt), s = 1 / (1 + 0.25 * Z2);
      var R = Math.min(W, HA) * 0.30; return [W / 2, HA / 2 + 14].map(function (o, j) { return j ? o - Y2 * s * R : o + X * s * R; });
    }
    var HA = H - 104, tl0 = 30, tl1 = W - 18, tlY = H - 52, tlH = 26, T = x.length / fs, onS = on / fs;
    function TX(t) { return tl0 + t / T * (tl1 - tl0); }
    var MM = []; for (var px = 0; px < tl1 - tl0; px++) { var a0 = Math.floor(px / (tl1 - tl0) * xs.length), a1 = Math.max(a0 + 1, Math.floor((px + 1) / (tl1 - tl0) * xs.length)), mn = 1e9, mx = -1e9; for (var q = a0; q < a1; q++) { mn = Math.min(mn, xs[q]); mx = Math.max(mx, xs[q]); } MM.push([mn, mx, a0 >= on]); }
    function axes(a) {
      var labs = ['x(t)', 'x(t \u2212 78 ms)', 'x(t \u2212 156 ms)'], E = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], o = proj([0, 0, 0], a);
      E.forEach(function (e, j) {
        var n = proj(e.map(function (v) { return -1.0 * v; }), a), p = proj(e.map(function (v) { return 1.0 * v; }), a);
        line(g, n[0], n[1], p[0], p[1], C.axis, 1);
        var dx = p[0] - o[0], dy = p[1] - o[1], L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L;
        g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(p[0] - 9 * ux - 4 * uy, p[1] - 9 * uy + 4 * ux); g.lineTo(p[0] - 9 * ux + 4 * uy, p[1] - 9 * uy - 4 * ux); g.closePath(); g.fillStyle = C.axis; g.fill();
        var al = ux < -0.3 ? 'right' : ux > 0.3 ? 'left' : 'center', lx = p[0] + 12 * ux;
        lx = al === 'right' ? Math.max(lx, 104) : al === 'left' ? Math.min(lx, W - 104) : Math.max(56, Math.min(W - 56, lx));
        txt(g, labs[j], lx, Math.max(16, p[1] + 12 * uy + 5), 15, C.ink2, al, 400, true);
      });
    }
    function timeline(head) {
      var mid = tlY;
      [[false, C.ink2], [true, C.acc]].forEach(function (st) {
        g.beginPath(); g.strokeStyle = st[1]; g.lineWidth = 1; var first = true;
        for (var k = 0; k < xs.length; k++) { if ((k >= on) !== st[0]) continue; var xx = TX(k / fs), yy = mid - Math.tanh(1.3 * xs[k] / sc) * tlH; if (first) { g.moveTo(xx, yy); first = false; } else g.lineTo(xx, yy); }
        g.stroke();
      });
      line(g, TX(onS), mid - tlH - 8, TX(onS), mid + tlH + 4, C.ink, 1.5);
      txt(g, 'onset', TX(onS) + 5, mid - tlH - 2, 14, C.ink, 'left', 600);
      [-10, -5, 0, 5].forEach(function (s_) { var xx = TX(onS + s_); if (xx < tl0 - 1 || xx > tl1 + 1) return; line(g, xx, mid + tlH + 4, xx, mid + tlH + 9, C.axis, 1); txt(g, s_ === 0 ? '0 s' : (s_ > 0 ? '+' : '\u2212') + Math.abs(s_) + ' s', xx, mid + tlH + 24, 13, C.ink2, 'center'); });
      txt(g, '+10 s', tl1, mid + tlH + 24, 13, C.ink2, 'right');
      if (head < P.length) {
        var t = (head + 2 * tau) / fs, xx = TX(t), rel = t - onS;
        g.globalAlpha = 0.18; g.fillStyle = C.acc; g.fillRect(TX(Math.max(0, t - 0.6)), mid - tlH - 4, xx - TX(Math.max(0, t - 0.6)), 2 * tlH + 8); g.globalAlpha = 1;
        line(g, xx, mid - tlH - 6, xx, mid + tlH + 6, rel >= 0 ? C.accT : C.ink, 2);
        txt(g, (rel >= 0 ? '+' : '\u2212') + Math.abs(rel).toFixed(0) + ' s', W - 18, 22, 22, rel >= 0 ? C.accT : C.ink, 'right', 600);
        txt(g, rel >= 0 ? 'into the seizure' : 'before onset', W - 18, 42, 14, C.ink2, 'right');
      }
    }
    function draw(ts) {
      ang = 0.6 + (ts || 0) / 1000 * 0.35;
      var head = Math.floor(((ts || 0) / 1000 * fs * SPEED) % (P.length + fs));
      g.clearRect(0, 0, W, H); g.lineJoin = 'round';
      axes(ang);
      [[true, C.acc, 0.35, 1.0], [false, C.ink2, 0.6, 0.8]].forEach(function (st) {
        g.beginPath(); g.strokeStyle = st[1]; g.globalAlpha = st[2]; g.lineWidth = st[3]; var started = false;
        for (var k = 0; k < P.length; k += 1) { if (P[k][3] !== st[0]) { started = false; continue; } var q = proj(P[k], ang); if (!started) { g.moveTo(q[0], q[1]); started = true; } else g.lineTo(q[0], q[1]); }
        g.stroke();
      });
      g.globalAlpha = 1;
      if (head < P.length) {
        var k0 = Math.max(0, head - Math.round(fs * 0.6));
        g.beginPath(); g.lineWidth = 2.4; g.strokeStyle = P[head][3] ? C.accT : C.ink;
        for (var k2 = k0; k2 <= head; k2++) { var q2 = proj(P[k2], ang); if (k2 === k0) g.moveTo(q2[0], q2[1]); else g.lineTo(q2[0], q2[1]); }
        g.stroke(); var qh = proj(P[head], ang); dot(g, qh[0], qh[1], 4.5, P[head][3] ? C.acc : C.ink);
      }
      timeline(head);
    }
    function loop(ts) { if (!live) return; draw(ts); raf = requestAnimationFrame(loop); }
    return { start: function () { if (!live) { live = true; raf = requestAnimationFrame(loop); } }, stop: function () { live = false; cancelAnimationFrame(raf); },
      step: function () {}, draw: function () { draw(9000); } };
  };

  // ===== D5: what one eigenvalue means, drag it =====
  REG.eig = function (el) {
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h, raf = 0, live = false;
    var cx = 190, cy = H / 2 + 6, R = Math.min(150, H / 2 - 40), N = 60;
    var lam = { r: 0.93, a: 0.35 }, goal = { r: 0.93, a: 0.35 }, many = 0, manyGoal = 0, drag = false, sweep = 0;
    var EXTRA = [{ r: 0.97, a: 0.12, w: 0.8 }, { r: 0.80, a: 1.3, w: 0.5 }];
    var PRESET = [{ r: 0.93, a: 0.35 }, { r: 1.0, a: 0.35 }, { r: 1.035, a: 0.35 }, { r: 0.93, a: 0.9 }, { r: 0.93, a: 0.35 }];
    function pos(e) { var r = c.cv.getBoundingClientRect(); return [(e.clientX - r.left) * (W / r.width), (e.clientY - r.top) * (H / r.height)]; }
    var snap = false, SNAP_IN = 0.05, SNAP_OUT = 0.13;
    function setFrom(p) { var dx = (p[0] - cx) / R, dy = (cy - p[1]) / R, rr = Math.hypot(dx, dy), d = Math.abs(rr - 1);
      snap = snap ? d < SNAP_OUT : d < SNAP_IN; if (snap) rr = 1;
      goal.r = lam.r = Math.max(0.3, Math.min(1.12, rr)); goal.a = lam.a = Math.max(0.05, Math.min(Math.PI - 0.05, Math.abs(Math.atan2(dy, dx)))); }
    c.cv.addEventListener('pointerdown', function (e) { var p = pos(e); if (Math.hypot(p[0] - cx, p[1] - cy) < R * 1.3) { drag = true; setFrom(p); c.cv.setPointerCapture(e.pointerId); } });
    c.cv.addEventListener('pointermove', function (e) { if (drag) setFrom(pos(e)); });
    c.cv.addEventListener('pointerup', function () { drag = false; });
    c.cv.style.cursor = 'grab';
    function sig(r, a, k) { return Math.pow(r, k) * Math.cos(a * k); }
    function draw() {
      g.clearRect(0, 0, W, H);
      unitCircle(g, cx, cy, R);
      if (snap || Math.abs(lam.r - 1) < 0.003) { g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.strokeStyle = C.acc; g.globalAlpha = 0.5; g.lineWidth = 4; g.stroke(); g.globalAlpha = 1; }
      var px = cx + lam.r * Math.cos(lam.a) * R, py = cy - lam.r * Math.sin(lam.a) * R;
      line(g, cx, cy, px, py, C.acc, 2);
      g.beginPath(); g.strokeStyle = C.slate; g.lineWidth = 2; g.arc(cx, cy, 42, -lam.a, 0); g.stroke();
      txt(g, 'θ', cx + 52 * Math.cos(lam.a / 2) + 2, cy - 52 * Math.sin(lam.a / 2) + 8, 22, C.slate, 'left', 400, true);
      txt(g, 'r', (cx + px) / 2 - 18, (cy + py) / 2 - 6, 22, C.accT, 'left', 600, true);
      if (many > 0.02) EXTRA.forEach(function (e) { [1, -1].forEach(function (s) { dot(g, cx + e.r * Math.cos(e.a) * R, cy - s * e.r * Math.sin(e.a) * R, 6, C.slate, many); }); });
      dot(g, px, cy + lam.r * Math.sin(lam.a) * R, 7, C.acc, 0.45); dot(g, px, py, 10, C.acc);
      txt(g, 'drag the orange dot', cx, cy + R + 34, 15, C.ink2, 'center');
      var rx = 410;
      var dk = -Math.log(lam.r), fate = lam.r < 0.995 ? 'keeps ' + Math.round(lam.r * 100) + '% each step: fades' : lam.r > 1.005 ? 'above 1: it grows' : 'lasts forever';
      txt(g, 'persistence', rx, 40, 20, C.accT); txt(g, 'r = ' + lam.r.toFixed(2), rx + 112, 41, 27, C.accT, 'left', 700); txt(g, Math.abs(dk) < 0.005 ? 'lasts forever' : fate, rx + 250, 40, 20, C.ink2);
      txt(g, 'frequency', rx, 76, 20, C.slate); txt(g, 'θ = ' + lam.a.toFixed(2), rx + 112, 77, 27, C.slate, 'left', 700); txt(g, '= ' + (lam.a * 256 / (2 * Math.PI)).toFixed(1) + ' Hz at 256 samples/s', rx + 250, 76, 20, C.ink2);
      // the matrix behind it: a generic 2 by 2 K (a rotation and scaling seen in skewed coordinates), so its entries do not show the eigenvalue directly
      var ka = lam.r * Math.cos(lam.a), kb = lam.r * Math.sin(lam.a), mx0 = 950, mx1 = W - 24;
      var S = [[1, 0.6], [0.2, 1]], dS = 0.88, Si = [[1 / dS, -0.6 / dS], [-0.2 / dS, 1 / dS]], M = [[ka, -kb], [kb, ka]];
      function mul(X, Y) { return [[X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]], [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]]]; }
      var KK = M;
      function f2(v) { return v.toFixed(2).replace('-', '−'); }
      if (many < 0.5) {
      txt(g, 'K =', mx0 - 12, 62, 20, C.ink, 'right', 400, true);
      [[mx0, 1], [mx1, -1]].forEach(function (bk) { line(g, bk[0], 26, bk[0], 88, C.ink, 1.5); line(g, bk[0], 26, bk[0] + 7 * bk[1], 26, C.ink, 1.5); line(g, bk[0], 88, bk[0] + 7 * bk[1], 88, C.ink, 1.5); });
      var cA = mx0 + (mx1 - mx0) * 0.3, cB = mx0 + (mx1 - mx0) * 0.72;
      txt(g, f2(KK[0][0]), cA, 50, 19, C.ink, 'center'); txt(g, f2(KK[0][1]), cB, 50, 19, C.ink, 'center');
      txt(g, f2(KK[1][0]), cA, 80, 19, C.ink, 'center'); txt(g, f2(KK[1][1]), cB, 80, 19, C.ink, 'center');
      }
      if (many > 0.5) txt(g, 'here K is 6 by 6: 6 eigenvalues', mx1, 112, 17, C.accT, 'right', 600);
      else {
        var rs = lam.r.toFixed(2), as = lam.a.toFixed(2);
        txt(g, f2(ka) + ' = ' + rs + '·cos ' + as + ',   ' + f2(Math.abs(kb)) + ' = ' + rs + '·sin ' + as + ',   so eig(K) = ' + rs + '·e^(±' + as + 'i)', rx, 118, 16, C.axis);
      }
      var x0 = rx, x1 = W - 20, yM = H / 2 + 72, amp = (H - 130) / 2 - 42;
      line(g, x0, yM, x1, yM, C.rule, 1);
      txt(g, many > 0.5 ? 'several eigenvalues: the signal is the sum of their modes' : 'this mode over time: r to the power k, times cos(θk)', x0, yM - amp - 4, 17, C.ink2);
      var kmax = Math.min(N, sweep);
      function curve(f, col, w, alpha) {
        g.beginPath(); g.strokeStyle = col; g.lineWidth = w; g.globalAlpha = alpha;
        var top = Math.max(1.6, Math.pow(lam.r, N) * 1.05);
        for (var k = 0; k <= kmax; k += 0.25) { var yy = yM - Math.max(-top, Math.min(top, f(k))) * amp / top, xx = x0 + k / N * (x1 - x0); if (k) g.lineTo(xx, yy); else g.moveTo(xx, yy); }
        g.stroke(); g.globalAlpha = 1;
      }
      curve(function (k) { return Math.pow(lam.r, k); }, C.axis, 1.2, 1); curve(function (k) { return -Math.pow(lam.r, k); }, C.axis, 1.2, 1);
      curve(function (k) { return sig(lam.r, lam.a, k); }, C.acc, 2.5, 1 - 0.6 * many);
      if (many > 0.02) curve(function (k) { var s = sig(lam.r, lam.a, k); EXTRA.forEach(function (e) { s += e.w * sig(e.r, e.a, k); }); return s / 1.6; }, C.slate, 2.5, many);
      txt(g, 'step k', x1, yM + amp + 30, 15, C.ink2, 'right');
    }
    function loop() {
      if (!live) return;
      if (!drag) { lam.r += (goal.r - lam.r) * 0.08; lam.a += (goal.a - lam.a) * 0.08; }
      many += (manyGoal - many) * 0.08; sweep = sweep >= N + 25 ? 0 : sweep + 0.5;
      draw(); raf = requestAnimationFrame(loop);
    }
    return { start: function () { if (!live) { live = true; loop(); } }, stop: function () { live = false; cancelAnimationFrame(raf); },
      step: function (f) { snap = false; var p = PRESET[Math.min(PRESET.length - 1, f + 1)]; goal.r = p.r; goal.a = p.a; manyGoal = f >= 3 ? 1 : 0; },
      draw: function () { sweep = N; draw(); } };
  };

  // ===== the 3 channel EEG of the worked example, playing: a sweep runs across the 4 s window and reads out x(t) =====
  REG.trace3 = function (el) {
    var E = root.CHB01_3CH, c = canvasFor(el), g = c.g, W = c.w, H = c.h, raf = 0, live = false, win = 'before', t0 = 0, head = 255;
    var X0 = 70, X1 = 380;
    function draw() {
      g.clearRect(0, 0, W, H);
      var w = E.win[win], n = w.x[0].length, h = Math.max(1, Math.min(n - 1, Math.floor(head)));
      function xs(j) { return X0 + j / (n - 1) * (X1 - X0); }
      E.ch.forEach(function (ch, k) {
        var sp = (H - 30) / 3, yc = 14 + k * sp, v = w.x[k];
        txt(g, ch, 62, yc + 4, 13, C.ink2, 'right');
        function seg(a, b, col, lw) { g.beginPath(); g.strokeStyle = col; g.lineWidth = lw; for (var j = a; j <= b; j++) { var y = yc - Math.max(-150, Math.min(150, v[j])) * sp * 0.0029; if (j === a) g.moveTo(xs(j), y); else g.lineTo(xs(j), y); } g.stroke(); }
        seg(h, n - 1, C.rule, 0.8); seg(0, h, C.ink2, 0.9);
        dot(g, xs(h), yc - Math.max(-150, Math.min(150, v[h])) * sp * 0.0029, 3, C.acc);
      });
      var tx = xs(h); line(g, tx, 4, tx, H - 22, C.acc, 1.5); txt(g, 't', tx + 4, 8, 14, C.accT, 'left', 400, true);
      var vals = [0, 1, 2].map(function (k) { return Math.round(w.x[k][h]).toString().replace('-', '−'); });
      txt(g, 'x(t) = (' + vals.join(', ') + ') µV', X0, H - 4, 13, C.axis);
    }
    function loop(ts) {
      if (!live) return;
      if (!t0) t0 = ts || 0;
      head = (((ts || 0) - t0) / 1000 * E.fs) % 256;
      draw(); raf = requestAnimationFrame(loop);
    }
    return { start: function () { if (!live) { live = true; t0 = 0; raf = requestAnimationFrame(loop); } }, stop: function () { live = false; cancelAnimationFrame(raf); },
      step: function (f) { var nw = f >= 2 ? 'seizure' : 'before'; if (nw !== win) { win = nw; t0 = 0; } },
      draw: function () { head = 128; draw(); } };
  };

  // ===== the lift decides: DMD vs EDMD on a toy system that is not linear in its raw coordinates =====
  REG.lift3 = function (el) {
    var c = canvasFor(el), g = c.g, W = c.w, H = c.h, raf = 0, live = false, step = -1, t0 = 0, prog = 1;
    function run(x, y, n) { var o = [[x, y]]; for (var k = 0; k < n; k++) { var nx = 0.9 * x, ny = 0.5 * y + 0.5 * x * x; x = nx; y = ny; o.push([x, y]); } return o; }
    // DMD: least squares 2 by 2 K from six training trajectories
    var ics = [[1.4, -0.6], [-1.4, -0.6], [1.0, 2.5], [-1.0, 2.5], [0.5, 1.0], [-0.5, 0.0]], Sxx = [[0, 0], [0, 0]], Syx = [[0, 0], [0, 0]];
    ics.forEach(function (ic) { var tr = run(ic[0], ic[1], 25); for (var k = 0; k < 25; k++) { var a = tr[k], b = tr[k + 1]; for (var i = 0; i < 2; i++) for (var j = 0; j < 2; j++) { Sxx[i][j] += a[i] * a[j]; Syx[i][j] += b[i] * a[j]; } } });
    var det = Sxx[0][0] * Sxx[1][1] - Sxx[0][1] * Sxx[1][0], Si = [[Sxx[1][1] / det, -Sxx[0][1] / det], [-Sxx[1][0] / det, Sxx[0][0] / det]];
    var K = [[Syx[0][0] * Si[0][0] + Syx[0][1] * Si[1][0], Syx[0][0] * Si[0][1] + Syx[0][1] * Si[1][1]], [Syx[1][0] * Si[0][0] + Syx[1][1] * Si[1][0], Syx[1][0] * Si[0][1] + Syx[1][1] * Si[1][1]]];
    var N = 25, TRUE = run(1.5, -0.3, N), DMD = [[1.5, -0.3]];
    for (var k = 0; k < N; k++) { var q = DMD[k]; DMD.push([K[0][0] * q[0] + K[0][1] * q[1], K[1][0] * q[0] + K[1][1] * q[1]]); }
    // EDMD with (x, y, x^2): exact 3 by 3 K, so its rollout is the truth
    var EDMD = (function () { var o = [], z = [1.5, -0.3, 2.25]; for (var k = 0; k <= N; k++) { o.push([z[0], z[1]]); z = [0.9 * z[0], 0.5 * z[1] + 0.5 * z[2], 0.81 * z[2]]; } return o; })();
    var px0 = 46, px1 = 440, py0 = 10, py1 = H - 30, NK = 14;
    function X(k) { return px0 + 10 + k / NK * (px1 - px0 - 20); } function Y(v) { return py1 - (v + 0.5) / 2.3 * (py1 - py0); }
    function path(pts, n, col, w) { g.beginPath(); g.strokeStyle = col; g.lineWidth = w; for (var k = 0; k <= Math.min(n, NK); k++) { var a = X(k), b = Y(pts[k][1]); if (k) g.lineTo(a, b); else g.moveTo(a, b); } g.stroke(); }
    function draw() {
      g.clearRect(0, 0, W, H);
      g.fillStyle = '#FFFFFF'; g.fillRect(px0, py0, px1 - px0, py1 - py0); g.strokeStyle = C.rule; g.lineWidth = 1; g.strokeRect(px0, py0, px1 - px0, py1 - py0);
      line(g, px0, Y(0), px1, Y(0), C.rule, 1);
      txt(g, 'y', px0 - 8, py0 + 16, 16, C.ink2, 'right', 400, true); txt(g, '0', px0 - 8, Y(0) + 5, 13, C.ink2, 'right'); txt(g, '1', px0 - 8, Y(1) + 5, 13, C.ink2, 'right'); line(g, px0, Y(1), px0 + 5, Y(1), C.axis, 1);
      txt(g, 'step', px1, py1 + 20, 14, C.ink2, 'right');
      var n = Math.max(1, Math.round(NK * prog));
      if (step >= 0) { path(DMD, step === 0 ? n : NK, C.slate, 3); if (step > 0 || prog > 0.9) txt(g, 'DMD: uses only x and y', X(NK), Y(-0.3), 16, C.slate, 'right', 600); }
      if (step >= 1) { path(EDMD, step === 1 ? n : NK, C.acc, 3); if (step > 1 || prog > 0.9) txt(g, 'EDMD: also uses x²', X(4) + 10, Y(1.44) - 16, 16, C.accT, 'left', 600); }
      for (var k = 0; k <= NK; k++) dot(g, X(k), Y(TRUE[k][1]), 4.5, C.ink);
      txt(g, 'dots: the true y', X(NK), Y(1.62), 14, C.ink, 'right');
      txt(g, 'x² pushes y up', X(1) + 10, Y(0.55), 14, C.ink2, 'left');
      var tx = 480, y = 34;
      txt(g, 'A toy system, not linear in its raw coordinates:', tx, y, 17, C.ink2);
      txt(g, 'x ← 0.9 x,   y ← 0.5 y + 0.5 x²', tx, y + 32, 21, C.ink, 'left', 400, true);
      if (step >= 0) txt(g, 'DMD on (x, y): a 2 × 2 K misses the rise', tx, y + 80, 19, C.slate, 'left', 600);
      if (step >= 1) { txt(g, 'EDMD, add x² to the coordinates: a 3 × 3 K is exact', tx, y + 116, 19, C.accT, 'left', 600); txt(g, 'because x² ← 0.81 x² is linear too', tx, y + 140, 16, C.ink2); }
      if (step >= 2) { txt(g, 'EEG comes with no formula to read x² from.', tx, y + 184, 19, C.ink, 'left', 600); txt(g, 'Deep Koopman learns the coordinates instead.', tx, y + 210, 19, C.accT, 'left', 600); }
    }
    function loop(ts) { if (!live) return; if (!t0) t0 = ts; prog = Math.min(1, (ts - t0) / 1500); draw(); raf = requestAnimationFrame(loop); }
    return { start: function () { if (!live) { live = true; raf = requestAnimationFrame(loop); } }, stop: function () { live = false; cancelAnimationFrame(raf); },
      step: function (f) { if (f !== step) { step = f; t0 = 0; prog = 0; } }, draw: function () { step = 2; prog = 1; draw(); } };
  };

  // ===== D6: the three eigenvalues of the real 3x3 K, one circle, zoom in, then watch them move into the seizure =====
  REG.move3 = function (el) {
    var E = root.CHB01_3CH, fs = E.fs, c = canvasFor(el), g = c.g, W = c.w, H = c.h, raf = 0, live = false;
    function order(l) { return [l.filter(function (z) { return Math.abs(z[1]) < 1e-6; })[0], l.filter(function (z) { return z[1] > 1e-6; })[0], l.filter(function (z) { return z[1] < -1e-6; })[0]]; }
    function pol(z) { return [Math.hypot(z[0], z[1]), Math.atan2(z[1], z[0])]; }
    var A = order(E.win.before.lam).map(pol), B = order(E.win.seizure.lam).map(pol);
    var vx0 = 30, vx1 = 530, vy0 = 6, vy1 = H - 6, ox = (vx0 + vx1) / 2, oy = (vy0 + vy1) / 2;
    var FULL = { cr: 0, ci: 0, s: (vy1 - vy0) / 2.4 }, ZOOM = { cr: 0.83, ci: 0, s: (vx1 - vx0) / 0.40 };
    var view = { cr: 0, ci: 0, s: FULL.s }, goalV = FULL, mR = 0, gR = 0, mT = 0, gT = 0, shown = 0, goalShown = 0, step = -1;
    function P(z) { return [ox + (z[0] - view.cr) * view.s, oy - (z[1] - view.ci) * view.s]; }
    function cart(r, t) { return [r * Math.cos(t), r * Math.sin(t)]; }
    function cur(k) { return [A[k][0] + (B[k][0] - A[k][0]) * mR, A[k][1] + (B[k][1] - A[k][1]) * mT]; }
    function deg(t) { return (Math.abs(t) * 180 / Math.PI).toFixed(1) + '°'; }
    function hz(t) { return (Math.abs(t) * fs / (2 * Math.PI)).toFixed(1) + ' Hz'; }
    function arcPts(r, t0, t1, first) { for (var i = 0; i <= 24; i++) { var p = P(cart(r, t0 + (t1 - t0) * i / 24)); if (i || !first) g.lineTo(p[0], p[1]); else g.moveTo(p[0], p[1]); } }
    var NAMES = ['λ1', 'λ2', 'λ3'];
    function draw() {
      g.clearRect(0, 0, W, H);
      g.save(); g.beginPath(); g.rect(vx0, vy0, vx1 - vx0, vy1 - vy0); g.clip();
      g.fillStyle = '#FFFFFF'; g.fillRect(vx0, vy0, vx1 - vx0, vy1 - vy0);
      var o = P([0, 0]); line(g, vx0, o[1], vx1, o[1], C.rule, 1); line(g, o[0], vy0, o[0], vy1, C.rule, 1);
      g.beginPath(); g.arc(o[0], o[1], view.s, 0, 2 * Math.PI); g.strokeStyle = C.axis; g.lineWidth = 2; g.stroke();
      if (shown > 0.02) {
        var z2 = cur(1), far = P(cart(1.3, z2[1]));
        // the wedge the angle opens by (shown once it turns)
        if (mT > 0.02) {
          var o2 = P([0, 0]); g.beginPath(); g.moveTo(o2[0], o2[1]); arcPts(1.3, A[1][1], z2[1], false); g.closePath();
          g.fillStyle = C.tint; g.globalAlpha = 0.75 * mT; g.fill(); g.globalAlpha = 1;
          var fa = P(cart(1.3, A[1][1])); line(g, o2[0], o2[1], fa[0], fa[1], C.axis, 1.2, [4, 3]);
        }
        // ray to lambda2: its length is r, its angle is theta
        g.globalAlpha = shown; line(g, o[0], o[1], far[0], far[1], mT > 0.5 ? C.acc : C.slate, 1.5);
        g.beginPath(); arcPts(0.70, 0, z2[1], true); g.strokeStyle = mT > 0.5 ? C.acc : C.slate; g.lineWidth = 2.5; g.stroke();
        var lt = P(cart(0.70, z2[1] / 2)); txt(g, 'θ', lt[0] + 8, lt[1] + 6, 18, mT > 0.5 ? C.accT : C.slate, 'left', 600, true);
        g.globalAlpha = 1;
        // ghosts of the before positions
        if (mR > 0.02) A.forEach(function (z, k) { var p = P(cart(z[0], z[1])); dot(g, p[0], p[1], 5, C.axis, shown); });
        A.forEach(function (z, k) {
          var w = cur(k), q = P(cart(w[0], w[1])), col = k ? (mR > 0.5 ? C.acc : C.slate) : C.ink2;
          dot(g, q[0], q[1], 9, col, shown);
          g.globalAlpha = shown; txt(g, NAMES[k], q[0] + (k ? 14 : -2), q[1] + (k === 2 ? 26 : k ? -12 : 30), 20, col, k ? 'left' : 'center', 600); g.globalAlpha = 1;
        });
      }
      g.restore();
      g.strokeStyle = C.rule; g.lineWidth = 1; g.strokeRect(vx0, vy0, vx1 - vx0, vy1 - vy0);
      txt(g, view.s > 300 ? 'zoomed in near 1' : 'the unit circle', vx0 + 8, vy1 - 10, 15, C.ink2);
      var tx = 585, y = 40;
      txt(g, 'radius: persistence, closer to 1 = lasts longer', tx, y, 20, C.ink2);
      txt(g, 'angle: frequency, larger = faster', tx, y + 32, 20, C.ink2);
      if (step >= 2) {
        var la = Math.log(0.5) / Math.log(A[1][0]), lb = Math.log(0.5) / Math.log(B[1][0]), da = -Math.log(A[1][0]) * fs, db = -Math.log(B[1][0]) * fs;
        txt(g, 'In the seizure', tx, y + 100, 24, C.accT, 'left', 600);
        txt(g, '1. moves out: persistence ' + A[1][0].toFixed(2) + ' to ' + B[1][0].toFixed(2), tx, y + 144, 24, mR > 0.5 ? C.accT : C.ink2, 'left', 600); txt(g, 'the rhythm lasts ' + (lb / la).toFixed(1) + '× longer', tx + 24, y + 172, 18, C.ink2);
      }
      if (step >= 3) txt(g, '2. turns: frequency ' + hz(A[1][1]).replace(' Hz', '') + ' to ' + hz(B[1][1]), tx, y + 222, 24, mT > 0.5 ? C.accT : C.ink2, 'left', 600);
    }
    function loop() {
      if (!live) return;
      view.cr += (goalV.cr - view.cr) * 0.08; view.ci += (goalV.ci - view.ci) * 0.08; view.s += (goalV.s - view.s) * 0.08;
      mR += (gR - mR) * 0.05; mT += (gT - mT) * 0.05; shown += (goalShown - shown) * 0.1;
      draw(); raf = requestAnimationFrame(loop);
    }
    return { start: function () { if (!live) { live = true; loop(); } }, stop: function () { live = false; cancelAnimationFrame(raf); },
      step: function (f) { step = f; goalShown = f >= 0 ? 1 : 0; goalV = f >= 1 ? ZOOM : FULL; gR = f >= 2 ? 1 : 0; gT = f >= 3 ? 1 : 0; },
      draw: function () { step = 3; shown = 1; mR = 1; mT = 1; view = { cr: ZOOM.cr, ci: ZOOM.ci, s: ZOOM.s }; draw(); } };
  };

  // ---------- wiring to Reveal ----------
  var LIVE = [];
  function init() {
    document.querySelectorAll('.demo[data-demo]').forEach(function (el) {
      var make = REG[el.getAttribute('data-demo')]; if (!make) return;
      var d = make(el); d.el = el; d.sec = el.closest('section'); LIVE.push(d); try { d.draw(); } catch (e) { }
    });
  }
  function sync() {
    var cur = root.Reveal ? Reveal.getCurrentSlide() : null, f = root.Reveal ? Reveal.getIndices().f : -1;
    if (f === undefined) f = -1;
    LIVE.forEach(function (d) { if (d.sec === cur) { d.start(); d.step(f); } else d.stop(); });
  }
  root.DEMOS = { init: init, sync: sync };
})(this);
