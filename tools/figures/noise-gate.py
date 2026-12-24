"""Noise Gate ページの図。すべて実際のモジュールの出力から描く。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "noise-gate", 440
OPEN = "out:Open (10 V while above threshold)"


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 画面の拡大図: 画面と同じ計算（28 ms ごとの最大音量と、その間に開いたか）を測定波形に当てはめる
c, sr = capture(S + "-m-screen")
lv = np.maximum(np.abs(c["in:Left"]), np.abs(c["in:Right"])); n = int(.028 * sr)
f = Fig(W, 270); p = f.plot(40, 10, 396, 160, xr=(0, 72), yr=(-80, 0))
p.yticks([(0, "0 dB"), (-40, "−40"), (-80, "−80")])
for i in range(72):
    db = 20 * np.log10(max(lv[i * n:(i + 1) * n].max(), 1e-9) / 5); on = c[OPEN][i * n:(i + 1) * n].max() > 5
    x0, x1, y = float(p.px(i)), float(p.px(i + .75)), float(p.py(db))
    f.path(f"M{x0:.1f} {y:.1f}H{x1:.1f}V170H{x0:.1f}Z", ("s1" if on else "s0") + " fill")
f.line(40, float(p.py(-40)), 436, float(p.py(-40)), "ar")
f.text(40, 187, "{{2 s ago|2 秒前}}", "t sm", "start"); f.text(436, 187, "{{now|いま}}", "t sm", "end")
for y, cls, s in ((214, "s1", "{{Gold: open, you hear the sound|金: 開いている（音が聞こえる）}}"), (237, "s0", "{{Grey: closed, turned down|灰: 閉じている（音が下がる）}}")):
    f.path(f"M46 {y - 11}h14v14h-14Z", cls + " fill"); f.text(70, y, s, "t", "start")
f.line(42, 256, 64, 256, "ar"); f.text(70, 260, "{{Line: thresh. Anything above it opens the gate|横線: thresh。これを超えると開く}}", "t", "start")
save(f, "screen", "{{How to read the screen|画面の読み方}}")

# 5 つのつまみが決めるもの
c, sr = capture(S + "-m-times"); t = np.arange(len(c["in:Left"])) / sr
o = np.where(np.diff(c[OPEN]) != 0)[0] / sr; on, off = o[0], o[-1]
key = np.abs(c["in:Sidechain"]); last = np.where(key > 5 * 10 ** (-15 / 20))[0][-1] / sr
f = Fig(W, 362)
f.text(40, 14, "{{Sound in|入ってくる音}}", "t b", "start"); f.text(40, 142, "{{Volume going out|出ていく音量}}", "t b", "start")
p = f.plot(40, 22, 396, 92, xr=(0, .8), yr=(-5.4, 5.4)).wave(c["in:Sidechain"], "s0")
Y = float(p.py(5 * 10 ** (-12 / 20))); f.line(40, Y, 436, Y, "s2"); f.text(430, Y - 8, "{{thresh: opens above this|thresh: これを超えると開く}}", "t b", "end")
q = f.plot(40, 150, 396, 156, xr=(0, .8), yr=(0, 1.18)); k = np.linspace(0, len(t) - 1, 500).astype(int)
for a, b in ((22, 114), (150, 318)):
    for x in (on, on + .04, last, off):
        f.line(float(q.px(x)), a, float(q.px(x)), b, "dash")
q.curve(t[k], c["out:Left"][k] / 5, "s1")
f.text(36, float(q.py(1)) + 4, "100 %", "t sm", "end")
f.text(430, float(q.py(.25)) + 19, "{{floor: level when closed|floor: 閉じている間の音量}}", "t b", "end")
for x, a, b in ((on + .02, "attack", "{{time to open|開くまで}}"), ((last + off) / 2, "hold", "{{stays open|開いたまま待つ}}"), (off + .13, "release", "{{time to close|閉じるまで}}")):
    f.text(float(q.px(x)), 335, a, "t b"); f.text(float(q.px(x)), 352, b, "t sm")
save(f, "times", "{{What thresh, attack, hold, release and floor control|thresh・attack・hold・release・floor が決めるもの}}")

# Gate と Duck
f = Fig(W, 322)
for i, (sc, col, n, d, cls) in enumerate([("m-gate", "in:Sidechain", "side", "{{kick drum going in|入れたキック}}", "s0"), ("m-gate", "out:Left", "Gate", "{{heard only on the kick|キックの間だけ聞こえる}}", "s1"),
                                          ("m-duck", "out:Left", "Duck", "{{drops on each kick|キックのたびに下がる}}", "s1")]):
    c, sr = capture(f"{S}-{sc}"); y = 24 + i * 102
    f.text(4, y - 8, n, "t b", "start"); f.text(48, y - 8, d, "t sm", "start")
    p = f.plot(4, y, 432, 70, xr=(0, 1.1), yr=(-5.4, 5.4))
    if i == 2:
        p.xticks([(.5, "{{0.5 s|0.5 秒}}"), (1, "{{1 s|1 秒}}")])
    p.wave(c[col], cls)
save(f, "duck", "{{Gate and Duck with the same kick on side|同じキックを side に入れたときの Gate と Duck の違い}}")
