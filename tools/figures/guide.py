"""「はじめに」の図。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig

# 3 種類の信号
f = Fig(440, 142); t = np.linspace(0, 1, 600)
env = np.interp(t, [0, .05, .45, .5, .55, .95, 1], [.2, 1, .25, .2, 1, .25, .2])
S = [("{{Audio|オーディオ}}", "{{The sound itself|音そのもの}}", env * np.sin(2 * np.pi * 24 * t), (-1.2, 1.2), "s1"),
     ("CV", "{{Turns knobs|つまみを動かす}}", .55 * np.sin(2 * np.pi * 1.5 * t), (-1.2, 1.2), "s2"),
     ("{{Gate / clock|ゲート・クロック}}", "{{On / off, timing|オン・オフの合図}}", ((t * 4) % 1 < .5) * 1.0, (-.35, 1.35), "s3")]
for i, (n, d, y, yr, c) in enumerate(S):
    x = 6 + i * 146; f.plot(x, 8, 136, 84, yr=yr).curve(t, y, c)
    f.text(x + 68, 112, n, "t b"); f.text(x + 68, 131, d, "t sm")
f.save("guide", "signals", "{{Three kinds of signals|3 種類の信号}}")

# つまみの時計読み
f = Fig(440, 122)
P = [(-149, "{{Fully left|左いっぱい}}", "{{7 o'clock|約 7 時}}"), (-90, "{{9 o'clock|9 時}}", ""), (0, "{{12 o'clock|12 時}}", "{{centre|中央}}"),
     (90, "{{3 o'clock|3 時}}", ""), (149, "{{Fully right|右いっぱい}}", "{{5 o'clock|約 5 時}}")]
for i, (a, n, d) in enumerate(P):
    x, y, r = 44 + i * 88, 38, 24
    p = [(x + (r + 7) * math.sin(math.radians(q)), y - (r + 7) * math.cos(math.radians(q))) for q in (-149, 149)]
    f.path(f"M{p[0][0]:.1f} {p[0][1]:.1f}A{r + 7} {r + 7} 0 1 1 {p[1][0]:.1f} {p[1][1]:.1f}", "ar")
    f.add(f'<circle cx="{x}" cy="{y}" r="{r}" class="box"/>')
    s, c = math.sin(math.radians(a)), -math.cos(math.radians(a))
    f.add(f'<path d="M{x + 5 * s:.1f} {y + 5 * c:.1f}L{x + 21 * s:.1f} {y + 21 * c:.1f}" class="s1" style="stroke-width:3.5;stroke-linecap:round"/>')
    f.text(x, 91, n, "t b"); f.text(x, 109, d, "t sm")
f.save("guide", "clock", "{{Reading knob positions as a clock|つまみの位置を時計で読む}}")

# 図の見かた
f = Fig(440, 172)
f.add('<g class="mk"><circle class="bg" cx="30" cy="26" r="13"/><text x="30" y="31" style="font-size:14px">A</text></g>')
f.add('<g class="mk jk"><circle class="bg" cx="30" cy="68" r="13"/><text x="30" y="72.5" style="font-size:14px">1</text></g>')
f.add('<circle class="ring" cx="30" cy="110" r="13"/>')
f.add('<circle cx="30" cy="152" r="12" style="fill:none;stroke:#a3804d;stroke-width:4"/>')
for y, n, d in ((26, "{{Letter|英字}}", "{{A knob, button or slider|つまみ・ボタン・スライダー}}"),
                (68, "{{Number|数字}}", "{{A jack, where cables go|端子（ケーブルを挿す所）}}"),
                (110, "{{Bright ring|明るい金の輪}}", "{{A knob moved from its starting position|初期値から動かしたつまみ}}"),
                (152, "{{Brown ring|茶色の輪}}", "{{An output jack (printed on the panel)|出力の端子（パネルの印刷）}}")):
    f.text(58, y + 5, n, "t b", "start"); f.text(158, y + 5, d, "t", "start")
f.save("guide", "legend", "{{How to read the pictures|図の見かた}}")
