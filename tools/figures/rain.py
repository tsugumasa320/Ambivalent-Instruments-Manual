"""Rain ページの図。lp/hp を回したときの、高さごとの音の強さ（測定）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "rain", 440


def spectrum(n):
    c, sr = capture("rain-m-" + n); x = c["out:Audio L"]; N = 8192
    s = np.mean([np.abs(np.fft.rfft(x[i:i + N] * np.hanning(N))) ** 2 for i in range(0, len(x) - N, N // 2)], 0); fr = np.fft.rfftfreq(N, 1 / sr)
    fs = np.geomspace(60, 16000, 120)   # 1/6 オクターブ幅で平均
    return fs, np.array([10 * np.log10(s[(fr > q / 1.09) & (fr < q * 1.09)].mean()) for q in fs])


ref = np.median(spectrum("flat")[1])
f = Fig(W, 294); p = f.plot(46, 10, 390, 170, xr=(60, 16000), yr=(-42, 8), logx=True)
p.xticks([(100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")])
f.text(41, 24, "{{strong|強い}}", "t sm", "end"); f.text(41, 176, "{{weak|弱い}}", "t sm", "end")
f.text(46, 214, "{{← low sounds|← 低い音}}", "t", "start"); f.text(436, 214, "{{high sounds →|高い音 →}}", "t", "end")
for i, (n, cls, s) in enumerate((("flat", "s0", "{{knob at the centre: unchanged|つまみが中央: そのまま}}"), ("dark", "s2", "{{turned left: highs removed, muffled|左へ回す: 高い音が減り、こもる}}"),
                                 ("thin", "s1", "{{turned right: lows removed, thin|右へ回す: 低い音が減り、軽くなる}}"))):
    x, y = spectrum(n); p.curve(x, y - ref, cls)
    f.line(56, 236 + i * 23, 84, 236 + i * 23, cls); f.text(94, 240 + i * 23, s, "t", "start")
f.save(S, "tone", "{{Sound strength by pitch for three positions of the lp/hp knob|lp/hp つまみの 3 つの位置での、高さごとの音の強さ}}")
q = os.path.join(ROOT, "data/figures", S, "tone.svg"); s = open(q, encoding="utf-8").read()   # スマホでも横スクロールなしで読める幅にする
open(q, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))
