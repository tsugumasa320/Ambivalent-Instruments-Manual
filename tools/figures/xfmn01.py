"""XFMN01 ページの図。fm は式から描いた概念図、index と modes は実際のモジュールの測定。スマホでも切れないよう幅 440 で組む。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import Fig, ROOT, capture

W = 440


def save(f, name, title):
    """横スクロールさせず、画面幅に合わせて縮める。"""
    f.save("xfmn01", name, title); p = os.path.join(ROOT, "data/figures/xfmn01", name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace(f'class="fig" viewBox="0 0 {W}', f'class="fig" style="min-width:0;max-width:540px" viewBox="-2 0 {W + 4}', 1))


# FM の考え方（作図）
f = Fig(W, 164); t = np.linspace(0, 1, 600); b = 114; g = 49
boxes = [("{{Unheard wave|聞こえない波}}", "{{speed: freq × ratio|速さ: freq × ratio}}", np.sin(2 * np.pi * 9 * t), "s3"),
         ("{{Heard wave|聞こえる波}}", "{{pitch: freq|高さ: freq}}", np.sin(2 * np.pi * 3 * t), "s0"),
         ("{{Result|結果}}", "{{bright and complex|明るく複雑な音}}", np.sin(2 * np.pi * 3 * t + 1.6 * np.sin(2 * np.pi * 9 * t)), "s1")]
for i, (a, d, y, c) in enumerate(boxes):
    x = i * (b + g); f.text(x + b / 2, 22, a, "t b"); f.plot(x, 34, b, 92, yr=(-1.25, 1.25)).curve(t, y, c); f.text(x + b / 2, 148, d, "t sm")
f.arrow(b + 5, 80, b + g - 5, 80); f.text(b + g / 2, 70, "index", "t b g"); f.text(b + g / 2, 98, "{{shakes|揺らす}}", "t sm")
f.arrow(2 * b + g + 5, 80, 2 * b + 2 * g - 5, 80)
save(f, "fm", "{{FM: one wave shakes another|FM: 一方の波がもう一方を揺らす}}")


def rows(items, name, title):
    f = Fig(W, 42 + 118 * len(items)); pw = 212
    f.text(0, 16, "{{Wave (15 ms)|波の形（15 ms）}}", "t sm", "start"); f.text(W - pw, 16, "{{Tones inside: low → high|含まれる音: 低い → 高い}}", "t sm", "start")
    for i, (sc, n, d) in enumerate(items):
        c, sr = capture("xfmn01-" + sc); a = c["out:Left"]; y = 48 + i * 118
        f.add(f'<text x="0" y="{y - 8}" class="t b">{n}<tspan class="t sm" dx="8">{d}</tspan></text>')
        k = int(.1 * sr); w = a[k:k + int(.015 * sr)]
        f.plot(0, y, pw, 80, yr=(-5.5, 5.5)).curve(np.linspace(0, 1, len(w)), w)
        F = np.abs(np.fft.rfft(a * np.hanning(len(a)))); F = 20 * np.log10(F / F.max() + 1e-9); fr = np.fft.rfftfreq(len(a), 1 / sr)
        p = f.plot(W - pw, y, pw, 80, xr=(50, 16000), yr=(-60, 4), logx=True)
        p.xticks([(v, s if i == len(items) - 1 else "") for v, s in ((100, "100 Hz"), (1000, "1 kHz"), (10000, ""))])
        if i == len(items) - 1:
            f.text(W, y + 95, "10 kHz", "t sm", "end")
        e = np.geomspace(50, 16000, pw + 1); m = [F[(fr >= l) & (fr < h)].max() if ((fr >= l) & (fr < h)).any() else np.interp(l, fr, F) for l, h in zip(e, e[1:])]
        p.curve(e[:-1], np.maximum(m, -60), "s2")
    save(f, name, title)


rows([("m-low", "index 0.1", "{{barely shaken|ほとんど揺らさない}}"), ("m-high", "index 5, ratio 3", "{{whole number: in tune|整数: 音程が保たれる}}"),
      ("m-metal", "index 5, ratio 7.3", "{{in between: metallic|半端な値: 金属的}}")], "index", "{{Effect of index and ratio|index と ratio の効果}}")
rows([("m-pure", "pure", "{{spikes: a clear pitch|尖った山: 音程がはっきり}}"), ("m-wide", "wide", "{{one smooth hill: mostly noise|なだらか: ほぼノイズ}}"),
      ("m-chaos", "chaos", "{{one smooth hill: no steady pitch|なだらか: 音程が定まらない}}")], "modes", "{{The three modes|3 つのモード}}")
