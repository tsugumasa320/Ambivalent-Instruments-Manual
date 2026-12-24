"""Forbidden Boids ページの図。flock と hold は測定、screen は画面の拡大図（鳥の位置は Rack の一覧に出る見本と同じ）。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "forbidden-boids", 440


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 画面の見方。鳥の位置（mm）と向き（ラジアン）
BIRDS = [(29.03, 5.47, -0.48), (30.29, 7.18, -0.41), (16.18, 12.1, -0.15), (48.18, 8.25, 0.15), (12.96, 16.53, -0.1), (40.48, 6.8, -0.23), (8.46, 14.71, 0.17),
         (17.46, 15.13, -0.15), (31.38, 11.17, -0.56), (34.48, 11.12, -0.44), (40.44, 5.45, -0.25), (58.04, 10.05, 0.56), (43.35, 6.95, -0.11), (22.95, 15.73, -0.15),
         (28.57, 13.77, -0.35), (55.29, 8.61, 0.36), (10.76, 13.53, -0.049), (46.32, 7.96, 0.086), (14.3, 18.62, 0.1), (29.18, 11.94, -0.33), (51.64, 7.04, 0.3),
         (51.45, 8.92, 0.19), (25.74, 17.75, -0.37), (37.18, 8.44, -0.16), (24.77, 6.29, -0.32), (30.84, 5.69, -0.47), (18.07, 18.14, 0.058), (53.84, 10.75, 0.18),
         (12.72, 14.37, 0.29), (20.38, 16.29, -0.26), (48.63, 6.22, 0.09), (44.51, 8.25, -0.018), (36.59, 10.63, -0.43), (21.21, 13.53, -0.28), (16.15, 13.38, -0.022),
         (13.56, 12.77, 0.14), (36.26, 5.35, -0.28), (7.23, 12.77, 0.11), (43.88, 5.39, -0.2), (35.17, 8.5, -0.54), (24.95, 10.72, -0.55), (50.4, 5.88, 0.34),
         (26.59, 9.32, -0.41), (10.12, 16.09, 0.077), (19, 13.23, -0.27), (23.16, 14.23, -0.36), (24.1, 12.53, -0.41), (30.12, 13.19, -0.58), (38.63, 5.81, -0.23),
         (36.05, 7.01, -0.14), (49.52, 7.43, 0.23), (41.42, 9.27, -0.42), (20.96, 12.13, -0.16), (33.07, 6.34, -0.47), (10.78, 11.86, 0.22), (30.89, 9.57, -0.45),
         (20.37, 20.46, -0.37), (16.16, 18.7, 0.027), (30.95, 4.42, -0.35), (41.12, 10.92, -0.4), (22.52, 10.05, -0.21), (53.41, 8.79, 0.47), (33.32, 3.93, -0.22),
         (55.23, 9.87, 0.44), (38.48, 3.45, -0.25), (38.92, 8.89, -0.32), (22.29, 8.47, -0.43), (27.76, 10.57, -0.41), (43.79, 11.68, -0.28), (33.09, 9.6, -0.41),
         (18.58, 16.35, -0.002), (45.85, 6.11, 0.15), (16.53, 16.25, -0.12), (46.87, 10.94, 0.036), (26.93, 7.17, -0.24), (41.81, 4.65, -0.084), (20.65, 18.23, -0.28),
         (28.56, 15.81, -0.4), (32.86, 7.92, -0.25), (39.33, 10.17, -0.016), (25.81, 12.23, -0.23), (45.46, 4.79, 0.079), (14.57, 13.92, -0.17), (26.99, 15.07, -0.45),
         (51.14, 10.17, 0.007), (38.93, 11.71, -0.27), (22.82, 17.94, -0.31), (19.53, 8.44, -0.34), (47.8, 4.71, 0.23), (26.23, 13.58, -0.4), (32.47, 15.22, -0.44),
         (42.14, 7.92, -0.16), (45.93, 9.53, -0.12), (24.71, 15.79, -0.2), (22.52, 11.35, -0.36), (29.59, 8.37, -0.41), (10.29, 14.77, 0.007), (43.85, 3.44, -0.092),
         (24.18, 18.72, -0.42), (16.41, 9.9, -0.22), (48.63, 9.49, -0.015), (34.14, 13.55, -0.33), (35.23, 12.39, -0.38), (18.28, 10.96, -0.23)]
K, Y0 = 6.55, 8
f = Fig(W, 372)
f.add(f'<rect x="9" y="{Y0}" width="{64.4 * K:.1f}" height="{35.5 * K:.1f}" rx="8" fill="#0d0d0e"/>')
bars = np.zeros(128)
for x, y, a in BIRDS:
    i = np.arange(128); bars = np.maximum(bars, (1 - y / 35.5) * np.exp(-(i - x / 64.4 * 128) ** 2 / 1.21))
G = Y0 + 32.7 * K
f.add('<path fill="#d9a546" d="' + "".join(f"M{9 + (i + .5) * 64.4 * K / 128 - 1.1:.1f} {G:.1f}v{-max(1.5, b * 10.3 * K):.1f}h2.2V{G:.1f}Z" for i, b in enumerate(bars)) + '"/>')
f.add('<defs><path id="fbb" d="M1.1 0Q.55-.28.25-.3Q-.1-1.3-.75-1.7Q-.45-.8-.4-.26L-1.25-.42L-1 0L-1.25.42L-.4.26Q-.45.8-.75 1.7Q-.1 1.3.25.3Q.55.28 1.1 0Z"/></defs><g fill="#ebebeb">')
f.add("".join(f'<use href="#fbb" transform="translate({9 + x * K:.1f} {Y0 + y * K:.1f})rotate({math.degrees(a):.0f})scale(5.6)"/>' for x, y, a in BIRDS) + "</g>")
rx, ry = 9 + 35 * K, Y0 + 11.34 * K
f.add(f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="14" fill="none" stroke="#ffd350" stroke-width="3.2"/><circle cx="{rx:.1f}" cy="{ry:.1f}" r="3.8" fill="#ffd350"/>')
t = lambda x, y, s, a="middle", c="#ebebeb": f.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" style="font-size:12.5px;font-weight:700;fill:{c}">{s}</text>')
t(20, 28, "{{↑ louder|↑ 大きい音}}", "start"); t(20, Y0 + 24.2 * K - 4, "{{↓ quieter|↓ 小さい音}}", "start")
f.text(10, 258, "{{◀ low sounds|◀ 低い音}}", "t b", "start"); f.text(431, 258, "{{high sounds ▶|高い音 ▶}}", "t b", "end")
f.add('<circle cx="24" cy="283" r="7.5" fill="none" stroke-width="2.6" class="s1"/>')
f.text(44, 287, "{{Ring: the flock gathers here. Drag it|金の輪: 群れが集まる場所。ドラッグで動く}}", "t", "start")
f.add('<use href="#fbb" class="s0 fill" transform="translate(24 313)scale(6.5)"/>')
f.text(44, 317, "{{Birds: only the pitches under them sound|鳥: 真下にある音だけが鳴る}}", "t", "start")
f.path("M17 352v-9h3v9ZM22.500 352v-15h3v15ZM28 352v-6h3v6Z", "s1 fill")
f.text(44, 349, "{{Bars: what you hear right now|柱: いま聞こえている音}}", "t", "start")
save(f, "screen", "{{How to read the screen|画面の読み方}}")

LO, HI = 40, 12000
def bands(x, sr, n):
    """低い音から高い音までを n 個に分けた大きさ（dB、ピンクノイズが平らになる）"""
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; fr = np.fft.rfftfreq(len(x), 1 / sr); e = np.geomspace(LO, HI, n + 1)
    return np.array([10 * np.log10(X[(fr >= a) & (fr < b)].sum() + 1e-9) if ((fr >= a) & (fr < b)).any() else -90 for a, b in zip(e, e[1:])])
FT = [(100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")]

# flock を変えたときに聞こえる音の範囲
f = Fig(W, 338)
for i, (sc, v, d) in enumerate([("m-tight", "flock 0 %", "{{birds bunch up: a breathy whistle|群れが固まる: かすれた口笛のような音}}"), ("m-mid", "flock 40 %", "{{the default: a broad, moving rush|初期値: 幅のある、動く音}}"),
                                ("m-wide", "flock 100 %", "{{birds everywhere: like wind|空いっぱいに散る: 風のような音}}")]):
    c, sr = capture(f"{S}-{sc}"); x = c["out:Left"][:int(2 * sr)] + c["out:Right"][:int(2 * sr)]; b = bands(x, sr, 72); b = np.maximum(b - b.max(), -36) + 36
    y = 24 + i * 100; f.text(20, y - 8, v, "t b", "start"); f.text(120, y - 8, d, "t sm", "start")
    p = f.plot(20, y, 400, 66, xr=(LO, HI), yr=(0, 38), logx=True)
    p.xticks(FT if i == 2 else [(q, "") for q, _ in FT])
    f.path("".join(f"M{20 + 400 * k / 72 + .6:.1f} {y + 66}V{float(p.py(q)):.1f}h{400 / 72 - 1.2:.1f}V{y + 66}Z" for k, q in enumerate(b) if q > .5), "s1 fill")
f.text(20, 330, "{{◀ low|◀ 低い音}}", "t sm", "start"); f.text(420, 330, "{{high ▶|高い音 ▶}}", "t sm", "end")
save(f, "flock", "{{Pitches you hear as flock is turned up|flock を回したときに聞こえる音の範囲}}")

# where を動かしたとき、hold で音が残る様子
f = Fig(W, 372); N, M, step = 66, 44, 8.5 / 66
for i, (sc, a, b) in enumerate([("m-move", "{{hold off|hold 消灯}}", "{{only where the flock is now|いま群れがいる所の音だけ}}"), ("m-hold", "{{hold on|hold 点灯}}", "{{every pitch it passed keeps sounding|通った所の音が残って重なる}}")]):
    c, sr = capture(f"{S}-{sc}"); x = c["out:Left"] + c["out:Right"]; g = np.array([bands(x[int(k * step * sr):int((k * step + .16) * sr)], sr, M) for k in range(N)])
    y = 24 + i * 172; f.text(40, y - 8, a, "t b", "start"); f.text(118, y - 8, b, "t sm", "start"); f.rect(40, y, 390, 128, "pl", 4)
    g = g - np.percentile(g, 99.5)
    for lo, op in ((-26, .3), (-17, .6), (-9, 1)):
        hi = {-26: -17, -17: -9, -9: 99}[lo]
        d = "".join(f"M{40 + k * 390 / N:.1f} {y + 128 - (m + 1) * 128 / M:.1f}h{390 / N + .15:.2f}v{128 / M + .15:.2f}h{-390 / N - .15:.2f}Z" for k in range(N) for m in range(M) if lo <= g[k, m] < hi)
        f.add(f'<path d="{d}" class="s1 fill" style="opacity:{op}"/>')
    f.text(34, y + 14, "{{high|高い}}", "t sm", "end"); f.text(34, y + 124, "{{low|低い}}", "t sm", "end")
f.text(235, 342, "{{time →|時間 →}}", "t sm")
f.text(235, 364, "{{where turned slowly up. Stronger gold = louder|where をゆっくり右へ。はっきりした金色ほど大きい音}}", "t")
save(f, "hold", "{{What hold does while where is turned up|where を上げていくときの hold の働き}}")
