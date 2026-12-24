"""Codec Decay ページの図。すべて実際のモジュールの出力から描く。"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W, OUT = "codec-decay", 440, "out:Left audio"
DROP = "out:Dropout gate (10V while the sound stutters or cuts out)"
LAT = 1279   # 音の遅れ [サンプル]（Frame size = Normal、44.1 kHz）。入力と時間をそろえて並べるために使う


def save(f, name, title):
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


def tidy_shots():
    """設定例の札に収まるよう、性格と time の説明を短くする。撮り直したら必ずこのスクリプトも実行する。"""
    for p in glob.glob(os.path.join(ROOT, "data/shots", S + "-*.json")):
        d = json.load(open(p, encoding="utf-8"))
        for q in d["params"]:
            if q["name"] == "Character":
                q["display"] = q["display"].split(" (")[0].lower()
            if q["name"] == "Time":
                q["display"] = q["display"].replace(" packets", "")
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def heat(f, a, sr, t0, t1, x, y, w, h, lo=150, hi=20000, cw=3.0, ch=3.0, rng=48, ref=.25, cls="s1"):
    """音の高さ（縦・対数）× 時間（横）。大きい音ほど濃い。"""
    f.rect(x, y, w, h, "pl", 4)
    n = 1024; a = np.concatenate([np.zeros(n // 2), a, np.zeros(n)]); win = np.hanning(n)
    nx, ny = int(w / cw), int(h / ch); fr = np.geomspace(lo, hi, ny + 1); L = np.zeros((ny, nx))
    for i in range(nx):
        k = int((t0 + (i + .5) / nx * (t1 - t0)) * sr); m = np.abs(np.fft.rfft(a[k:k + n] * win)) / (n / 4)
        for j in range(ny):
            b0, b1 = int(fr[j] * n / sr), int(np.ceil(fr[j + 1] * n / sr)); L[j, i] = m[b0:max(b1, b0 + 1)].max()
    q = (np.clip((20 * np.log10(L / ref + 1e-9) + rng) / rng, 0, .999) * 5).astype(int)
    for v in range(1, 5):
        d = ""
        for j in range(ny):
            i = 0
            while i < nx:
                e = i
                while e < nx and q[j, e] == v:
                    e += 1
                if e > i:
                    d += f"M{x + i * cw:.0f} {y + h - (j + 1) * ch:.0f}h{(e - i) * cw:.0f}v{ch:.0f}h-{(e - i) * cw:.0f}z"
                i = max(e, i + 1)
        f.add(f'<path d="{d}" class="{cls} fill" style="opacity:{(.18, .42, .7, 1)[v - 1]}"/>')


tidy_shots()
T0, T1 = .66, 1.02   # 2 打目のまわり
# loss
f = Fig(W, 306)
for i, (sc, v, s) in enumerate([("m-n0", "0 %", "{{untouched|元のまま}}"), ("m-n60", "60 %", "{{slightly rough|少しざらつく}}"),
                                ("m-n80", "80 %", "{{top end gone, muffled|高音が消えてこもる}}"), ("m-n95", "95 %", "{{full of holes, watery|穴だらけ。水っぽい}}")]):
    c, sr = capture(f"{S}-{sc}"); x, y = 26 + (i % 2) * 210, 24 + (i // 2) * 140
    f.text(x, y - 7, v, "t b", "start"); f.text(x + 44, y - 7, s, "t sm", "start")
    heat(f, c[OUT][LAT:], sr, T0, T1, x, y, 198, 105)
for y in (24, 164):
    f.arrow(14, y + 102, 14, y + 4)
f.text(220, 294, "{{Left to right = time. Up = higher. Stronger colour = louder|左から右へ時間。上ほど高い音。色がはっきりしているほど大きい音}}", "t sm")
save(f, "loss", "{{What is left of one drum hit as loss goes up|loss を上げると、打音 1 つのどこが残るか}}")

# 3 つの性格
f = Fig(W, 416)
rows = [("m-n80", "in", "{{input|元の音}}", "{{one short hit|短い打音 1 つ}}", "s0"), ("m-n80", OUT, "codec", "{{what survives|残った音}}", "s1"),
        ("m-g80", OUT, "ghost", "{{what was thrown away|捨てられた音}}", "s1"), ("m-b80", OUT, "blur", "{{all there, but blurred|全部残り、輪郭が溶ける}}", "s1")]
for i, (sc, col, n, s, cls) in enumerate(rows):
    c, sr = capture(f"{S}-{sc}"); y = 42 + i * 90
    a = c[next(k for k in c if k.startswith("in:"))] if col == "in" else c[col][LAT:]
    f.text(4, y - 5, n, "t b", "start"); f.text(56, y - 5, s, "t sm", "start")
    p = f.plot(4, y, 210, 60, xr=(T0, T1), yr=(-10, 10)); p.wave(a[int(T0 * sr):int(T1 * sr)], cls)
    heat(f, a, sr, T0, T1, 226, y, 210, 60, cls=cls)
f.text(109, 16, "{{Waveform|音の波形}}", "t sm"); f.text(331, 16, "{{Up = higher sounds|上ほど高い音}}", "t sm")
f.text(220, 396, "{{Left to right = time. loss 80 % for all three|左から右へ時間。loss は 3 つとも 80 %}}", "t sm")
save(f, "characters", "{{The same hit through codec, ghost and blur|同じ打音を codec・ghost・blur に通した違い}}")

# dropout
f = Fig(W, 340)
A, B = .55, 1.75
for i, (sc, col, n, s, cls) in enumerate([("m-stut", "in", "{{input|元の音}}", "{{six notes per second|1 秒に 6 回鳴る音}}", "s0"),
                                          ("m-stut", OUT, "stutter", "{{knob left: a moment gets stuck and rings on|左へ回す: 一瞬の音が引っかかって伸びる}}", "s2"),
                                          ("m-mute", OUT, "mute", "{{knob right: the sound cuts out|右へ回す: 音が途切れる}}", "s1")]):
    c, sr = capture(f"{S}-{sc}"); y = 24 + i * 100
    a = c[next(k for k in c if k.startswith("in:"))] if col == "in" else c[col][LAT:]
    f.text(4, y - 8, n, "t b", "start"); f.text(64, y - 8, s, "t sm", "start")
    p = f.plot(4, y, 432, 64, xr=(A, B), yr=(-5.4, 5.4))
    if i:   # 事象の起きている区間（drop 出力は聞こえる音の時刻に合っている）
        d = c[DROP][LAT:] > 5; g = d[int(A * sr):int(B * sr)].astype(int); e = np.flatnonzero(np.diff(np.r_[0, g, 0]))
        for u, v in zip(e[::2], e[1::2]):
            X0, X1 = 4 + u / len(g) * 432, 4 + v / len(g) * 432
            f.add(f'<rect x="{X0:.1f}" y="{y + 68}" width="{X1 - X0:.1f}" height="6" class="{cls} fill"/>')
    p.wave(a[int(A * sr):int(B * sr)], cls)
f.text(220, 326, "{{Bars: when it happens. The drop jack sends 10 V then|帯: 起きている間。drop 端子から 10 V が出る}}", "t sm")
save(f, "dropout", "{{Turning dropout left makes the sound stick, right makes it cut out|dropout を左へ回すと音が引っかかり、右へ回すと途切れる}}")
