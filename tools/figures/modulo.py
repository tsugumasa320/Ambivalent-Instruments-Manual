"""Modulo ページの図。どちらも実際のモジュールに 100 Hz・±5 V のサイン波を入れた測定。スマホでも切れないよう幅 440 で組む。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, capture

W = 440


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save("modulo", name, title); p = os.path.join(ROOT, "data/figures/modulo", name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace(f'class="fig" viewBox="0 0 {W}', f'class="fig" style="min-width:0;max-width:540px" viewBox="-2 0 {W + 4}', 1))


def get(sc, t0, t1):
    c, sr = capture("modulo-" + sc); a, b = int(t0 * sr / 1000), int(t1 * sr / 1000); return np.arange(b - a) / sr * 1000, c["in:Audio"][a:b], c["out:Audio"][a:b]


# 1 周期の拡大: はみ出すと反対側へ。最初に上へはみ出す瞬間が中央に来るように切り出す
f = Fig(W, 262); x, i, o = get("m-050", 4.4, 14.42); p = f.plot(44, 6, W - 45, 236, xr=(0, 10), yr=(-5.6, 5.6)); Y = lambda v: float(p.py(v)); X = lambda v: float(p.px(v))
f.rect(44, Y(1.25), W - 45, Y(-1.25) - Y(1.25), "area", 0)
p.yticks([(5, "+5 V"), (1.25, "+1.25"), (0, "0 V"), (-1.25, "−1.25"), (-5, "−5 V")]).curve(x, i, "s0").curve(x, o, "s1")
k = next(n for n in range(1, len(i)) if x[n] > 3 and i[n - 1] < 1.25 <= i[n]); xk = X(x[k])   # 上へはみ出す瞬間
for v in (1.25, -1.25):
    f.add(f'<circle cx="{xk:.1f}" cy="{Y(v):.1f}" r="6" class="dash" style="stroke:var(--md-default-fg-color);stroke-dasharray:none;stroke-width:1.8"/>')
f.text(X(.35), Y(4.1), "{{1. Too high here…|1. ここで上にはみ出すと}}", "t b", "start"); f.arrow(X(4.1), Y(3.7), xk - 7, Y(1.25) - 5)
f.text(X(9.85), Y(-4.3), "{{2. …so it reappears here|2. 下から現れる}}", "t b", "end"); f.arrow(X(7.2), Y(-3.7), xk + 6, Y(-1.25) + 6)
f.text(X(float(x[int(np.argmax(i))])), Y(3.35), "{{sound in|入れた音}}", "t sm"); f.text(X(.35), Y(1.6), "{{sound out|出てくる音}}", "t b g", "start")
f.text(44 + (W - 45) / 2, 258, "{{time: one cycle of the wave (10 ms)|時間: 波の 1 周期（10 ms）}}", "t sm")
save(f, "wrap", "{{Peaks that leave the band re-enter from the other side|帯をはみ出した波は反対側から戻る}}")

# % x の違い
f = Fig(W, 372)
for n, (sc, v, d) in enumerate([("m-100", "1", "{{a few jumps|少しだけ飛ぶ}}"), ("m-050", "0.5", "{{buzzing|ブザーのよう}}"), ("m-020", "0.2", "{{harsh, and quieter|激しいが、音は小さい}}")]):
    y = 26 + n * 116; x, i, o = get(sc, 0, 20); f.add(f'<text x="50" y="{y - 8}" class="t b">% x = {v}<tspan class="t sm" dx="8">{d}</tspan></text>')
    f.plot(50, y, W - 51, 80, xr=(0, 20), yr=(-2.8, 2.8)).yticks([(2.5, "+2.5 V"), (-2.5, "−2.5 V")]).curve(x, o, "s1")
f.text(50 + (W - 51) / 2, 362, "{{time: 20 ms|時間: 20 ms}}", "t sm")
save(f, "values", "{{Output at three settings of % x|% x の 3 つの値での出力}}")
