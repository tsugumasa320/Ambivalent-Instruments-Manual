"""Lowsn ページの図。すべて実際のモジュールで測定。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib import Fig, ROOT, capture

def part(f, slug, name, title, w):
    """並べて置く小さい図。画面が狭いと折り返すよう、fig の最小幅を外して保存する。"""
    f.save(slug, name, title); p = os.path.join(ROOT, "data/figures", slug, name + ".svg")
    s = open(p, encoding="utf-8").read().replace('class="fig"', f'class="fig" style="min-width:0;max-width:{w}rem"', 1)
    open(p, "w", encoding="utf-8").write(s)

# drive と波形
for name, s, n, d in (("in", None, "{{Original|元の音}}", "{{smooth wave|なめらかな波}}"), ("0", "m-d0", "drive 0", "{{slightly rounded|少し丸くなる}}"),
                      ("20", "m-d20", "drive 20", "{{flat tops: distortion|上下が平ら = 歪み}}"), ("100", "m-d100", "drive 100", "{{square: maximum buzz|四角い = 最大の歪み}}")):
    f = Fig(176, 182); c, sr = capture("lowsn-" + (s or "m-d0")); w = c["in:Left audio" if s is None else "out:Left audio"][:876]
    f.text(4, 16, n, "t b", "start"); f.text(4, 34, d, "t sm", "start")
    p = f.plot(4, 46, 168, 130, xr=(0, 2), yr=(-5.6, 5.6)); p.curve([2 * k / 881 for k in range(876)], w, "s0" if s is None else "s1")
    part(f, "lowsn", "drive-" + name, "{{Waveform|波形}}: " + n, 13)

# 余韻の持ち上がり
f = Fig(720, 330)
for i, (s, n, d) in enumerate(((None, "{{Original|元の音}}", "{{fades out|自然に消える}}"), ("m-t0", "drive 0", "{{much the same|ほぼ同じ}}"),
                               ("m-t40", "drive 40", "{{longer tail|余韻が伸びる}}"), ("m-t100", "drive 100", "{{hardly fades|なかなか消えない}}"))):
    c, sr = capture("lowsn-" + (s or "m-t0")); w = c["in:Left audio" if s is None else "out:Left audio"]; y = 12 + i * 75
    f.text(4, y + 28, n, "t b", "start"); f.text(4, y + 46, d, "t sm", "start")
    p = f.plot(140, y, 570, 64, xr=(-.1, 2), yr=(-5.6, 5.6)); p.xticks([(t, "" if i < 3 else f"{t:g} s") for t in (0, .5, 1, 1.5)]); p.wave(w, "s0" if s is None else "s1")
f.save("lowsn", "tail", "{{A fading note at different drive settings|消えていく音を drive を変えて通した結果}}")
