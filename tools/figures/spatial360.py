"""Spatial 360 ページの図。turn と space は測定、place は画面の拡大図（Spatial360Widget.cpp と同じ形）。

build_shots.py のあとに必ず実行する: 古いパッチ用の隠れた端子を座標データから外す（パネルに見えないため）。spin の単位も短くする。
"""
import glob, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "spatial360", 440
for p in glob.glob(os.path.join(ROOT, "data/shots", S + "-*.json")):
    d = json.load(open(p, encoding="utf-8"))
    d["inputs"] = [i for i in d["inputs"] if "older patch" not in i["name"]]
    for q in d["params"]:   # 設定例の枠に収まる長さにする
        for k in q:
            if isinstance(q[k], str) and k.startswith("disp"):
                q[k] = q[k].replace(" turns per second", " turns/s")
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 画面の読み方
K, CX, CY, R = 10.4, 220, 112, 9.4          # 1 mm の大きさ、両耳の中央、輪の半径
f = Fig(W, 330)
f.add('<clipPath id="s360c"><rect x="8" y="8" width="424" height="258" rx="8"/></clipPath>')
f.add('<rect x="8" y="8" width="424" height="258" rx="8" fill="#0d0d0e"/><g clip-path="url(#s360c)">')
C = [((0, -5.7), (2.35, -5.7), (3.95, -4), (3.95, -1.5)), ((3.95, -1.5), (4.5, -1.6), (4.8, -.9), (4.62, 0)), ((4.62, 0), (4.45, .9), (3.95, 1.4), (3.62, 1.35)),
     ((3.62, 1.35), (3.45, 2.9), (2.7, 3.9), (2.5, 4.8)), ((2.5, 4.8), (2.3, 5.8), (2.35, 6.5), (2.9, 7.05)), ((2.9, 7.05), (3.9, 7.95), (5.7, 8.3), (7.3, 9)), ((7.3, 9), (9.5, 9.95), (10.35, 12.6), (10.9, 21))]
half = lambda s: "".join("C" + " ".join(f"{CX + s * x * K:.1f} {CY + y * K:.1f}" for x, y in c[1:]) for c in C)
top = f"M{CX} {CY - 5.7 * K:.1f}"
pos = lambda deg, r=1: (CX + r * R * K * math.sin(math.radians(deg)), CY + .4 * K - .3 * r * R * K * math.cos(math.radians(deg)))
rx, ry, oy = R * K, .3 * R * K, CY + .4 * K
f.add(f'<path d="M{CX - rx:.1f} {oy:.1f}A{rx:.1f} {ry:.1f} 0 0 1 {CX + rx:.1f} {oy:.1f}" fill="none" stroke="#737377" stroke-width="2.3"/>')
f.add(f'<path d="{top}{half(1)}H{CX}Z{top}{half(-1)}H{CX}Z" fill="#232326"/><path d="{top}{half(1)}" fill="none" stroke="#ffc54a" stroke-width="3"/>')
f.add(f'<path d="M{CX - rx:.1f} {oy:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {CX + rx:.1f} {oy:.1f}" fill="none" stroke="#ebebeb" stroke-width="2.9"/>')
bx, by = pos(52)
f.add(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="14" fill="#ffc54a"/></g>')
t = lambda x, y, s, c="#ebebeb", a="middle", z=13, w=700: f.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" style="font-size:{z}px;font-weight:{w};fill:{c}">{s}</text>')
t(CX, 30, "{{FRONT (far side of the ring)|前（輪の奥）}}"); f.add(f'<path d="M{CX} {oy + ry + 48:.1f}V{oy + ry + 12:.1f}m-6 9l6 -9l6 9" stroke="#ebebeb" stroke-width="1.6" fill="none"/>'); t(CX, oy + ry + 74, "{{BEHIND (near side)|後ろ（輪の手前）}}")
t(CX - rx - 10, oy + 5, "{{LEFT|左}}", a="end"); t(CX + rx + 10, oy + 5, "{{RIGHT|右}}", a="start")
f.add(f'<path d="M{bx + 17:.1f} {by - 15:.1f}L{bx + 40:.1f} {by - 34:.1f}M{bx + 40:.1f} {by - 34:.1f}l-9 2m9 -2l-2 9" stroke="#ffc54a" stroke-width="2" fill="none"/>')
t(bx + 34, by - 42, "{{drag|ドラッグ}}", "#ffc54a")
for y, s in ((290, "{{You see the listener from behind|人は後ろ姿。あなたが後ろから見ている形}}"), (313, "{{Gold ball: where the sound is. Lit outline: the side it comes from|金の玉: 音の場所。光る輪郭: 音が来る側}}")):
    f.text(CX, y, s, "t")
save(f, "place", "{{How to read the screen|画面の読み方}}")

# 正面から時計回りに 1 周したときの、左右の耳の音量
c, sr = capture(S + "-m-turn"); T = 8.0; n = 97
def level(x):
    o = []
    for i in range(n):
        m = i * T / (n - 1) * sr; o.append(20 * np.log10(np.sqrt((np.take(x, np.arange(int(m - .16 * sr), int(m + .16 * sr)), mode="wrap") ** 2).mean())))
    return np.array(o)
L, Rr = level(c["out:Left ear"]), level(c["out:Right ear"]); top_ = max(L.max(), Rr.max()); print("turn L/R dB:", [(k * 45, round(L[k * 12] - top_, 1), round(Rr[k * 12] - top_, 1)) for k in range(9)])
f = Fig(W, 250); p = f.plot(48, 34, 370, 160, xr=(0, 360), yr=(-20, 2))
p.xticks([(0, "{{front|前}}"), (90, "{{right|右}}"), (180, "{{behind|後ろ}}"), (270, "{{left|左}}"), (360, "{{front|前}}")])
f.text(42, 48, "{{loud|大}}", "t sm", "end"); f.text(42, 190, "{{quiet|小}}", "t sm", "end")
x = np.linspace(0, 360, n); p.curve(x, L - top_, "s2"); p.curve(x, Rr - top_, "s1")
f.line(120, 16, 142, 16, "s2"); f.text(148, 20, "{{Left ear|左耳}}", "t b", "start"); f.line(248, 16, 270, 16, "s1"); f.text(276, 20, "{{Right ear|右耳}}", "t b", "start")
f.text(233, 236, "{{Position of the sound (one clockwise turn)|音の場所（時計回りに 1 周）}}", "t")
save(f, "turn", "{{Loudness at each ear during one turn|1 周する間の、左右の耳の音量}}")

# 遠さと部屋
PK = 1.6   # 響きが見えるよう拡大する。大きい音の頭は枠で切れる
f = Fig(W, 372)
for i, (sc, a, b, cls) in enumerate([("m-near", "{{Both at 0|両方 0}}", "{{close and clear|近くて、はっきり}}", "s0"), ("m-far", "distance 60 %", "{{quieter and duller|小さく、こもる}}", "s1"),
                                     ("m-room", "room 60 %", "{{echoes follow|響きが後ろに残る}}", "s1"), ("m-farroom", "{{Both at 60 %|両方 60 %}}", "{{a far-off sound in a hall|広い場所の、遠くの音}}", "s1")]):
    c, sr = capture(f"{S}-{sc}"); y = 24 + i * 86
    f.text(6, y - 7, a, "t b", "start"); f.text(126, y - 7, b, "t sm", "start")
    p = f.plot(6, y, 428, 56, xr=(0, .8), yr=(-1, 1))
    if i == 3:
        p.xticks([(.25, "{{0.2 s|0.2 秒}}"), (.45, "{{0.4 s|0.4 秒}}"), (.65, "{{0.6 s|0.6 秒}}")])
    p.wave(np.clip(c["out:Left ear"][:int(.8 * sr)] / PK, -1, 1), cls)
save(f, "space", "{{The same short hit with distance and room|同じ短い音に distance と room をかけた比較}}")
