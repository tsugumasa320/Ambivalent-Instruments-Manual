"""Gurgling ページの図。つまみを低く／高くしたときの出力波形（測定）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib import ROOT, Fig, capture

S, W = "gurgling", 440
f = Fig(W, 244)
for i, (n, k, v, d) in enumerate((("density", "d", ("5 %", "100 %"), "{{further right: more bubbles|右へ回すほど、泡が増える}}"),
                                  ("clarity", "c", ("15 %", "100 %"), "{{further right: louder and rougher|右へ回すほど、大きく荒くなる}}"))):
    y = 44 + i * 126
    f.text(4, y - 29, n, "t b", "start"); f.text(68, y - 29, d, "t sm", "start")
    for j in range(2):
        c, sr = capture(f"{S}-m-{k}{j}"); s = int(3 * sr); x = 4 + j * 220
        f.text(x, y - 8, f"{n} {v[j]}", "t", "start")
        f.plot(x, y, 212, 72, xr=(0, 4), yr=(-5.4, 5.4)).wave(c["out:Left audio"][s:s + int(4 * sr)], "s2" if j == 0 else "s1")
f.save(S, "knobs", "{{Output with density and clarity set low and high|density・clarity を低くしたときと高くしたときの出力}}")
q = os.path.join(ROOT, "data/figures", S, "knobs.svg"); s = open(q, encoding="utf-8").read()   # スマホでも横スクロールなしで読める幅にする
open(q, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))
