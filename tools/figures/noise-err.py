"""NØ!SE//ERR ページの図。chain の最初の波形だけ作図、ほかは実際のモジュールの測定。スマホでも切れないよう幅 440 で組む。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, capture

W = 440


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save("noise-err", name, title); p = os.path.join(ROOT, "data/figures/noise-err", name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace(f'class="fig" viewBox="0 0 {W}', f'class="fig" style="min-width:0;max-width:540px" viewBox="-2 0 {W + 4}', 1))


def cycle(sc, col, ms):
    c, sr = capture("noise-err-" + sc); return c[col][:int(ms * sr / 1000)]


# 音の通り道。番号順に 3 段ずつ 2 行
f = Fig(W, 350); T = 7.64; bw = 128; gap = 28
stages = [("{{waveform|波形}}", "{{the raw sound|もとの音}}", None), ("cutoff / Q", "{{keeps one band|一部の高さだけ残す}}", "m-sinsaw"), ("gain", "{{makes it bigger|大きくする}}", "m-gain"),
          ("wavefold", "{{folds the peaks|山を折り返す}}", "m-fold"), ("drive", "{{squashes it|押しつぶす}}", "m-drive"), ("volume", "{{final level|最後の音量}}", "m-volume")]
for i, (n, d, sc) in enumerate(stages):
    x = i % 3 * (bw + gap); y = i // 3 * 178; f.rect(x + .6, y + 4, bw - 1.2, 30, "box"); f.text(x + bw / 2, y + 23.5, f"{i + 1}. {n}", "t b")
    if i % 3:
        f.arrow(x - gap + 3, y + 19, x - 3, y + 19)
    p = f.plot(x, y + 42, bw, 96, yr=(-5.5, 5.5)); f.line(x, y + 90, x + bw, y + 90, "gr")
    if sc:
        w = cycle(sc, "out:Output 1", T); p.curve(np.linspace(0, 1, len(w)), w)
    else:
        t = np.linspace(0, 1, 200); w1 = cycle("m-sinsaw", "out:Output 1", T); ph = np.angle(np.sum(w1 * np.exp(-2j * np.pi * 2 * np.arange(len(w1)) / len(w1))))
        p.curve(t, 5 * np.cos(2 * np.pi * 2 * t + ph), "s0")
    f.text(x + bw / 2, y + 156, d, "t sm")
save(f, "chain", "{{The path of the sound, stage by stage|音の通り道と各段の波形}}")

# 4 つの波形
f = Fig(W, 276); pw = 212
for r, (sc, a) in enumerate([("m-sinsaw", ("sin", "saw")), ("m-rectrand", ("rect", "rand"))]):
    y = 26 + r * 126
    for j in (0, 1):
        x = j * (W - pw); p = f.plot(x, y, pw, 86, yr=(-5.5, 5.5)); f.line(x, y + 43, x + pw, y + 43, "gr")
        w = cycle(sc, f"out:Output {j + 1}", 20); p.curve(np.linspace(0, 1, len(w)), w, "s2" if j else "s1")
        f.add(f'<text x="{x}" y="{y - 8}" class="t b">{a[j]}<tspan class="t sm" dx="8">out {j + 1}</tspan></text>')
f.text(W / 2, 262, "{{time: 20 ms|時間: 20 ms}}", "t sm")
save(f, "waves", "{{The four waveforms at the outputs|出力に出る 4 つの波形}}")
