"""Feedback EQ8 ページの図。sides と ringing は実際のモジュールで測定。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib import Fig, capture, response

# 信号の流れ
f = Fig(720, 140)
b = f.flow([("in", "io"), "+", ("{{8 EQ sliders|8 本のスライダー}}\n{{boost one range|音域を上げる}}", "hi"), ("out", "io")], y=18, h=54, gap=46, x0=60)
x, y, w, h = b[2]; ax = b[1][0] + b[1][2] / 2; ox = x + w + 23
f.path(f"M{ox:.0f} {y + h / 2:.0f}V{y + h + 36:.0f}H{ax:.0f}V{y + h + 8:.0f}", "ar"); f.arrow(ax, y + h + 14, ax, y + h + 2)
f.text((ox + ax) / 2, y + h + 54, "{{feedback: the output goes around again|feedback: 出た音をもう一度入れる}}", "t b g")
f.save("feedback-eq8", "flow", "{{Signal flow: the output returns to the input|信号の流れ。出力が入力へ戻る}}")

# 響きが伸びて鳴り続けるまで（測定）
f = Fig(720, 330)
rows = [("m-r0", "0 %", "{{Just a click|「コッ」と鳴るだけ}}"), ("m-r1", "47 %", "{{A short ring|短く響く}}"),
        ("m-r2", "50 %", "{{A long ring|長く響く}}"), ("m-r3", "55 %", "{{Never stops|鳴り続ける}}")]
for i, (s, n, d) in enumerate(rows):
    c, sr = capture("feedback-eq8-" + s); y = 12 + i * 75
    f.text(4, y + 28, n, "t b", "start"); f.text(4, y + 46, d, "t sm", "start")
    p = f.plot(170, y, 540, 64, xr=(-0.02, 0.5), yr=(-10, 10))
    p.xticks([(t, "" if i < 3 else f"{t:g} s") for t in (0, .1, .2, .3, .4)])
    p.wave(c["out:Left"][:int(.52 * sr)], "s1" if i < 3 else "s2")
f.save("feedback-eq8", "ringing", "{{Output for one click at four feedback settings|feedback を変えて短い音を 1 つ入れたときの出力}}")

# 右と左の違い（測定）
f = Fig(720, 220); p = f.plot(58, 24, 652, 160, xr=(20, 20000), yr=(-8, 9), logx=True)
p.xticks([(100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")]).yticks([(6, "+6 dB"), (0, "0"), (-6, "−6 dB")])
p.curve([20, 20000], [0, 0], "s0")
p.curve(*response("feedback-eq8-m-pos", "out:Left"), "s1").curve(*response("feedback-eq8-m-neg", "out:Left"), "s2")
f.text(float(p.px(500)), 78, "{{right (+50 %): louder|右（+50 %）: 大きくなる}}", "t b g")
f.text(float(p.px(500)), 166, "{{left (−50 %): quieter|左（−50 %）: 小さくなる}}", "t b", extra='style="fill:var(--blue)"')
f.text(58, 14, "{{← low sounds|← 低い音}}", "t b", "start"); f.text(710, 14, "{{high sounds →|高い音 →}}", "t b", "end")
f.save("feedback-eq8", "sides", "{{Frequency response at +50 % and −50 % feedback|feedback +50 % と −50 % の周波数特性}}")
