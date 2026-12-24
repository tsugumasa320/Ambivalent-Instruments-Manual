"""Seq8 ページの図。steps は実際のモジュールの出力。tempo と octave は実装の値から描いた図。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, capture

# 段と cv / gate（測定）
c, sr = capture("seq8-m-steps"); cv, g = c["out:CV"], c["out:Gate"]
e = np.flatnonzero((g[1:] > 5) & (g[:-1] <= 5)) / sr
on = np.flatnonzero(np.abs(np.diff(cv)) > .5) / sr
t0 = next(t for t in on if abs(cv[int((t + .1) * sr)] - 2) < .1) if abs(cv[100] - 2) > .1 else 0.0   # S1（2 V）の頭
f = Fig(440, 240); p = f.plot(44, 24, 388, 124, xr=(0, 4), yr=(-.6, 11))
q = f.plot(44, 164, 388, 40, xr=(0, 4), yr=(0, 12))
p.yticks([(0, "0 V"), (5, "5 V"), (10, "10 V")]); f.text(4, 15, "cv", "t b", "start"); f.text(4, 189, "gate", "t b", "start")
for i in range(8):
    f.text(float(p.px(i * .5 + .25)), 16, f"S{i + 1}", "t b")
    if i: f.line(float(p.px(i * .5)), 24, float(p.px(i * .5)), 204, "gr")
q.xticks([(1, "1 s"), (2, "2 s"), (3, "3 s")])
n = np.arange(int(t0 * sr) + 50, min(len(cv), int((t0 + 4) * sr)), 200)
p.curve(n / sr - t0, cv[n], "s1")
for t in [t0, *e]:
    x = t - t0
    if -.001 <= x < 3.99:
        X = float(q.px(max(x, 0))); f.line(X, float(q.py(0)), X, float(q.py(10)), "s3")
f.save("seq8", "steps", "{{cv and gate outputs over one lap|1 周分の cv と gate の出力}}")

# tempo スライダーの 2 つの役割
f = Fig(440, 196); x0, w = 20, 400
f.text(x0, 18, "{{Nothing in sync: speed|sync が空のとき：速さ}}", "t b", "start")
f.rect(x0, 40, w, 12, "box", 6)
for i, v in enumerate((40, 80, 120, 160, 200)):
    x = x0 + w * i / 4; f.line(x, 52, x, 58)
    f.text(x, 73, f"{v}" + (" BPM" if i == 2 else ""), "t sm", "start" if i == 0 else "end" if i == 4 else "middle")
f.text(x0, 112, "{{Clock in sync: steps per clock pulse|sync にクロックをつないだとき：合図 1 回で進む数}}", "t b", "start")
b = [0, .125, .375, .625, .875, 1]
for i, s in enumerate(("0.25x", "0.5x", "1x", "2x", "4x")):
    x, x2 = x0 + w * b[i], x0 + w * b[i + 1]
    f.rect(x + 1, 128, x2 - x - 2, 34, "box hi" if i == 2 else "box", 5); f.text((x + x2) / 2, 150, s, "t b")
for i, s in enumerate(("{{1 in 4|4 回で 1}}", "{{1 in 2|2 回で 1}}", "{{1 step|1 ステップ}}", "{{2 steps|2 ステップ}}", "{{4 steps|4 ステップ}}")):
    f.text(x0 + w * (b[i] + b[i + 1]) / 2, 180, s, "t b g" if i == 2 else "t sm")
f.save("seq8", "tempo", "{{Two jobs of the tempo slider|tempo スライダーの 2 つの役割}}")

# スライダーと V/Oct
f = Fig(440, 108); x0, w = 20, 400
f.rect(x0, 44, w, 16, "box", 5); f.rect(x0, 44, w / 5, 16, "s1 fill", 4)
f.line(x0 + w / 10, 44, x0 + w / 10, 60)
f.text(x0, 14, "{{Use this part|使うのはここ}}", "t b g", "start"); f.text(x0, 32, "{{2 octaves|2 オクターブ}}", "t sm", "start")
for i in range(11):
    f.line(x0 + w * i / 10, 60, x0 + w * i / 10, 66)
for i, a in ((0, "start"), (1, "middle"), (2, "middle"), (5, "middle"), (10, "end")):
    f.text(x0 + w * i / 10, 82, f"{i} V", "t sm", a)
f.text(x0 + w * .6, 32, "{{too high for most tunes|たいていは高すぎる}}", "t sm")
f.save("seq8", "octave", "{{Two octaves use a fifth of the slider|2 オクターブはスライダーの 5 分の 1}}")
