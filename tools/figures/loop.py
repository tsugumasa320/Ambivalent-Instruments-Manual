"""Loop ページの図。layers・undo・rate は実際のモジュールの出力、states の画面は実物と同じ描き方で拡大したもの。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "loop", 440
RED, ICE, GOLD = "#e5484d", "#8fcdec", "#ffd451"


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# ---- 画面の拡大図。寸法・角度・色は LoopWidget.cpp の LoopScreen と同じ（単位 mm）----
SW, SH, RX, RY, HF, TILT, HEAD = 21.74, 10.86, 10.2, 2.35, 2.45, -.1, .36 * math.pi


def screen(f, x, y, w, state, peaks=None, pos=0.0, label="", fade=1.0, word=""):
    """state: empty / rec / loop。peaks は (2, N) の音量、rec では先頭から pos（0..1）だけ録れている。"""
    f.add(f'<svg x="{x}" y="{y}" width="{w}" height="{w / 2:.1f}" viewBox="-1.2 -.9 24.2 12.1"><rect x="-1.2" y="-.9" width="24.2" height="12.1" rx=".5" fill="#0a0a0b"/>')
    at = lambda a, v: (SW / 2 + RX * math.cos(a), SH / 2 + .35 + RY * math.sin(a) + v + RX * math.cos(a) * TILT)
    ln = lambda P: "M" + "L".join(f"{u:.2f} {v:.2f}" for u, v in P)
    ht = lambda v: HF * .86 * min(1.08, max(.05, (max(v, 0) / 5) ** .8))
    front = lambda a: (a / 2 / math.pi) % 1 < .5

    def band(a0, a1, fill, edge, op=1):
        A = np.linspace(a0, a1, max(3, int(60 * (a1 - a0) / math.pi))); up = [at(a, -HF) for a in A]; dn = [at(a, HF) for a in A]
        f.add(f'<path d="{ln(up + dn[::-1])}Z" fill="{fill}"/><path d="{ln(up)}{ln(dn)}" fill="none" stroke="{edge}" stroke-width=".2" opacity="{op}"/>')

    def lines(ang, pk, fr, col, op):
        d = "".join(ln([at(a, -ht(l)), at(a, ht(r))]) for a, l, r in zip(ang, *pk) if front(a) == fr)
        f.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{.17 if fr else .12}" opacity="{1 if fr else op}"/>')

    f.add(f'<g opacity="{fade}">'); head = GOLD; pi = math.pi
    if state == "empty":
        band(pi, 2 * pi, "#141416", "#454548"); band(0, pi, "#1c1c1e", "#808084")
    elif state == "loop":
        n = peaks.shape[1]; ang = [HEAD + 2 * pi * (pos - (i + .5) / n) for i in range(n)]
        for fr in (False, True):
            band(*((0, pi, "#2b2b2e", "#e8e8e8") if fr else (pi, 2 * pi, "#17171a", "#6c6c70")))
            lines(ang, peaks, fr, "#f0f0f0", .45)
            a = HEAD + 2 * pi * pos
            if front(a) == fr:
                p, q = at(a, -HF), at(a, HF)
                f.add(f'<path d="{ln([p, q])}" stroke="#e0a34a" stroke-width=".3" stroke-dasharray=".5 .4" opacity="{1 if fr else .45}"/>')
    else:
        n = peaks.shape[1]; end = HEAD + 2 * pi * pos; ang = [end - 2 * pi * pos * (i + .5) / n for i in range(n)]; head = "#ff7a7e"
        for fr in (False, True):
            band(*((0, pi, "#18181a", "#555558") if fr else (pi, 2 * pi, "#121213", "#363639")))
            for a0, a1 in (((HEAD, pi), (2 * pi, 2 * pi + HEAD)) if fr else ((pi, 2 * pi),)):
                if end > a0 + .01:
                    band(a0, min(end, a1), "#3a2224" if fr else "#221719", "#ff7a7e" if fr else RED, 1 if fr else .6)
            lines(ang, peaks, fr, "#f0f0f0", .4)
    u, v = at(HEAD, 0)
    f.add(f'<path d="M{u:.2f} {v - HF - .9:.2f}V{v + HF + .7:.2f}" stroke="{head}" stroke-width=".3"/><circle cx="{u:.2f}" cy="{v - HF - .9:.2f}" r=".45" fill="{head}"/></g>')
    f.add(f'<text x=".5" y="1.75" font-size="1.7" font-weight="600" fill="{"#ff7a7e" if state == "rec" or word else "#9a9aa0"}">{word or label}</text></svg>')


def key(f, x, y, s=18):
    f.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="3" fill="#b8373c"/><rect x="{x + 2.5}" y="{y + 2}" width="{s - 5}" height="{s - 6}" rx="2.5" fill="{RED}"/>')


# 1. 赤いボタンの押し方と、そのときの画面
c, sr = capture(S + "-m-screen"); a = np.abs(np.stack([c["in:Left / mono audio"], c["in:Right audio"]])); a = a[:, int(.05 * sr):]
pk = lambda sec, n: np.stack([[ch[int(i * sec * sr / n):int((i + 1) * sec * sr / n)].max() for i in range(n)] for ch in a])
f = Fig(W, 550); H = 88; ys = [6, 142, 278, 414]
screen(f, 4, ys[0], 176, "empty", label="press")
screen(f, 4, ys[1], 176, "rec", pk(1.45, 86), .67, "1.4 s")
screen(f, 4, ys[2], 176, "loop", pk(2.4, 170), .12, "2.4 s")
screen(f, 4, ys[3], 176, "rec", pk(.4, 68), .54, fade=.53, word="erase")   # ループ中に押し続けて 0.4 秒のとき。押した瞬間に録音が始まる
for y, t, b, d in zip(ys, ("{{Empty|空}}", "{{Recording|録音中}}", "{{Looping|ループ中}}", "{{Erasing|消去中}}"),
                      ("{{The screen says “press”.|「press」と出ている}}", "{{A red band grows, the button glows.|赤い帯が伸び、ボタンが明るく光る}}",
                       "{{The recording goes round and round.|録った音の波形が、輪になって回る}}", "{{“erase” appears and the picture fades.|「erase」と出て、輪が薄れていく}}"),
                      ("", "{{Number: seconds recorded so far|数字: 録った秒数}}", "{{Number: length of the loop|数字: ループの長さ}}", "{{Fully faded = gone|消えきったら空に戻る}}")):
    f.text(192, y + 26, t, "t b", "start"); f.text(192, y + 48, b, "t sm", "start"); f.text(192, y + 67, d, "t sm", "start")
for y, s in ((ys[0], "{{Short press|短く押す}}"), (ys[1], "{{Short press|短く押す}}"), (ys[2], "{{Hold for 0.6 s|0.6 秒押し続ける}}")):
    f.arrow(24, y + H + 5, 24, y + 131); key(f, 38, y + H + 15); f.text(64, y + H + 29, s, "t b", "start")
f.arrow(226, ys[2] - 5, 226, ys[1] + H + 5); key(f, 240, ys[1] + H + 15); f.text(266, ys[1] + H + 29, "{{Short press: new take|短く押す: 録り直す}}", "t b", "start")
f.add(f'<path d="M24 {ys[3] + H + 4}V{ys[3] + H + 26}H40" class="ar"/>'); f.text(48, ys[3] + H + 31, "{{Back to Empty. Works while recording, too.|「空」に戻る。録音中に押し続けても消せる}}", "t", "start")
save(f, "states", "{{What the red button does, with the screen at each step|赤いボタンの押し方と、そのときの画面}}")


def strip(f, p, y, spans):
    for a0, a1, col, s, ink in spans:
        X0, X1 = float(p.px(a0)), float(p.px(a1))
        f.add(f'<rect x="{X0:.1f}" y="{y}" width="{X1 - X0:.1f}" height="20" rx="4" fill="{col}"/><text x="{(X0 + X1) / 2:.1f}" y="{y + 14.5}" text-anchor="middle" font-size="12" font-weight="700" fill="{ink}">{s}</text>')


# 2. 重ねる・固定する
c, sr = capture(S + "-m-layers"); X = (0, 7.5); laps = [1.5, 2.7, 3.9, 5.1, 6.3]
f = Fig(W, 274)
f.text(4, 14, "{{What you do|操作}}", "t b", "start"); f.text(4, 66, "{{What you play|弾いた音}}", "t b", "start"); f.text(4, 160, "{{What you hear|聞こえる音}}", "t b", "start")
p = f.plot(4, 74, 432, 62, xr=X, yr=(-5.4, 5.4)); q = f.plot(4, 168, 432, 62, xr=X, yr=(-5.4, 5.4))
strip(f, p, 22, [(.3, 1.5, RED, "{{record|録音}}", "#fff"), (5, 7.5, ICE, "{{freeze on|freeze オン}}", "#10222b")])
for v in laps:
    f.line(float(p.px(v)), 74, float(p.px(v)), 136, "dash"); f.line(float(p.px(v)), 168, float(p.px(v)), 238, "dash")
for i, v in enumerate(laps[:-1]):
    f.text(float(p.px(v + .6)), 246, "{{lap %d|%d 周目}}" % (i + 1, i + 1), "t sm")
f.text(4, 246, "{{time|時間}} →", "t sm", "start")
for r, d in ((p, "in"), (q, "out")):
    r.wave(c["in:Left / mono audio" if d == "in" else "out:Left audio"], "s1"); r.wave(c["in:Right audio" if d == "in" else "out:Right audio"], "s2")
f.path("M4 257h14v10h-14Z", "s1 fill"); f.text(24, 266, "{{played while recording|録音中に弾いた音}}", "t sm", "start")
f.path("M200 257h14v10h-14Z", "s2 fill"); f.text(220, 266, "{{played later|後から弾いた音}}", "t sm", "start")
save(f, "layers", "{{Playing along adds a layer; freeze stops that|弾くと重なり、freeze で止まる}}")

# 3. 録り直しと undo
c, sr = capture(S + "-m-undo")
f = Fig(W, 178)
f.text(4, 14, "{{What you do|操作}}", "t b", "start"); f.text(4, 66, "{{What you hear|聞こえる音}}", "t b", "start")
p = f.plot(4, 74, 432, 62, xr=X, yr=(-5.4, 5.4))
strip(f, p, 22, [(.3, 1.2, RED, "{{rec 1|録音 1}}", "#fff"), (3.0, 3.6, RED, "{{2|2}}", "#fff")])
x = float(p.px(5.4)); f.line(x, 26, x, 136, "dash"); f.text(x + 6, 37, "{{press undo|undo を押す}}", "t b", "start")
for v in (1.2, 3.6):
    f.line(float(p.px(v)), 74, float(p.px(v)), 136, "dash")
p.wave(c["out:Left audio"], "s1"); p.wave(c["out:Right audio"], "s2")
f.text(4, 151, "{{time|時間}} →", "t sm", "start")
f.path("M4 160h14v10h-14Z", "s1 fill"); f.text(24, 169, "{{take 1|1 回目の録音}}", "t sm", "start"); f.path("M200 160h14v10h-14Z", "s2 fill"); f.text(220, 169, "{{take 2|2 回目の録音}}", "t sm", "start")
save(f, "undo", "{{A new take replaces the old one; undo brings it back|録り直すと入れ替わり、undo で戻る}}")

# 4. rate
f = Fig(W, 272)
for i, (sc, n, d) in enumerate((("rate", "1x", "{{as recorded|録ったまま}}"), ("half", "0.5x", "{{half speed: twice as long, one octave lower|半分の速さ: 長さ 2 倍、1 オクターブ低い}}"), ("reverse", "−1x", "{{backwards: the fading tail comes first|逆回し: 消えぎわから始まる}}"))):
    c, sr = capture(f"{S}-m-{sc}"); y = 24 + i * 86
    f.text(4, y - 8, n, "t b g", "start"); f.text(42, y - 8, d, "t sm", "start")
    p = f.plot(4, y, 432, 52, xr=(0, 3.2), yr=(-5.4, 5.4))
    for v in np.arange(1.6 if sc == "half" else .8, 3.1, 1.6 if sc == "half" else .8):
        f.line(float(p.px(v)), y, float(p.px(v)), y + 52, "dash")
    p.wave(c["out:Left audio"], "s1")
f.text(4, 264, "{{time|時間}} →", "t sm", "start"); f.text(436, 264, "{{dashed line: the loop starts again|破線: ループの切れ目}}", "t sm", "end")
save(f, "rate", "{{The same loop at three rate settings|同じループを rate の 3 つの設定で鳴らした波形}}")
