"""Refractor ページの図。すべて実際のモジュールの出力から描く。

200 Hz の短い音を 1 つ入れ、残響だけ（mix 100 %）を録った波形を「時間 × 音の高さ」で塗る。
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from figlib import ROOT, Fig, capture

S, W, OUT = "refractor", 440, "out:Left audio"


def save(f, name, title):
    f.save(S, name, title); p = os.path.join(ROOT, "data/figures", S, name + ".svg"); s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(s.replace('class="fig"', f'class="fig" style="min-width:0;max-width:{W * 1.25:.0f}px"', 1))


def tidy_shots():
    """旧パッチ用の隠れた端子（パネルには出ない）を座標から外し、設定例の札に収まるようモード名の説明を省く。撮り直したら必ずこのスクリプトも実行する。"""
    for p in glob.glob(os.path.join(ROOT, "data/shots", S + "-*.json")):
        d = json.load(open(p, encoding="utf-8"))
        d["inputs"] = [i for i in d["inputs"] if "from an older patch" not in i["name"]]
        for q in d["params"]:
            if q["name"] == "Mode":
                q["display"] = q["display"].split(" (")[0].lower()
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def heat(f, scene, x, y, w, h, t1=3.0, lo=100, hi=12800, cw=3.0, ch=3.0, rng=42):
    """音の高さ（縦・対数）× 時間（横）。大きい音ほど濃い。"""
    f.rect(x, y, w, h, "pl", 4)
    c, sr = capture(scene); a = c[OUT]; n = 4096; a = np.concatenate([np.zeros(n // 2), a]); win = np.hanning(n)
    nx, ny = int(w / cw), int(h / ch); fr = np.geomspace(lo, hi, ny + 1); L = np.zeros((ny, nx))
    for i in range(nx):
        k = int((.08 + (i + .5) / nx * t1) * sr); seg = a[k:k + n]
        m = np.abs(np.fft.rfft(seg * win)) / (n / 4)
        for j in range(ny):
            b0, b1 = int(fr[j] * n / sr), int(np.ceil(fr[j + 1] * n / sr)); L[j, i] = m[b0:max(b1, b0 + 1)].max()
    q = np.clip((20 * np.log10(L / .7 + 1e-9) + rng) / rng, 0, .999); q = (q * 5).astype(int)
    for v in range(1, 5):   # 濃さごとに 1 本のパスへまとめる
        d = ""
        for j in range(ny):
            i = 0
            while i < nx:
                if q[j, i] == v:
                    e = i
                    while e < nx and q[j, e] == v:
                        e += 1
                    d += f"M{x + i * cw:.0f} {y + h - (j + 1) * ch:.0f}h{(e - i) * cw:.0f}v{ch:.0f}h-{(e - i) * cw:.0f}z"; i = e
                else:
                    i += 1
        f.add(f'<path d="{d}" class="s1 fill" style="opacity:{(.18, .42, .7, 1)[v - 1]}"/>')



tidy_shots()

# 6 つのモード
f = Fig(W, 470)
modes = [("clean", "{{one note, fading|そのまま消える}}"), ("pitch", "{{climbs octave by octave|1 オクターブずつ昇る}}"),
         ("rectify", "{{fills with grit|ざらつきで埋まる}}"), ("grain", "{{climbs in a scattered way|粒になって昇る}}"),
         ("warp", "{{same note, buzzier|同じ高さのまま濁る}}"), ("ring", "{{unrelated notes, bell-like|別の高さが混じる。鐘の音}}")]
for i, (m, s) in enumerate(modes):
    x, y = 26 + (i % 2) * 210, 24 + (i // 2) * 146
    f.text(x, y - 7, m, "t b", "start"); f.text(x + (58 if m == "rectify" else 52), y - 7, s, "t sm", "start")
    heat(f, f"{S}-m-{m}", x, y, 198, 111)
for x in (26, 236):
    f.text(x, 444, "{{0 s|0 秒}}", "t sm", "start"); f.text(x + 198, 444, "{{3 s|3 秒}}", "t sm", "end")
for y in (24, 170, 316):
    f.arrow(14, y + 108, 14, y + 4)
f.text(220, 464, "{{Up = higher notes. Stronger colour = louder|上ほど高い音。色がはっきりしているほど大きい音}}", "t sm")
save(f, "modes", "{{How the reverb of one short note changes in each mode|短い音 1 つの残響が、6 つのモードでどう変わるか}}")

# shimmer と space
f = Fig(W, 330)
for i, (a, sh) in enumerate((("l", 80), ("s", 20))):
    for j, (b, sp) in enumerate((("s", 35), ("l", 70))):
        x, y = 74 + j * 186, 34 + i * 134
        heat(f, f"{S}-m-{a}{b}", x, y, 177, 111)
    f.text(66, 34 + i * 134 + 52, "shimmer", "t b", "end"); f.text(66, 34 + i * 134 + 69, f"{sh} %", "t sm", "end")
for j, sp in enumerate((35, 70)):
    f.add(f'<text x="{74 + j * 186 + 88}" y="22" class="t b" text-anchor="middle">space <tspan class="sm" style="font-weight:400">{sp} %</tspan></text>')
    f.text(74 + j * 186, 294, "{{0 s|0 秒}}", "t sm", "start"); f.text(74 + j * 186 + 177, 294, "{{3 s|3 秒}}", "t sm", "end")
f.text(255, 318, "{{Up = higher notes. Stronger colour = louder|上ほど高い音。色がはっきりしているほど大きい音}}", "t sm")
save(f, "knobs", "{{shimmer sets how much climbs, space sets how long it lasts|shimmer は昇る音の濃さ、space は残る長さ}}")
