"""Glitch Osc ページの図。loops は概念図、path と fb は実際のモジュールの測定。"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "glitch-osc", 440

# 旧パッチ用の隠れた端子はパネルに見えないので、パネル図の座標データから除く。設定例の札に収まるよう、interval の説明も省く
# （build_shots.py のあとに毎回必要）
for p in glob.glob(os.path.join(ROOT, "data/shots", S + "-*.json")):
    d = json.load(open(p, encoding="utf-8")); k = [i for i in d["inputs"] if not i["name"].startswith("Left pitch only")]
    q = next(x for x in d["params"] if x["name"] == "Interval"); v = q["display"].split(" (")[0]
    if len(k) < len(d["inputs"]) or v != q["display"]:
        d["inputs"] = k; q["display"] = v; json.dump(d, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 2 つの声が互いの音程を曲げる（作図）
f = Fig(W, 176)
for x, a, b, o in ((10, "{{Left voice|左の声}}", "pitch", "out L"), (290, "{{Right voice|右の声}}", "pitch + interval", "out R")):
    f.rect(x, 30, 140, 74, "box hi"); f.text(x + 70, 62, a, "t b"); f.text(x + 70, 82, b, "t sm")
    f.arrow(x + 70, 108, x + 70, 142); f.text(x + 70, 162, o, "t b")
f.arrow(158, 54, 282, 54); f.arrow(282, 82, 158, 82)
f.text(220, 44, "{{bends the pitch|音程を曲げる}}", "t sm"); f.text(220, 73, "cross", "t b g"); f.text(220, 100, "{{bends the pitch|音程を曲げる}}", "t sm")
save(f, "loops", "{{Two voices bend each other's pitch|2 つの声が互いの音程を曲げる}}")

# cross を上げたときの波と、含まれる音
f = Fig(W, 500); pw = 206
f.line(0, 12, 20, 12, "s0"); f.text(26, 16, "{{left|左}}", "t sm", "start"); f.line(66, 12, 86, 12, "s1"); f.text(92, 16, "{{right|右}}", "t sm", "start")
f.text(W - pw, 16, "{{Tones inside: low → high|含まれる音: 低い → 高い}}", "t sm", "start")
for i, (sc, n, d) in enumerate((("m-0", "0 %", "{{clean, two notes|澄んだ 2 つの音}}"), ("m-42", "42 %", "{{starts to growl|少しうなる}}"), ("m-65", "65 %", "{{metallic|金属的な響き}}"), ("m-100", "100 %", "{{close to noise|ノイズに近い}}"))):
    c, sr = capture(f"{S}-{sc}"); y = 50 + i * 114; l, r = c["out:Left"], c["out:Right"]
    f.add(f'<text x="0" y="{y - 8}" class="t b">cross {n}<tspan class="t sm" dx="8">{d}</tspan></text>')
    k = np.where((l[:-1] < 0) & (l[1:] >= 0))[0]; k = k[k > sr // 10][0]; m = int(.0154 * sr); p = f.plot(0, y, pw, 78, yr=(-9, 9)); t = np.linspace(0, 1, m)
    p.curve(t, l[k:k + m], "s0"); p.curve(t, r[k:k + m], "s1")
    h = np.hanning(len(l)); F = np.sqrt(np.abs(np.fft.rfft(l * h)) ** 2 + np.abs(np.fft.rfft(r * h)) ** 2); F = 20 * np.log10(F / F.max() + 1e-9); fr = np.fft.rfftfreq(len(l), 1 / sr)
    q = f.plot(W - pw, y, pw, 78, xr=(50, 16000), yr=(-60, 4), logx=True)
    q.xticks([(v, s if i == 3 else "") for v, s in ((100, "100 Hz"), (1000, "1 kHz"), (10000, ""))])
    if i == 3:
        f.text(W, y + 93, "10 kHz", "t sm", "end")
    e = np.geomspace(50, 16000, pw + 1); q.curve(e[:-1], [max(F[(fr >= a) & (fr < b)].max() if ((fr >= a) & (fr < b)).any() else np.interp(a, fr, F), -60) for a, b in zip(e, e[1:])], "s2")
save(f, "path", "{{From clean to broken as cross goes up|cross を上げると、澄んだ音から壊れた音へ}}")

# 同じゲートを fb 端子に入れ、fb つまみだけを変える
f = Fig(W, 326); f.text(0, 14, "{{Gate signal into the fb jack|fb 端子に入れた ゲート 信号}}", "t b", "start")
g, sr = capture(S + "-m-fb1"); T = len(g["out:Left"]) / sr; p = f.plot(0, 22, W, 24, xr=(0, T), yr=(-1, 11)); t = np.arange(len(g["out:Left"])) / sr
p.curve(t[::50], g["in:Feedback (5 V = 50%)"][::50], "s3")
for i, (sc, a, b) in enumerate((("m-fb1", "{{fb 84 %, 10 o'clock|fb 84 %（10 時）}}", "{{stops at once|すぐ止まる}}"), ("m-fb2", "{{fb 99 %, just before 12|fb 99 %（12 時の少し手前）}}", "{{rings on, then fades|余韻が残る}}"), ("m-fb3", "{{fb 102 %, 1 o'clock|fb 102 %（1 時）}}", "{{never stops|鳴り続ける}}"))):
    c, sr = capture(f"{S}-{sc}"); y = 78 + i * 80
    f.text(0, y - 8, a, "t b", "start"); f.text(W, y - 8, b, "t", "end")
    p = f.plot(0, y, W, 48, xr=(0, T), yr=(-5.6, 5.6)); p.wave(c["out:Left"], "s1")
    for v in (.1, .3):
        f.line(float(p.px(v)), y, float(p.px(v)), y + 48, "dash")
p.xticks([(.5, "{{0.5 s|0.5 秒}}"), (1, "{{1 s|1 秒}}")])
save(f, "fb", "{{The fb knob decides how a note ends|fb つまみで音の終わり方が決まる}}")
