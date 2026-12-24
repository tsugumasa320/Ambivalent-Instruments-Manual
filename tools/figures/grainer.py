"""Grainer ページの図。sizedens は実際のモジュールの出力、ほかは実装と同じ計算から描く。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W = "grainer", 440


def save(f, name, title):
    """スマホでも横スクロールなしで読めるよう、幅の狭い図として保存する。"""
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


# 説明用の 6 秒の音: 強さの違う打音
SR = 4000; t = np.arange(6 * SR) / SR; tape = np.zeros(len(t))
for t0, a, h in ((.1, .8, 70), (.75, .5, 110), (1.35, 1, 60), (2.2, .6, 90), (2.8, .9, 70), (3.6, .55, 120), (4.15, 1, 65), (4.95, .65, 100), (5.45, .85, 75)):
    u = np.clip(t - t0, 0, None); tape += a * np.exp(-u / .26) * np.sin(2 * np.pi * h * u)

# グレインとは: テープから切り出して重ねる（考え方の図）
f = Fig(W, 330)
f.text(4, 14, "{{1. Always recording the last 6 seconds|1. 直前 6 秒をいつも録音}}", "t b", "start")
p = f.plot(4, 24, 432, 66, xr=(0, 6), yr=(-1.1, 1.1)).wave(tape, "s0")
f.text(4, 105, "{{6 s ago|6 秒前}}", "t sm", "start"); f.text(436, 105, "{{now|いま}}", "t sm", "end")
f.text(4, 136, "{{2. Cut out short pieces: the grains|2. 短く切り出す = グレイン（粒）}}", "t b", "start")
f.text(4, 224, "{{3. Fade each one in and out, and overlap them|3. 端をなめらかにして、重ねて鳴らす}}", "t b", "start")
f.rect(4, 234, 432, 72, "pl", 4)
cut = [(1.32, "s1"), (2.78, "s2"), (4.13, "s3"), (5.43, "s1")]; L = .55
for i, (a, c) in enumerate(cut):
    x0, x1 = float(p.px(a)), float(p.px(a + L)); w = x1 - x0; g = tape[int(a * SR):int((a + L) * SR)]
    col = {"s1": "var(--gold)", "s2": "var(--blue)", "s3": "var(--green)"}[c]
    f.add(f'<rect x="{x0:.1f}" y="24" width="{w:.1f}" height="66" fill="{col}" opacity=".28"/>')
    cx = 58 + i * 108
    q = f.plot(cx - 50, 146, 100, 50, xr=(0, 1), yr=(-1.1, 1.1)); q.wave(g, c)
    X = 10 + i * 84                                   # 重ねる段: 隣と半分ほど重なる
    q = f.plot(X, 236, 168, 68, xr=(0, 1), yr=(-1, 1), frame=False)
    v = np.sin(np.pi * np.linspace(0, 1, len(g))) ** 2; e = v[::20] * .92; u = np.linspace(0, 1, len(e))
    f.add('<g opacity=".6">'); q.wave(g / np.abs(g).max() * v * 1.9, c); f.add("</g>")
    q.curve(u, e, c).curve(u, -e, c)
f.text(4, 322, "{{time|時間}} →", "t sm", "start")
save(f, "grains", "{{Grains are cut from the recording and overlapped|録音から粒を切り出して重ねるしくみ}}")

# size と dens（測定）
f = Fig(W, 318)
for j, (d, n) in enumerate((("d0", "{{dens 5 %: few grains|dens 5 %: 粒が少ない}}"), ("d1", "{{dens 80 %: many grains|dens 80 %: 粒が多い}}"))):
    f.text(109 + j * 222, 14, n, "t b g")
    for i, (s, m) in enumerate((("s0", "{{size 5 %: short grains|size 5 %: 粒が短い}}"), ("s1", "{{size 80 %: long grains|size 80 %: 粒が長い}}"))):
        c, sr = capture(f"{S}-m-{s}{d}"); y = 50 + i * 130
        q = f.plot(4 + j * 222, y, 210, 96, xr=(0, 3), yr=(-10, 10))
        q.wave(c["out:Audio Output L"][:int(3 * sr)], "s1")
        if j == 0:
            f.text(4, y - 8, m, "t b", "start")
    x = 4 + j * 222
    f.text(x, 292, "{{0 s|0 秒}}", "t sm", "start"); f.text(x + 105, 292, "{{time|時間}} →", "t sm"); f.text(x + 210, 292, "{{3 s|3 秒}}", "t sm", "end")
save(f, "sizedens", "{{The effect of size and dens on a steady note|伸ばした音に対する size と dens の効果}}")

# 画面の拡大図（実物と同じ色と縦横の割り当て）
f = Fig(W, 334); X, Y, w, h = 4, 8, 432, 117
f.add(f'<rect x="{X}" y="{Y}" width="{w}" height="{h}" rx="4" fill="#0a0c10"/>')
pos, rnd, rp = .8, .36, .85                           # position 80 %、rand ⇄、rand ⇅（オクターブ）
VIO, BLU, WAV, LIN = "rgb(180,140,255)", "rgb(120,200,255)", "#4a86ad", "#3c78ff"
oy = lambda o: Y + h * (.5 - o / 3 * .8)
f.add(f'<rect x="{X}" y="{oy(rp):.1f}" width="{w}" height="{oy(-rp) - oy(rp):.1f}" fill="{VIO}" opacity=".26"/>')
f.add(f'<rect x="{X + (pos - rnd) * w:.1f}" y="{Y}" width="{rnd * w:.1f}" height="{h}" fill="{BLU}" opacity=".24"/>')
n = 216; e = np.linspace(0, len(tape), n + 1).astype(int); up = [tape[a:b].max() for a, b in zip(e, e[1:])]; dn = [tape[a:b].min() for a, b in zip(e, e[1:])]
pts = [(X + (i + .5) * w / n, Y + h * (.5 - .4 * v)) for i, v in enumerate(up)] + [(X + (i + .5) * w / n, Y + h * (.5 - .4 * v)) for i, v in list(enumerate(dn))[::-1]]
f.add('<path d="M' + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f'Z" fill="{WAV}"/>')
f.add(f'<rect x="{X + pos * w - 2:.1f}" y="{Y}" width="4" height="{h}" fill="{LIN}"/>')
for x, o, a in ((.47, 0, .9), (.53, .8, .8), (.6, 0, .55), (.66, -.75, .9), (.71, .8, .95), (.75, 0, .9)):
    f.add(f'<circle cx="{X + x * w:.1f}" cy="{oy(o):.1f}" r="6.5" fill="#f4e6e0" opacity="{a}"/>')
f.text(4, 141, "{{6 s ago|6 秒前}}", "t sm", "start"); f.text(436, 141, "{{now|いま}}", "t sm", "end")
rows = [(f'<rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="#0a0c10"/><path d="M10 {{m}}h3l2-5 3 10 3-8 2 3h3" fill="none" stroke="{BLU}" stroke-width="1.6"/>', "{{Waveform: the recorded sound|波形: 録音された音}}"),
        (f'<rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="#0a0c10"/><circle cx="18" cy="{{m}}" r="5" fill="#f4e6e0"/>', "{{Dots: grains playing now. Higher up = higher pitch|丸: いま鳴っている粒。上ほど高い音}}"),
        (f'<rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="#0a0c10"/><rect x="16" y="{{y}}" width="4" height="16" fill="{LIN}"/>', "{{Blue line: position|青い線: position}}"),
        (f'<rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="#0a0c10"/><rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="{BLU}" opacity=".4"/>', "{{Light blue band: how far rand ⇄ spreads grains|水色の帯: rand ⇄ で粒が散らばる範囲}}"),
        (f'<rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="#0a0c10"/><rect x="8" y="{{y}}" width="20" height="16" rx="2" fill="{VIO}" opacity=".4"/>', "{{Purple band: how far rand ⇅ spreads the pitch|紫の帯: rand ⇅ で音の高さが散らばる範囲}}")]
for i, (g, s) in enumerate(rows):
    y = 160 + i * 34
    f.add(g.replace("{y}", str(y)).replace("{m}", str(y + 8))); f.text(40, y + 13, s, "t", "start")
save(f, "screen", "{{How to read the screen|画面の読み方}}")

# quant ごとに選ばれる速さ（実装と同じ丸め。.33 は 1/3 として描く）
f = Fig(W, 372); x0, x1 = 66, 420; px = lambda r: x0 + (np.log(r) + np.log(3)) / (2 * np.log(3)) * (x1 - x0)
for r, n, m in ((1 / 3, "x1/3", ""), (.5, "x1/2", "{{1 octave down|1 オクターブ下}}"), (1, "x1", "{{original|元の高さ}}"), (2, "x2", "{{1 octave up|1 オクターブ上}}"), (3, "x3", "")):
    f.line(px(r), 40, px(r), 336, "gr"); f.text(px(r), 32, n, "t b"); f.text(px(r), 14, m, "t sm")
for i, q in enumerate((1, .75, .66, .5, 1 / 3, .25, 0)):
    y = 62 + i * 43; f.text(4, y + 5, ("1.0", ".75", ".66", "0.5", ".33", ".25", "0.0")[i], "t b", "start"); f.line(x0, y, x1, y, "gr")
    if q:
        r = sorted({round(float(v), 4) for k in np.arange(1, 3 + 1e-3, q) for v in (k, 1 / k)})
        for v in r:
            f.add(f'<circle cx="{px(v):.1f}" cy="{y}" r="{6 if q > .4 else 5}" fill="var(--{"gold" if v in (.3333, .5, 1, 2, 3) else "blue"})"/>')
    else:
        f.add(f'<rect x="{x0}" y="{y - 5}" width="{x1 - x0}" height="10" rx="5" fill="var(--blue)"/>')
f.text(4, 14, "quant", "t b g", "start")
f.text((x0 + x1) / 2, 360, "{{← lower pitch　　　higher pitch →|← 低い音　　　高い音 →}}", "t sm")
save(f, "quant", "{{Speeds available at each quant setting|quant ごとに選べる速さ}}")
