"""GroupDelay ページの図。短い打音を 1 つ入れて測った出力から描く。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "group-delay", 440


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


def cap(n):
    c, sr = capture(f"{S}-m-{n}"); return c["in:Left"], c["out:Left"], sr


# 入力と出力の波形
x, y, sr = cap("zap"); a, b = int(.04 * sr), int(.2 * sr); t = np.arange(a, b) / sr - .05
f = Fig(W, 284)
f.text(4, 14, "{{Sound in|入れた音}}", "t b", "start")
f.plot(4, 22, 432, 80, xr=(-.01, .15), yr=(-6.4, 6.4)).curve(t, x[a:b], "s0")
f.text(4, 128, "{{Sound out|出てくる音}}", "t b", "start")
p = f.plot(4, 136, 432, 106, xr=(-.01, .15), yr=(-2.2, 2.4)).xticks([(0, "{{0 s|0 秒}}"), (.05, "0.05"), (.1, "0.1")]); p.curve(t, y[a:b], "s1")
f.text(31, 278, "{{High sounds come first|高い音が先に出る}}", "t b g", "start"); f.text(436, 278, "{{Low sounds come later|低い音が後から出る}}", "t b g", "end")
save(f, "zap", "{{A short hit before and after the module|短い打音と、モジュールを通した後の音}}")


def lateness(n):
    """音の高さごとの到着時刻（帯域ごとの包絡の重心、秒）。入力の到着時刻との差。"""
    x, y, sr = cap(n); fs = np.geomspace(60, 6000, 90); N = len(x); w = np.fft.fftfreq(N, 1 / sr); t = np.arange(N) / sr
    X, Y = np.fft.fft(x), np.fft.fft(y); o = []
    for fc in fs:
        g = np.exp(-.5 * ((w - fc) / (fc / 7)) ** 2)
        e = [np.abs(np.fft.ifft(Z * g)) ** 2 for Z in (X, Y)]
        o.append((e[1] * t).sum() / e[1].sum() - (e[0] * t).sum() / e[0].sum())
    return np.array(o), fs


# 3 つのつまみ: 縦に積む。青 = 左寄り、金 = 右寄り
f = Fig(W, 478)
rows = [("freq", "{{which pitch is delayed most|どの高さを一番遅らせるか}}", "zap", "f2", "112 Hz", "224 Hz"),
        ("amount", "{{how long the delay is|どれだけ長く遅らせるか}}", "a2", "zap", "6", "16"),
        ("pinch", "{{right: fewer pitches, delayed longer|右ほど、狭い範囲だけが長く遅れる}}", "zap", "p2", "1", "3")]
for i, (n, d, s1, s2, l1, l2) in enumerate(rows):
    Y = 26 + i * 150
    f.text(56, Y - 9, n, "t b", "start"); f.text(56 + 8.8 * len(n) + 12, Y - 9, d, "t sm", "start")
    p = f.plot(56, Y, 260, 98, xr=(0, .26), yr=(np.log10(60), np.log10(6000)))
    p.xticks([(.1, "0.1"), (.2, "0.2")])
    f.text(50, Y + 14, "{{high|高い音}}", "t sm", "end"); f.text(50, Y + 92, "{{low|低い音}}", "t sm", "end")
    for q, (s, cls, l) in enumerate(((s1, "s2", "{{left: %s|左寄り: %s}}" % (l1, l1)), (s2, "s1", "{{right: %s|右寄り: %s}}" % (l2, l2)))):
        v, fs = lateness(s); p.curve(v, np.log10(fs), cls)
        f.line(326, Y + 38 + q * 24, 346, Y + 38 + q * 24, cls); f.text(352, Y + 42 + q * 24, l, "t sm", "start")
f.text(186, 466, "{{delay (seconds) →|遅れる時間（秒）→}}", "t sm")
save(f, "knobs", "{{How late each pitch arrives, for different freq, amount and pinch settings|freq・amount・pinch による、音の高さごとの遅れの違い}}")
