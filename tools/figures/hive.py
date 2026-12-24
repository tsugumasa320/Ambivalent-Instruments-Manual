"""Hive ページの図。source は概念図、shapes と screen は実際のモジュールにノイズを入れた測定。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "hive", 440


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


def gain(x, y, sr, xs, width, n=4096):
    """入力 x に対する出力 y の通りやすさ（振幅比）を、周波数 xs の位置で求める。width は平均する幅（比率）。"""
    w = np.hanning(n); a = b = 0
    for i in range(0, len(x) - n, n // 2):
        a = a + np.abs(np.fft.rfft(x[i:i + n] * w)) ** 2; b = b + np.abs(np.fft.rfft(y[i:i + n] * w)) ** 2
    fr = np.fft.rfftfreq(n, 1 / sr); o = []
    for v in xs:
        k = (fr >= v / width) & (fr <= v * width) & (fr > 30)
        k = k if k.sum() > 1 else np.argsort(np.abs(fr - max(v, 40)))[:2]
        o.append(np.sqrt(b[k].sum() / a[k].sum()))
    return np.array(o)


# 何もつながないとき / 音を入れたとき
f = Fig(W, 214); bw, bh = 136, 48
for y, head, src, sub in ((8, "{{Nothing patched into in L / in R|in L / in R に何もつながないとき}}", "{{Built-in sound|内蔵の音}}", "{{ten voices|10 個の声}}"),
                          (112, "{{A sound patched into in L / in R|in L / in R に音を入れたとき}}", "{{Your sound|入れた音}}", "{{built-in sound stops|内蔵の音は止まる}}")):
    f.text(4, y + 14, head, "t b", "start"); Y = y + 26
    for x, a, b, c in ((4, src, sub, "box io"), (4 + bw + 32, "{{Moving filter|動くフィルター}}", "color, sharp, motion", "box hi")):
        f.rect(x, Y, bw, bh, c); f.text(x + bw / 2, Y + 21, a, "t b"); f.text(x + bw / 2, Y + 38, b, "t sm")
    f.arrow(4 + bw + 4, Y + bh / 2, 4 + bw + 28, Y + bh / 2); x = 4 + 2 * bw + 32
    f.arrow(x + 4, Y + bh / 2, x + 28, Y + bh / 2); f.rect(x + 32, Y, 432 - x - 28, bh, "box io"); f.text((x + 32 + 436) / 2, Y + 29, "out L / R", "t b")
save(f, "source", "{{What changes when you patch a sound in|音を入れると変わること}}")

# color と sharp が変えるフィルターの形
f = Fig(W, 372); xs = np.geomspace(100, 16000, 420); pw = 206
for col, (n, items) in enumerate((("color", (("m-c20", "20 %"), ("m-c50", "50 %"), ("m-c80", "80 %"))), ("sharp", (("m-s10", "10 %"), ("m-c50", "50 %"), ("m-s90", "90 %"))))):
    x = col * (pw + 28)
    for i, (sc, v) in enumerate(items):
        c, sr = capture(f"{S}-{sc}"); g = gain(c["in:Left audio"], c["out:Left audio"], sr, xs, 1.012); y = 24 + i * 114
        f.text(x, y - 7, f"{n} {v}", "t b", "start")
        p = f.plot(x, y, pw, 80, xr=(100, 16000), yr=(0, 1.08), logx=True)
        if i == 2:
            p.xticks([(200, "200 Hz"), (1000, "1 kHz"), (5000, "5 kHz")])
        q = g / np.percentile(g, 99.5); Y = p.py(np.minimum(q, 1.05)); X = p.px(xs)
        d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in zip(X, Y)); f.path(d, "s1")
f.text(0, 366, "{{Low sounds|低い音}}", "t sm", "start"); f.text(W, 366, "{{High sounds|高い音}}", "t sm", "end")
f.text(pw, 366, "{{High|高い音}}", "t sm", "end"); f.text(pw + 28, 366, "{{Low|低い音}}", "t sm", "start")
save(f, "shapes", "{{Filter shape for different settings of color and sharp|color と sharp によるフィルターの形の違い}}")

# 画面の読み方: 2 秒ごとのフィルターの形を奥へ重ねる
c, sr = capture(S + "-m-move"); f = Fig(W, 262); n = 110; u = np.linspace(0, 1, n); fr = np.maximum(u ** 2 * sr / 2, 40); R = 15   # 2 秒 × 14 = 28 秒前まで
f.add('<rect x="10" y="26" width="420" height="190" rx="6" style="fill:#0d0d0d"/>')
for r in range(R):   # 奥（古い）から手前（いま）へ
    k = int((r * 2 + 1.1) * sr); near = r / (R - 1); L = []
    for ch in ("Left", "Right"):
        g = gain(c["in:Left audio"][k - 4096 * 5:k], c[f"out:{ch} audio"][k - 4096 * 5:k], sr, fr, 1.05); L.append(np.minimum(g / np.percentile(g, 97), 1.1))
    ys = np.concatenate([L[0][::-1], L[1][1:]]); ys[n - 1] = (L[0][0] + L[1][0]) / 2
    xx = 220 + np.linspace(-1, 1, 2 * n - 1) * (128 + 66 * near); yy = 96 + 108 * near - (28 + 20 * near) * ys
    st = "stroke:#e0a34a;stroke-width:2" if r == R - 1 else f"stroke:rgb({int(60 + 160 * near ** 1.5)},{int(60 + 160 * near ** 1.5)},{int(58 + 155 * near ** 1.5)});stroke-width:{.6 + .5 * near:.2f}"
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in zip(xx, yy)); base = 96 + 108 * near   # 線より下を塗り、奥の線を隠す
    f.add(f'<path d="{d}V{base:.1f}H{xx[0]:.1f}Z" style="fill:#0d0d0d"/><path d="{d}" style="fill:none;{st}"/>')
f.text(115, 16, "{{left side|左の音}}", "t b"); f.text(325, 16, "{{right side|右の音}}", "t b")
f.text(26, 234, "{{high|高い音}}", "t sm", "start"); f.text(220, 234, "{{low|低い音}}", "t sm"); f.text(414, 234, "{{high|高い音}}", "t sm", "end")
f.line(60, 252, 84, 252, "s1"); f.text(92, 256, "{{Gold: now|金: いま}}", "t", "start")
f.line(200, 252, 224, 252, "s0"); f.text(232, 256, "{{Behind it: the last 28 seconds|奥の線: 過去 28 秒}}", "t", "start")
save(f, "screen", "{{How to read the screen|画面の読み方}}")
