"""Delay Expander ページの図。どちらも考え方の図（測定ではない）。区切りの位置は実装の値。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib import Fig

# 拍とエコーの位置
f = Fig(440, 222)
X0, B = 112, 76
beat = lambda b: X0 + b * B
for b in range(5):
    f.line(beat(b), 24, beat(b), 206, "dash"); f.text(beat(b), 15, str(b % 4 + 1), "t b")
f.text(4, 15, "{{Beat|拍}}", "t b", "start")
for y, a, s, step, cls in ((104, "{{Not synced|合わせない}}", ["{{light off|ライト消灯}}"], .77, "s0"), (194, "{{Synced|合わせる}}", ["{{light on|ライト点灯}}", "{{time at 1/4|time は 1/4}}"], 1, "s1")):
    f.text(4, y - 38, a, "t b", "start")
    for i, r in enumerate(s): f.text(4, y - 21 + 16 * i, r, "t sm", "start")
    f.line(X0 - 8, y, 432, y)
    k = 0
    while k * step <= 4.05:
        h = 58 * .76 ** k; x = beat(k * step)
        f.rect(x - 5, y - h, 10, h, ("s2" if k == 0 else cls) + " fill", 2); k += 1
f.save("delay-expander", "beat", "{{Echoes off the beat and on the beat|拍とずれたエコーと、拍に合ったエコー}}")

# time つまみの位置と音符の長さ（区切りは等間隔の 8 段）
f = Fig(440, 222); cx, cy, r = 220, 122, 62
A = lambda n: math.radians(-149.4 + 298.8 * n)
pt = lambda n, q: (cx + q * math.sin(A(n)), cy - q * math.cos(A(n)))
names = [("1/32", "{{⅛ beat|⅛ 拍}}"), ("1/16", "{{¼ beat|¼ 拍}}"), ("1/8", "{{½ beat|半拍}}"), ("1/4", "{{1 beat|1 拍}}"),
         ("1/2", "{{2 beats|2 拍}}"), ("1/1", "{{4 beats|4 拍}}"), ("2/1", "{{8 beats|8 拍}}"), ("4/1", "{{16 beats|16 拍}}")]
f.add(f'<circle cx="{cx}" cy="{cy}" r="{r - 16}" class="box"/>')
for i, (n, d) in enumerate(names):
    a, b = max(0, (i - .5) / 7) + .008, min(1, (i + .5) / 7) - .008
    (x1, y1), (x2, y2) = pt(a, r), pt(b, r)
    f.path(f"M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}", "s1" if i == 3 else "s0")
    x, y = pt(i / 7, r + 14); y -= 18 if i in (3, 4) else 0; an = "end" if i < 4 else "start"
    f.text(x, y + 1, n, "t b" + (" g" if i == 3 else ""), an); f.text(x, y + 16, d, "t sm", an)
(x1, y1), (x2, y2) = pt(3 / 7, 20), pt(3 / 7, r - 18)
f.line(x1, y1, x2, y2, "s1"); f.text(cx, cy + 22, "time", "t b")
f.save("delay-expander", "notes", "{{Positions of the time knob and note lengths|time つまみの位置と音符の長さ}}")
