"""Crackl ページの図。voice は作図（概念図）、modulo と sr は実際のモジュールの測定。スマホでも切れないよう幅 440 で組む。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, capture

W = 440


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save("crackl", name, title); p = os.path.join(ROOT, "data/figures/crackl", name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace(f'class="fig" viewBox="0 0 {W}', f'class="fig" style="min-width:0;max-width:540px" viewBox="-2 0 {W + 4}', 1))


# 1 つの声の作り方（作図）
f = Fig(W, 164); t = np.linspace(0, 1, 800); lv = np.array([.35, 1, .15, .7, .5, .95, .25, .6])[(t * 7.999).astype(int)]; s = np.sin(2 * np.pi * 24 * t); b = 130; g = 25
for i, (a, d, y, c) in enumerate([("{{Steady tone|一定の音}}", "{{pitch: freq|高さ: freq}}", s * .9, "s0"), ("{{Random level|でたらめな音量}}", "{{speed: n.mod|飛ぶ速さ: n.mod}}", lv * 1.8 - .95, "s2"),
                                 ("{{Crackle|ぱちぱちした音}}", "{{one voice|これが 1 つの声}}", s * lv * .9, "s1")]):
    x = i * (b + g); f.text(x + b / 2, 22, a, "t b"); f.plot(x, 32, b, 96, yr=(-1.1, 1.1)).curve(t, y, c); f.text(x + b / 2, 150, d, "t sm")
f.text(b + g / 2, 85, "×", "t b"); f.text(2 * b + 1.5 * g, 85, "=", "t b")
save(f, "voice", "{{How one voice is made|1 つの声の作り方}}")


def knob(f, x, y, turn, r=13):
    """turn: 0=左端 1=右端"""
    a = math.radians(-149.4 + 298.8 * turn); f.add(f'<circle cx="{x}" cy="{y}" r="{r}" class="box"/>')
    f.line(x, y, x + r * math.sin(a), y - r * math.cos(a), "s1")


def rows(items, name, title, ms, score):
    """音量はでたらめに変わるので、score が最大の（特徴がよく見える）ms ミリ秒を測定の中から選ぶ。"""
    f = Fig(W, 24 + 126 * len(items))
    for i, (sc, turn, name_, d) in enumerate(items):
        c, sr = capture("crackl-" + sc); a = c["out:Out"]; n = int(ms * sr / 1000); y = 38 + i * 126
        k = max(range(0, len(a) - n, n // 4), key=lambda j: score(a[j:j + n])); a = a[k:k + n]
        knob(f, 14, y - 21, turn); f.add(f'<text x="38" y="{y - 16}" class="t b">{name_}<tspan class="t sm" dx="8">{d}</tspan></text>')
        p = f.plot(32, y, W - 33, 80, xr=(0, ms), yr=(-3.6, 3.6)); p.yticks([(3, "+3 V"), (0, "0 V"), (-3, "−3 V")]).curve(np.arange(len(a)) / sr * 1000, a)
    f.text(32 + (W - 33) / 2, 16 + 126 * len(items), f"{{{{time: {ms} ms|時間: {ms} ms}}}}", "t sm"); save(f, name, title)


rows([("m-mod0", 0, "modulo 0", "{{low ceiling: small, many cuts|天井が低い: 小さく、何度も切れる}}"), ("m-mod5", .5, "modulo 0.5", "{{about half as tall|高さは右端の半分ほど}}"), ("m-mod1", 1, "modulo 1", "{{high ceiling: tall, few cuts|天井が高い: 大きく、あまり切れない}}")],
     "modulo", "{{Output at three modulo settings|modulo の 3 つの位置での出力}}", 10, lambda w: np.abs(np.diff(w)).sum())
rows([("m-sr100", 0, "sr 1", "{{far left: smooth|左端: なめらか}}"), ("m-sr20", .8, "sr 0.2", "{{3 o'clock: rough|3 時: 粗い}}"), ("m-sr05", .95, "sr 0.05", "{{almost fully right: broken|右端の手前: 壊れた音}}")],
     "sr", "{{Output at three sr settings|sr の 3 つの位置での出力}}", 10, lambda w: (np.abs(w) < 1.5).sum())
