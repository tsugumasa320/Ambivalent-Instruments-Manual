"""Cheby ページの図。すべて実際のモジュールにサイン波を入れて測定。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, capture


def part(f, slug, name, title, w):
    """並べて置く小さい図。画面が狭いと折り返すよう、fig の最小幅を外して保存する。"""
    f.save(slug, name, title); p = os.path.join(ROOT, "data/figures", slug, name + ".svg")
    s = open(p, encoding="utf-8").read().replace('class="fig"', f'class="fig" style="min-width:0;max-width:{w}rem"', 1)
    open(p, "w", encoding="utf-8").write(s)


# H1〜H8 を 1 本ずつ上げたときの波形。音名は元の音がドの場合
names = ["{{C, the original|元のド}}", "{{C, 1 octave up|1 つ上のド}}", "{{the G above that|その上のソ}}", "{{C, 2 octaves up|2 つ上のド}}",
         "{{the E above that|その上のミ}}", "{{the G above that|その上のソ}}", "{{just below the next C|3 つ上のドの少し下}}", "{{C, 3 octaves up|3 つ上のド}}"]
for name, k in (("low", 0), ("high", 4)):
    f = Fig(360, 368)
    for i in range(k, k + 4):
        c, sr = capture(f"cheby-m-h{i + 1}"); n = 200; y = 8 + (i - k) * 90   # 220.5 Hz = 200 サンプルで 1 周期
        f.text(4, y + 34, f"H{i + 1}", "t b", "start"); f.text(4, y + 52, names[i], "t sm", "start")
        p = f.plot(140, y, 214, 76, xr=(0, 1), yr=(-6, 6)); t = np.arange(n + 1) / n
        p.curve(t, c["in:Left audio"][:n + 1], "s0").curve(t, c["out:Left audio"][:n + 1], "s1")
    part(f, "cheby", "harmonics-" + name, f"{{{{Waveforms of H{k + 1} to H{k + 4}|H{k + 1}〜H{k + 4} の波形}}}}", 25)

# 入力の音量と音色
for s, n, d in (("loud", "{{Loud input (5 V)|大きい入力（5 V）}}", "{{bright|明るい音}}"), ("mid", "{{Medium (2.5 V)|中くらい（2.5 V）}}", "{{softer|少し丸い音}}"),
                ("soft", "{{Quiet (1 V)|小さい入力（1 V）}}", "{{mellow, near the original|丸い音。元の音に近い}}")):
    f = Fig(236, 236); c, sr = capture("cheby-m-" + s); o = c["out:Left audio"]; N = 200 * 100
    A = np.abs(np.fft.rfft(o[:N])) / N * 2; a = [A[100 * k] for k in range(1, 9)]; m = max(a); X = 4
    f.text(X, 16, n, "t b", "start"); f.text(X, 34, d, "t sm", "start")
    p = f.plot(X, 44, 228, 70, xr=(0, 2), yr=(-1.15, 1.15)); t = np.arange(401) / 200; p.curve(t, o[:401] / np.abs(o).max(), "s1")
    f.line(X, 210, X + 228, 210, "gr")
    for k, v in enumerate(a):
        x = X + 8 + k * 28; f.rect(x, 210 - 78 * v / m, 16, max(78 * v / m, .8), "s1 fill", 2); f.text(x + 8, 226, f"H{k + 1}", "t sm")
    part(f, "cheby", "level-" + s, n, 16)
