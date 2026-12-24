"""マニュアル用 SVG 図の部品。色は CSS 変数で指定し、明暗テーマに追従させる。

文字列は {{English|日本語}} と書くと、ページの言語に合わせて hooks/manual.py が片方だけ残す。
線の色: s1=金（主役） s2=青 s3=緑 s0=灰（元の信号・比較用）
"""
import html, json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def capture(scene_id):
    """capture: true の測定シーン（m- で始まる名前）の波形を {列名: 配列}, サンプルレート で返す。"""
    meta = json.load(open(os.path.join(ROOT, "tools/.cache", scene_id + ".json"), encoding="utf-8"))
    a = np.fromfile(os.path.join(ROOT, "tools/.cache", scene_id + ".f32"), dtype=np.float32)
    n = len(meta["columns"])
    a = a.reshape(-1, n)
    return {c: a[:, i] for i, c in enumerate(meta["columns"])}, meta["sampleRate"]


class Fig:
    def __init__(self, w=720, h=260):
        self.w, self.h, self.o = w, h, []

    def add(self, s):
        self.o.append(s); return self

    def text(self, x, y, s, cls="t", anchor="middle", extra=""):
        return self.add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" {extra}>{html.escape(s, False)}</text>')

    def line(self, x1, y1, x2, y2, cls="ax"):
        return self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>')

    def rect(self, x, y, w, h, cls="box", r=6):
        return self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{cls}"/>')

    def path(self, d, cls="s1"):
        return self.add(f'<path d="{d}" class="{cls}"/>')

    def arrow(self, x1, y1, x2, y2, cls="ar"):
        a = math.atan2(y2 - y1, x2 - x1); L = 7
        p = [(x2 - L * math.cos(a + s), y2 - L * math.sin(a + s)) for s in (0.45, -0.45)]
        self.line(x1, y1, x2 - 3 * math.cos(a), y2 - 3 * math.sin(a), cls)
        return self.add(f'<path d="M{x2:.1f} {y2:.1f}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}Z" class="arh"/>')

    def plot(self, x, y, w, h, **k):
        return Plot(self, x, y, w, h, **k)

    def flow(self, blocks, y=None, h=52, x0=10, gap=26, x1=None):
        """横一列のブロック図。blocks: 文字列 または (文字列, クラス)。クラス io は入出力、hi は強調。戻り値は各ブロックの (x, y, w, h)。"""
        y = self.h / 2 - h / 2 if y is None else y
        x1 = self.w - x0 if x1 is None else x1
        bw = (x1 - x0 - gap * (len(blocks) - 1)) / len(blocks); pos = []
        for i, b in enumerate(blocks):
            s, c = b if isinstance(b, tuple) else (b, "box")
            x = x0 + i * (bw + gap)
            self.rect(x, y, bw, h, {"io": "box io", "hi": "box hi"}.get(c, c))
            rows = s.split("\n")
            for j, r in enumerate(rows):
                self.text(x + bw / 2, y + h / 2 + 4.5 + (j - (len(rows) - 1) / 2) * 16, r, "t b" if j == 0 else "t sm")
            if i:
                self.arrow(x - gap + 2, y + h / 2, x - 2, y + h / 2)
            pos.append((x, y, bw, h))
        return pos

    def save(self, slug, name, title):
        """data/figures/<slug>/<name>.svg に保存。title は {{en|ja}} の代替テキスト。"""
        d = os.path.join(ROOT, "data/figures", slug); os.makedirs(d, exist_ok=True)
        s = f'<svg class="fig" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{html.escape(title)}" xmlns="http://www.w3.org/2000/svg">' + "".join(self.o) + "</svg>\n"
        open(os.path.join(d, name + ".svg"), "w", encoding="utf-8").write(s)


class Plot:
    """軸つきの描画枠。xr/yr はデータ範囲、logx=True で対数軸。"""
    def __init__(self, f, x, y, w, h, xr=(0, 1), yr=(-1, 1), logx=False, title=None, frame=True):
        self.f, self.x, self.y, self.w, self.h, self.xr, self.yr, self.logx = f, x, y, w, h, xr, yr, logx
        if frame:
            f.rect(x, y, w, h, "pl", 4)
        if title:
            f.text(x, y - 8, title, "t b", "start")

    def px(self, v):
        a, b = self.xr
        if self.logx:
            v, a, b = np.log10(v), math.log10(a), math.log10(b)
        return self.x + (np.asarray(v) - a) / (b - a) * self.w

    def py(self, v):
        a, b = self.yr
        return self.y + self.h - (np.clip(np.asarray(v, float), a, b) - a) / (b - a) * self.h

    def xticks(self, t):
        for v, s in t:
            X = float(self.px(v)); self.f.line(X, self.y, X, self.y + self.h, "gr"); self.f.text(X, self.y + self.h + 15, s, "t sm")
        return self

    def yticks(self, t):
        for v, s in t:
            Y = float(self.py(v)); self.f.line(self.x, Y, self.x + self.w, Y, "gr"); self.f.text(self.x - 6, Y + 4, s, "t sm", "end")
        return self

    def curve(self, xs, ys, cls="s1"):
        """範囲の外に出た部分は描かない。"""
        X, Y, ys = self.px(xs), self.py(ys), np.asarray(ys, float); a, b = self.yr; d, pen = "", False
        for u, v, q in zip(X, Y, ys):
            ok = a <= q <= b
            d += f"{'L' if pen else 'M'}{u:.1f} {v:.1f}" if ok else ""; pen = ok
        self.f.path(d, cls); return self

    def wave(self, ys, cls="s1", t0=0.0, t1=None, cols=None):
        """長い波形を 1px ごとの最小・最大で塗る（密な音声向け）。ys は xr 全体に等間隔で並ぶ。"""
        n = cols or int(self.w); e = np.linspace(0, len(ys), n + 1).astype(int); top, bot = [], []
        for i in range(n):
            s = ys[e[i]:max(e[i + 1], e[i] + 1)]; X = self.x + (i + .5) * self.w / n
            top.append((X, float(self.py(s.max())) - .4)); bot.append((X, float(self.py(s.min())) + .4))
        self.f.path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in top + bot[::-1]) + "Z", cls + " fill"); return self

    def label(self, x, y, s, cls="t sm", anchor="start"):
        self.f.text(float(self.px(x)), float(self.py(y)), s, cls, anchor); return self


def response(scene_id, col, incol=None, skip=0.0, n=400):
    """インパルス等の測定から周波数特性 (Hz, dB) を求める。incol 省略時は最初の入力列を基準にする。"""
    c, sr = capture(scene_id); incol = incol or next(iter(c)); k = int(skip * sr)
    N = len(c[col]) - k; fr = np.fft.rfftfreq(N, 1 / sr)
    H = np.abs(np.fft.rfft(c[col][k:])) / (np.abs(np.fft.rfft(c[incol])[:len(fr)] if k == 0 else np.fft.rfft(c[incol][k:] if c[incol][k:].any() else c[incol][:N])) + 1e-12)
    xs = np.geomspace(20, min(20000, sr / 2 - 1), n); return xs, 20 * np.log10(np.interp(xs, fr, H) + 1e-9)
