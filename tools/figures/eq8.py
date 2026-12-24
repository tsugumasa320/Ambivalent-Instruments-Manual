"""EQ8 ページの図。map は一般的な目安、shapes と presets は実際のモジュールのインパルス応答から測定。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, response


def part(f, slug, name, title, w):
    """並べて置く小さい図。画面が狭いと折り返すよう、fig の最小幅を外して保存する。"""
    f.save(slug, name, title); p = os.path.join(ROOT, "data/figures", slug, name + ".svg")
    s = open(p, encoding="utf-8").read().replace('class="fig"', f'class="fig" style="min-width:0;max-width:{w}rem"', 1)
    open(p, "w", encoding="utf-8").write(s)


BANDS = [(60, "60Hz"), (170, "170Hz"), (310, "310Hz"), (600, "600Hz"), (1000, "1kHz"), (3000, "3kHz"), (6000, "6kHz"), (12000, "12kHz")]

# 帯域早見図（目安）
f = Fig(720, 300); p = f.plot(110, 62, 600, 196, xr=(35, 18000), yr=(0, 1), logx=True)
f.text(110, 14, "{{← low sounds|← 低い音}}", "t b", "start"); f.text(710, 14, "{{high sounds →|高い音 →}}", "t b", "end")
for hz, n in BANDS:
    X = float(p.px(hz)); f.line(X, 54, X, 258, "gr"); f.text(X, 46, n, "t b g")
rows = [("{{Kick drum|キック}}", 45, 120, 2000, 5000), ("{{Bass|ベース}}", 45, 300, 600, 1200), ("{{Voice|声}}", 120, 500, 2000, 6000),
        ("{{Snare|スネア}}", 150, 350, 2500, 8000), ("{{Hi-hats|ハイハット}}", 5000, 16000, None, None)]
for i, (n, a, b, c, d) in enumerate(rows):
    y = 74 + i * 38; f.text(100, y + 13, n, "t", "end")
    f.rect(float(p.px(a)), y, float(p.px(b) - p.px(a)), 18, "s1 fill", 9)
    if c:
        f.rect(float(p.px(c)), y, float(p.px(d) - p.px(c)), 18, "s2 fill", 9)
f.rect(110, 273, 18, 10, "s1 fill", 5); f.text(134, 282, "{{body of the sound|音の太さ・本体}}", "t sm", "start")
f.rect(330, 273, 18, 10, "s2 fill", 5); f.text(354, 282, "{{attack and clarity|アタック・輪郭}}", "t sm", "start")
f.save("eq8", "map", "{{Which slider affects which sound|どのスライダーがどの音に効くか}}")

# スライダーの効き方（測定）。文字は線と同じ色
GOLD, BLUE, GREEN = (f'style="fill:var(--{c});font-weight:700"' for c in ("gold", "blue", "green"))
f = Fig(720, 250); p = f.plot(50, 28, 660, 186, xr=(20, 20000), yr=(-8, 8), logx=True)
p.xticks([(60, "60 Hz"), (1000, "1 kHz"), (12000, "12 kHz")]).yticks([(6, "+6 dB"), (0, "0"), (-6, "−6 dB")])
for s, c in (("m-b1", "s2"), ("m-b8", "s3"), ("m-b5n", "s0"), ("m-b5", "s1")):
    x, y = response("eq8-" + s, "out:Left"); p.curve(x, y, c)
f.text(float(p.px(72)), 76, "{{60Hz: everything below|60Hz: ここから下すべて}}", "t sm", "start", BLUE)
f.text(float(p.px(1000)), 43, "{{1kHz: only around here|1kHz: この周りだけ}}", "t sm", extra=GOLD)
f.text(float(p.px(9800)), 76, "{{12kHz: everything above|12kHz: ここから上すべて}}", "t sm", "end", GREEN)
f.text(50, 16, "{{louder ↑|大きくなる ↑}}", "t sm", "start"); f.text(float(p.px(1350)), 207, "{{1kHz slider to the left|1kHz を左に動かしたとき}}", "t sm", "start")
f.save("eq8", "shapes", "{{Frequency response of single sliders|スライダー 1 本ごとの周波数特性}}")

# 右クリックのプリセット（測定）
for s, n in (("smile", "Smile Curve"), ("bass", "Bass Boost"), ("presence", "Presence Boost"), ("vocal", "Vocal EQ")):
    f = Fig(360, 162); p = f.plot(44, 26, 306, 112, xr=(20, 20000), yr=(-9, 9), logx=True, title=n)
    p.xticks([(60, "60 Hz"), (1000, "1 kHz"), (12000, "12 kHz")]).yticks([(6, "+6"), (0, "0 dB"), (-6, "−6")])
    p.curve(*response("eq8-m-" + s, "out:Left"), "s1")
    part(f, "eq8", "preset-" + s, "{{Curve of " + n + "|" + n + " のカーブ}}", 25)
