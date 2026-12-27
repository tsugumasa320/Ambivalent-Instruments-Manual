"""Vowel Space ページの図。map は画面の説明（座標は VowelMap.hpp と同じ計算）、vowels と ring は測定。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib import ROOT, Fig, response

S, W = "vowel-space", 440


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 地図の読み方。男声の F1 / F2 [Hz]（VowelSpaceDSP.hpp の表）
F12 = [[(270, 2290), (285, 1411), (300, 870)], [(476, 2089), (500, 1500), (497, 910)], [(530, 1840), (640, 1190), (570, 840)], [(660, 1720), (695, 1369), (730, 1090)]]
a1, a2 = [q[0] for r in F12 for q in r], [q[1] for r in F12 for q in r]
X = lambda f2: 110 + 220 * math.log(max(a2) / f2) / math.log(max(a2) / min(a2))
Y = lambda f1: 62 + 190 * math.log(f1 / min(a1)) / math.log(max(a1) / min(a1))
P = [[(X(q[1]), Y(q[0])) for q in r] for r in F12]
f = Fig(W, 334)
f.add('<rect x="8" y="8" width="424" height="296" rx="8" fill="#0d0d0e"/>')
ring = [P[0][0], P[0][1], P[0][2], P[1][2], P[2][2], P[3][2], P[3][1], P[3][0], P[2][0], P[1][0]]
f.add('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in ring) + 'Z" fill="#1b1b1d" stroke="#ebebeb" stroke-width="2.5"/>')
t = lambda x, y, s, c="#ebebeb", a="middle", z=13: f.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" style="font-size:{z}px;font-weight:700;fill:{c}">{s}</text>')
for (x, y), s, dx, dy, an in ((P[0][0], "{{i (ee)|i（イ）}}", -10, 5, "end"), (P[1][0], "{{e (ay)|e（エ）}}", -10, 5, "end"), (P[3][1], "{{a (ah)|a（ア）}}", 0, 26, "middle"), (P[1][2], "{{o (oh)|o（オ）}}", 12, 5, "start"), (P[0][2], "{{u (oo)|u（ウ）}}", 12, 5, "start")):
    f.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#ebebeb"/>'); t(x + dx, y + dy, s, a=an, z=15)
gx, gy = P[1][1]; f.add(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="16" fill="#ffc54a" opacity=".22"/><circle cx="{gx:.1f}" cy="{gy:.1f}" r="9" fill="#ffc54a"/>')
t(gx, gy + 36, "{{drag|ドラッグ}}", "#ffc54a")
t(220, 34, "{{mouth nearly closed|口を閉じ気味}}", "#a0a0a4"); t(220, 294, "{{mouth wide open|口を大きく開く}}", "#a0a0a4", z=12)
f.text(220, 322, "{{Left: tongue forward. Right: tongue back, lips rounded|左: 舌が前　右: 舌が後ろで、唇を丸める}}", "t")
save(f, "map", "{{How to read the map|地図の読み方}}")

# 同じ音を通したときに強まる高さ
TK = [(200, "200"), (500, "500"), (1000, "1k"), (2000, "2k"), (5000, "5k")]
f = Fig(W, 372)
for i, (sc, name) in enumerate((("m-i", "{{i (ee)|i（イ）}}"), ("m-a", "{{a (ah)|a（ア）}}"), ("m-u", "{{u (oo)|u（ウ）}}"))):
    fr, db = response(f"{S}-{sc}", "out:Left / mono"); k = (fr > 100) & (fr < 8000); y = 26 + i * 110
    print(sc, "peaks:", [round(float(fr[j])) for j in range(1, len(fr) - 1) if k[j] and db[j] > db[j - 1] and db[j] > db[j + 1]])
    f.text(6, y - 7, name, "t b", "start"); p = f.plot(6, y, 428, 74, xr=(100, 8000), yr=(-62, 4), logx=True)
    if i == 2: p.xticks(TK)
    p.curve(fr[k], db[k] - db[k].max(), "s1")
f.text(220, 354, "{{Pitch of the sound (Hz)|音の高さ（Hz）}}", "t")
save(f, "vowels", "{{Which pitches each vowel boosts|母音ごとに強まる高さ}}")

# ring
f = Fig(W, 250); p = f.plot(48, 34, 380, 160, xr=(100, 8000), yr=(-62, 4), logx=True); p.xticks(TK)
f.text(42, 48, "{{loud|大}}", "t sm", "end"); f.text(42, 190, "{{quiet|小}}", "t sm", "end")
for sc, c in (("m-r0", "s0"), ("m-r1", "s1")):
    fr, db = response(f"{S}-{sc}", "out:Left / mono"); k = (fr > 100) & (fr < 8000); p.curve(fr[k], db[k] - db[k].max(), c)
    print(sc, "3k rel:", round(float(max(db[(fr > 2300) & (fr < 3600)]) - db[k].max()), 1))
f.line(110, 16, 132, 16, "s0"); f.text(138, 20, "ring 0 %", "t b", "start"); f.line(248, 16, 270, 16, "s1"); f.text(276, 20, "ring 100 %", "t b", "start")
f.text(238, 236, "{{Pitch of the sound (Hz)|音の高さ（Hz）}}", "t")
save(f, "ring", "{{The vowel a with ring at 0 and 100 %|母音 a での ring 0 % と 100 % の違い}}")
