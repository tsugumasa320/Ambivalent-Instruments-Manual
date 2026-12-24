"""Delay ページの図。modes は実際のモジュールに減衰音を 1 つ入れて測った出力。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, capture

# 4 モードの比較（測定）
f = Fig(440, 424)
rows = [("m-repitch", "Repitch", "{{plain repeats|そのまま繰り返す}}"), ("m-octave", "Octave", "{{one octave higher each time|繰り返すたび 1 オクターブ上へ}}"),
        ("m-reverse", "Reverse", "{{repeats play backwards|逆再生で返る}}"), ("m-pingpong", "Ping-Pong", "{{left, right, left…|左右交互に返る}}")]
for i, (sc, n, d) in enumerate(rows):
    c, sr = capture("delay-" + sc); y = 24 + i * 98; k = dict(xr=(0, 2.4), yr=(-3.6, 3.6)); x0, w = 24, 410
    f.text(x0, y - 7, n, "t b", "start"); f.text(x0 + 88, y - 7, d, "t sm", "start")
    p = f.plot(x0, y, w, 68, **k).xticks([(t, "" if i < 3 else "{{%g s|%g 秒}}" % (t, t)) for t in (0.5, 1.0, 1.5, 2.0)])
    L, R = c["out:Audio L"], c["out:Audio R"]
    if i == 3:
        f.plot(x0, y, w, 34, frame=False, **k).wave(L, "s1"); f.text(x0 - 6, y + 21, "L", "t sm", "end")
        f.plot(x0, y + 34, w, 34, frame=False, **k).wave(R, "s2"); f.text(x0 - 6, y + 55, "R", "t sm", "end")
    else:
        p.wave(L, "s1")
f.save("delay", "modes", "{{Output of each mode for one short note|短い音を 1 つ入れたときの各モードの出力}}")

# 信号の流れ
f = Fig(440, 128)
b = f.flow([("in", "io"), ("{{Delay|ディレイ}}\ntime", "hi"), "tone", "wet", ("out", "io")], y=14, h=50, gap=26)
x, y, w, h = b[1]
f.path(f"M{x + w + 13:.0f} {y + h / 2:.0f}V{y + h + 28:.0f}H{x - 13:.0f}V{y + h / 2 + 3:.0f}", "ar"); f.arrow(x - 13, y + h / 2 + 12, x - 13, y + h / 2 + 1)
f.text(x + w / 2, y + h + 46, "fb", "t b g")
f.save("delay", "flow", "{{Signal flow|信号の流れ}}")

# tone: 実装と同じ 2 次フィルター（左 20 kHz→300 Hz、右 20 Hz→8 kHz）の特性
f = Fig(440, 178); x = np.geomspace(20, 20000, 300)
lp = lambda k: -10 * np.log10(1 + (x / (20000 * (300 / 20000) ** k)) ** 4)
hp = lambda k: -10 * np.log10(1 + ((20 * (8000 / 20) ** k) / x) ** 4)
f.text(38, 36, "{{loud|大きい}}", "t sm", "end"); f.text(38, 144, "{{quiet|小さい}}", "t sm", "end")
for X, t, fn, c, col, lb in ((44, "{{Turned left|左に回す}}", lp, "s1", "gold", [(4700, "25 %", "middle"), (900, "0 %", "end")]),
                             (246, "{{Turned right|右に回す}}", hp, "s2", "blue", [(318, "75 %", "middle"), (1850, "100 %", "start")])):
    p = f.plot(X, 24, 186, 124, xr=(20, 20000), yr=(-36, 6), logx=True, title=t)
    p.curve(x, fn(.5), c).curve(x, fn(1), c)
    for v, s, a in lb:
        f.text(float(p.px(v)), float(p.py(-32)), s, "t b", a, f'style="fill:var(--{col})"')
    f.text(X, 166, "{{low|低い音}}", "t sm", "start"); f.text(X + 186, 166, "{{high|高い音}}", "t sm", "end")
f.save("delay", "tone", "{{Frequency response of the tone knob|tone つまみの周波数特性}}")
