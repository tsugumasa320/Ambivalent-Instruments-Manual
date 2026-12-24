"""AutoPanTremolo ページの図。すべて、一定の電圧を入れて測った左右の出力（= 音量の動き）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "autopan-tremolo", 440
RIGHT = "stroke:#e08a3c"   # 右 = 画面と同じオレンジ


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


def gains(name, dur):
    c, sr = capture(f"{S}-m-{name}")
    n = np.linspace(0, dur * sr - 1, 400).astype(int)
    return n / sr, c["out:Left audio"][n] / 5, c["out:Right audio"][n] / 5


def styled(f, p, t, v, cls, style):
    p.curve(t, v, cls); f.add(f.o.pop().replace(f'class="{cls}"', f'class="{cls}" style="{style}"'))


# pan / tremolo × phase の 4 通り
f = Fig(W, 426)
XS, PW = (42, 244), 192
for x, a, b in ((XS[0], "{{phase 0° (default)|phase 0°（初期値）}}", "{{screen lines overlap|画面の線が重なる}}"), (XS[1], "phase 180°", "{{screen lines are mirrored|画面の線が上下逆}}")):
    f.text(x + PW / 2, 16, a, "t b"); f.text(x + PW / 2, 33, b, "t sm")
MOVE, SAME = "{{Moves left and right|左右に動く}}", "{{Both sides pulse together|左右いっしょに揺れる}}"
for r, (n, cells) in enumerate((("pan", (("pan0", MOVE), ("pan180", SAME))), ("tremolo", (("trem0", SAME), ("trem180", MOVE))))):
    y = 66 + r * 176
    f.text(XS[0], y - 7, n, "t b", "start")
    f.text(36, y + 14, "{{loud|大}}", "t sm", "end"); f.text(36, y + 92, "{{silent|無音}}", "t sm", "end")
    for x, (sc, cap) in zip(XS, cells):
        p = f.plot(x, y, PW, 96, xr=(0, 2), yr=(-.08, 1.08)).xticks([(1, "{{1 s|1 秒}}")])
        t, L, R = gains(sc, 2)
        styled(f, p, t, L, "s2", "stroke-width:6;opacity:.6" if cap == SAME else "")   # 重なるときは左を太く下に描く
        styled(f, p, t, R, "s1", RIGHT)
        f.text(x + PW / 2, y + 133, cap, "t b")
f.line(84, 410, 110, 410, "s2"); f.text(118, 414, "{{left volume|左の音量}}", "t sm", "start")
f.add(f'<line x1="250" y1="410" x2="276" y2="410" class="s1" style="{RIGHT}"/>'); f.text(284, 414, "{{right volume|右の音量}}", "t sm", "start")
save(f, "modes", "{{Left and right volume for each combination of the switch and phase|スイッチと phase の組み合わせごとの左右の音量}}")

# wave: 4 つの波形
f = Fig(W, 118)
for i, (sc, n, d, pos) in enumerate((("w0", "{{Smooth|なめらか}}", 2, "{{7 o'clock|7 時}}"), ("w2", "{{Straight|直線}}", 2, "{{10 o'clock|10 時}}"),
                                     ("w4", "{{Rise and drop|上がって落ちる}}", 2, "{{2 o'clock|2 時}}"), ("w6", "{{Random steps|でたらめ}}", 4, "{{5 o'clock|5 時}}"))):
    x = 4 + i * 110; p = f.plot(x, 6, 102, 66, xr=(0, d), yr=(-.1, 1.1))
    t, L, _ = gains(sc, d); p.curve(t, L, "s1"); f.text(x + 51, 92, n, "t b"); f.text(x + 51, 110, pos, "t sm")
save(f, "wave", "{{The four shapes along the wave knob|wave つまみの 4 つの形}}")

# shape
f = Fig(W, 138)
for i, (sc, n, d) in enumerate((("trem0", "shape 0", "{{always moving|ずっと動き続ける}}"), ("shape", "shape 1", "{{stays loud, then stays quiet|大きいまま・小さいままが続く}}"))):
    x = 4 + i * 220; p = f.plot(x, 24, 212, 88, xr=(0, 2), yr=(-.1, 1.1), title=n)
    t, L, _ = gains(sc, 2); p.curve(t, L, "s1"); f.text(x + 106, 130, d, "t sm")
save(f, "shape", "{{Volume movement at shape 0 and 1|shape 0 と 1 の音量の動き}}")
