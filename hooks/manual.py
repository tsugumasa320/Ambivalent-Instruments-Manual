"""マニュアル専用の MkDocs フック。data/ の定義から、パネル図・接続図・設定例を各ページに描く。

本文で使える記法（行頭に単独で書く）:
  !panel                  記号つきパネル図（つまみ=英字、端子=数字）
  !patch 名前             接続図（data/modules/<slug>.yml の patches）
  !shot 名前              設定例のパネル（既定値から動かしたつまみに金の輪）
  !settings 名前          その設定例で動かしたつまみと値の一覧
  !fig 名前               data/figures/<slug>/<名前>.svg を埋め込む
  !gallery                全モジュールの一覧（トップページ用）
  ((A)) ((1))             本文中の記号。パネル図と連動して光る
SVG 内の {{English|日本語}} はページの言語に合わせて片方だけ残す。
"""
import hashlib, html, json, logging, math, os, re
import yaml
from mkdocs.exceptions import PluginError
from mkdocs.utils import get_relative_url

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log = logging.getLogger("mkdocs.hooks.manual")
H = 380.0
COL = {"audio": "#e0a34a", "cv": "#5b9bd5", "gate": "#69b578"}
_cache = {}


def module(slug):
    p = os.path.join(ROOT, "data/modules", slug + ".yml")
    return yaml.safe_load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def shot(slug, scene="default"):
    p = os.path.join(ROOT, "data/shots", f"{slug}-{scene}.json")
    if not os.path.exists(p):
        raise PluginError(f"シーン {slug}-{scene} がありません。tools/build_shots.py {slug} を実行してください")
    return json.load(open(p, encoding="utf-8"))


def pick(s, ja):
    return re.sub(r"\{\{([^|{}]*)\|([^{}]*)\}\}", lambda m: m[2] if ja else m[1], s)


def tr(d, ja):
    if isinstance(d, dict):
        return d.get("ja" if ja else "en") or d.get("en")
    return d


class Ctx:
    def __init__(self, page, slug, ja):
        self.page, self.slug, self.ja, self.m = page, slug, ja, module(slug) if slug else yaml.safe_load(open(os.path.join(ROOT, "data/guide.yml"), encoding="utf-8"))

    def url(self, p):
        return get_relative_url(p, self.page.url)

    def shot_url(self, slug, scene):
        # 画像を差し替えたら URL も変わるようにする（同じ URL だとブラウザーに古い画像が残る）
        p = f"assets/shots/{slug}-{scene}.webp"
        with open(os.path.join(ROOT, "docs", p), "rb") as f:
            return self.url(p) + "?v=" + hashlib.sha1(f.read()).hexdigest()[:8]

    def img(self, slug, scene, x=0.0, y=0.0):
        s = shot(slug, scene)
        return f'<image href="{self.shot_url(slug, scene)}" x="{x:.1f}" y="{y:.1f}" width="{s["width"]}" height="380"/>'


def find(items, name, what):
    for i in items:
        if i["name"] == name or str(i["id"]) == str(name):
            return i
    raise PluginError(f"{what} '{name}' がありません。候補: {[i['name'] for i in items]}")


def pname(m, p):
    """パネルに印刷された名前（labels で指定）。なければ Rack 上の名前。"""
    return (m.get("labels") or {}).get(p["name"], p["name"])


def panel(c):
    s, m = shot(c.slug), c.m
    W, M = s["width"], 36.0
    everything = {"params": s["params"], "lights": s["lights"]}
    calls = []
    for key, d in m["controls"].items():
        t = [find(s["params"], n, "つまみ") for n in d.get("params", [])]
        t += [dict(x=a[0], y=a[1], w=a[2] if len(a) > 2 else 10, h=a[3] if len(a) > 3 else 10) for a in d.get("at", [])]
        t.sort(key=lambda q: (q["x"], q["y"]))
        cx, cy = sum(q["x"] for q in t) / len(t), sum(q["y"] for q in t) / len(t)
        side = d.get("side") or ("left" if cx < W / 2 - 1 else "right" if cx > W / 2 + 1 else None)
        calls.append(dict(key=key, t=t, cy=cy, side=side))
    for q in calls:   # 中央のものは少ない側へ
        if not q["side"]:
            q["side"] = min(("right", "left"), key=lambda z: sum(1 for r in calls if r["side"] == z and abs(r["cy"] - q["cy"]) < 25) * 10 + sum(1 for r in calls if r["side"] == z))
    o = []
    for side in ("left", "right"):
        L = sorted((q for q in calls if q["side"] == side), key=lambda q: q["cy"])
        gap = 21.0
        ys = [q["cy"] for q in L]
        for _ in range(200):
            for i in range(len(ys) - 1):
                d = gap - (ys[i + 1] - ys[i])
                if d > 0:
                    ys[i] -= d / 2; ys[i + 1] += d / 2
            if ys:
                ys = [min(max(y, 10 + i * gap), H - 10 - (len(ys) - 1 - i) * gap) for i, y in enumerate(ys)]
        bx = -M + 11 if side == "left" else W + M - 11
        sg = 1 if side == "left" else -1
        for q, y in zip(L, ys):
            t, g = q["t"], []
            ex = -4 if side == "left" else W + 4
            xs, yy = [r["x"] for r in t], [r["y"] for r in t]
            if len(t) > 2 and max(yy) - min(yy) > max(xs) - min(xs):   # 縦に並ぶ組は括弧でまとめる
                g.append(f'<path class="ld" d="M{bx + sg * 9:.1f} {y:.1f}H{ex - sg * 4:.1f}M{ex:.1f} {min(yy):.1f}H{ex - sg * 4:.1f}V{max(yy):.1f}H{ex:.1f}"/>')
            else:
                near = sorted(t, key=lambda r: r["x"] * sg)
                a = near[0]; r = min(a["w"], a["h"]) / 2; px = a["x"] - sg * (a["w"] / 2 if a["w"] > a["h"] * 1.6 else r)
                g.append(f'<path class="ld" d="M{bx + sg * 9:.1f} {y:.1f}H{ex - sg * 2:.1f}L{px:.1f} {a["y"]:.1f}"/><circle class="dt" cx="{px:.1f}" cy="{a["y"]:.1f}" r="2.1"/>')
                for r2 in near[1:]:
                    g.append(f'<circle class="dt" cx="{r2["x"] - sg * min(r2["w"], r2["h"]) / 2:.1f}" cy="{r2["y"]:.1f}" r="2.1"/>')
            for r2 in t:
                R = max(4, min(r2["w"], r2["h"]) / 2 + 2)
                g.append(f'<rect class="hl" x="{r2["x"] - r2["w"] / 2 - 2:.1f}" y="{r2["y"] - r2["h"] / 2 - 2:.1f}" width="{r2["w"] + 4:.1f}" height="{r2["h"] + 4:.1f}" rx="{R:.1f}"/>')
            o.append(f'<g class="mk" data-k="{q["key"]}">{"".join(g)}<circle class="bg" cx="{bx:.1f}" cy="{y:.1f}" r="9.2"/><text x="{bx:.1f}" y="{y + 3.9:.1f}">{q["key"]}</text></g>')
    for key, d in (m.get("jacks") or {}).items():
        for kind in ("in", "out"):
            for n in d.get(kind, []):
                j = find(s["inputs" if kind == "in" else "outputs"], n, "端子")
                o.append(f'<g class="mk jk" data-k="{key}"><circle class="hl" cx="{j["x"]:.1f}" cy="{j["y"]:.1f}" r="13.5"/><circle class="bg" cx="{j["x"]:.1f}" cy="{j["y"]:.1f}" r="7.4"/><text x="{j["x"]:.1f}" y="{j["y"] + 3.4:.1f}">{key}</text></g>')
    covered = {n for d in m["controls"].values() for n in d.get("params", [])}
    for p in s["params"]:
        if p["name"] not in covered and str(p["id"]) not in {str(x) for x in covered}:
            log.warning("%s: つまみ '%s' に記号がありません", c.slug, p["name"])
    for k, w in (("inputs", "in"), ("outputs", "out")):
        cov = {str(n) for d in (m.get("jacks") or {}).values() for n in d.get(w, [])}
        for p in s[k]:
            if p["name"] not in cov and str(p["id"]) not in cov:
                log.warning("%s: 端子 '%s' (%s) に番号がありません", c.slug, p["name"], w)
    tw = W + 2 * M
    alt = f'{m["name"]} ' + ("のパネル図" if c.ja else "panel")
    return f'<div class="panelw"><svg class="panel" style="--w:{tw * 1.62:.0f}px" viewBox="{-M} -4 {tw} 388" role="img" aria-label="{html.escape(alt)}">{c.img(c.slug, "default")}{"".join(o)}</svg></div>'


def changed(slug, scene):
    d0 = {p["id"]: p for p in shot(slug)["params"]}
    out = []
    for p in shot(slug, scene)["params"]:
        if "value" in p and abs(p["value"] - d0[p["id"]]["value"]) > 1e-5:
            out.append(p)
    return out


def rings(slug, scene, x0=0.0):
    """既定値から動かしたつまみを囲む金の輪。"""
    o = []
    for p in changed(slug, scene) if scene != "default" else []:
        p = dict(p, x=p["x"] + x0)
        if p["w"] > 1.8 * p["h"] or p["h"] > 1.8 * p["w"]:
            if p["w"] > p["h"]:   # 横スライダーは枠が下の文字に重ならない高さにする
                p["h"] = min(p["h"], 8)
            o.append(f'<rect class="ring" x="{p["x"] - p["w"] / 2 - 2:.1f}" y="{p["y"] - p["h"] / 2 - 2:.1f}" width="{p["w"] + 4:.1f}" height="{p["h"] + 4:.1f}" rx="5"/>')
        else:
            o.append(f'<circle class="ring" cx="{p["x"]:.1f}" cy="{p["y"]:.1f}" r="{max(p["w"], p["h"]) / 2 + 2:.1f}"/>')
    return "".join(o)


def shot_fig(c, scene):
    W = shot(c.slug, scene)["width"]
    return f'<div class="shotw"><svg class="shot" style="--w:{W * 1.05:.0f}px" viewBox="0 0 {W} 380" role="img" aria-label="{html.escape(c.m["name"])}: {scene}">{c.img(c.slug, scene)}{rings(c.slug, scene)}</svg></div>'


def settings(c, scene):
    sc = (c.m.get("scenes") or {}).get(scene) or {}
    items = [(pname(c.m, p), p["display"].strip()) for p in changed(c.slug, scene)]
    items += [(k, tr(v, c.ja)) for k, v in (sc.get("also") or {}).items()]
    if not items:
        return f'<p class="set"><span class="chip">{"すべて初期値" if c.ja else "All defaults"}</span></p>'
    return '<p class="set">' + "".join(f'<span class="chip"><b>{html.escape(str(k))}</b> {html.escape(str(v))}</span>' for k, v in items) + "</p>"


def patch(c, name):
    d = (c.m.get("patches") or {}).get(name)
    if not d:
        raise PluginError(f"{c.slug}: 接続図 '{name}' がありません")
    GAP, EW, x, pos, body = 60.0, 104.0, 4.0, {}, []
    for col in d["columns"]:
        col = col if isinstance(col, list) else [col]
        if "slug" in col[0]:
            b = col[0]; sc = b.get("scene", "default"); s = shot(b["slug"], sc)
            body.append(c.img(b["slug"], sc, x, 0) + rings(b["slug"], sc, x)); pos[b["id"]] = ("m", x, 0, s)
            adj = b.get("adjacent"); x += s["width"] + (0 if adj else GAP)
        else:
            hs = [30 + 22 * max(1, len(b.get("ports", [""]))) for b in col]
            tot = sum(hs) + 26 * (len(col) - 1); y = float(d.get("y", 190)) - tot / 2
            for b, hh in zip(col, hs):
                body.append(f'<rect class="ext" x="{x:.1f}" y="{y:.1f}" width="{EW}" height="{hh}" rx="8"/><text class="extt" x="{x + EW / 2:.1f}" y="{y + 19:.1f}">{html.escape(tr(b["label"], c.ja))}</text>')
                pos[b["id"]] = ("e", x, y, b); y += hh + 26
            x += EW + GAP
    W = x - GAP + 4
    cab = []

    def pt(ref, other_x):
        i, _, port = ref.partition(".")
        if i not in pos:
            raise PluginError(f"{c.slug}/{name}: '{i}' がありません")
        k, X, Y, o = pos[i]
        if k == "m":
            kind, _, n = port.partition(".")
            j = find(o["inputs" if kind == "in" else "outputs"], n, "端子"); return X + j["x"], Y + j["y"], True
        ports = o.get("ports", [""]); n = ports.index(port) if port in ports else 0
        return (X + EW - 14 if other_x > X else X + 14), Y + 38 + 22 * n, False

    def rough(ref):
        return pos[ref.partition(".")[0]][1]
    ends = []
    for a, b, *k in d["cables"]:
        kind = k[0] if k else "audio"; col = COL[kind]
        for r in (a, b):
            if r.partition(".")[0] not in pos:
                raise PluginError(f"{c.slug}/{name}: '{r}' がありません")
        x1, y1, m1 = pt(a, rough(b)); x2, y2, m2 = pt(b, rough(a))
        sag = min(70, 18 + 0.16 * math.hypot(x2 - x1, y2 - y1)); low = 418.0
        c1, c2 = min(low, y1 + sag), min(low, y2 + sag); dx = (x2 - x1) * 0.3
        cab.append(f'<path class="cab0" d="M{x1:.1f} {y1:.1f}C{x1 + dx:.1f} {c1:.1f} {x2 - dx:.1f} {c2:.1f} {x2:.1f} {y2:.1f}"/><path class="cab" stroke="{col}" d="M{x1:.1f} {y1:.1f}C{x1 + dx:.1f} {c1:.1f} {x2 - dx:.1f} {c2:.1f} {x2:.1f} {y2:.1f}"/>')
        for X, Y, mm, ref in ((x1, y1, m1, a), (x2, y2, m2, b)):
            ends.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="6" fill="{col}" class="plug"/>')
            port = ref.partition(".")[2]
            if not mm and port:
                e = pos[ref.partition(".")[0]]; right = X > e[1] + EW / 2
                ends.append(f'<text class="extp" x="{X + (-11 if right else 11):.1f}" y="{Y + 4:.1f}" text-anchor="{"end" if right else "start"}">{html.escape(port)}</text>')
    kinds = [k for k in ("audio", "cv", "gate") if any((r[2] if len(r) > 2 else "audio") == k for r in d["cables"])]
    names = {"audio": ("Audio", "オーディオ"), "cv": ("CV", "CV"), "gate": ("Gate / clock", "ゲート・クロック")}
    leg = "".join(f'<span><i style="background:{COL[k]}"></i>{names[k][c.ja]}</span>' for k in kinds)
    return f'<figure class="patch"><svg style="--w:{W * 1.12:.0f}px" viewBox="0 -4 {W:.1f} 400" role="img" aria-label="{"接続図" if c.ja else "Patch diagram"}">{"".join(body)}{"".join(cab)}{"".join(ends)}</svg><figcaption>{leg}</figcaption></figure>'


def fig(c, name):
    p = os.path.join(ROOT, "data/figures", c.slug or "guide", name + ".svg")
    if not os.path.exists(p):
        raise PluginError(f"図 {p} がありません")
    svg = pick(open(p, encoding="utf-8").read().strip(), c.ja)
    w = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)', svg)
    return f'<div class="figw" style="--w:{float(w[1]) if w else 680:.0f}px">{svg}</div>'


def gallery(c):
    groups = yaml.safe_load(open(os.path.join(ROOT, "data/gallery.yml"), encoding="utf-8"))
    o = []
    for g in groups:
        o.append(f'<h2 id="{g["id"]}">{html.escape(tr(g["title"], c.ja))}</h2><div class="gal">')
        for slug in g["modules"]:
            if not module(slug):
                log.warning("data/modules/%s.yml がありません", slug); continue
            m, s = module(slug), shot(slug)
            href = c.url(f'{"ja/" if c.ja else ""}{slug}/')
            o.append(f'<a class="card" href="{href}"><span class="th"><img loading="lazy" src="{c.shot_url(slug, "default")}" alt="" width="{s["width"]:.0f}" height="380"></span><span class="tx"><b>{html.escape(m["name"])}</b><span>{html.escape(tr(m["tagline"], c.ja))}</span></span></a>')
        o.append("</div>")
    return "".join(o)


def on_page_markdown(md, page, config, files, **_):
    src = page.file.src_uri
    ja = src.endswith(".ja.md") or page.url.startswith("ja/")
    slug = src.split("/")[0] if "/" in src else None
    only = os.environ.get("MANUAL_ONLY")   # 執筆中の確認用: 指定したモジュール以外は空ページにして素早くビルドする
    if only and (slug or src.split(".")[0]) not in only.split(","):
        return ""
    if slug and not os.path.exists(os.path.join(ROOT, "data/modules", slug + ".yml")):
        slug = None
    c = Ctx(page, slug, ja)
    used = set()

    def direct(m):
        ind, cmd, arg = m[1], m[2], (m[3] or "").strip()
        out = {"panel": lambda: panel(c), "patch": lambda: patch(c, arg), "shot": lambda: shot_fig(c, arg or "default"),
               "settings": lambda: settings(c, arg), "fig": lambda: fig(c, arg), "gallery": lambda: gallery(c)}[cmd]()
        used.add(cmd)
        return ind + out
    md = re.sub(r"(?m)^([ \t]*)!(panel|patch|shot|settings|fig|gallery)(?:[ \t]+([\w-]+))?[ \t]*$", direct, md)
    keys = set(re.findall(r"\(\(([A-Z]\d?|\d{1,2})\)\)", md))
    md = re.sub(r"\(\(([A-Z]\d?|\d{1,2})\)\)", lambda m: f'<span class="k{" n" if m[1][0].isdigit() else ""}" data-k="{m[1]}">{m[1]}</span>', md)
    md = re.sub(r"(?<=[\d∞]) (?=(?:%|°|ms|s|Hz|kHz|dB|V|HP|BPM|秒|分|時|半音|音|オクターブ|チャンネル|つ|個|本|組|回|倍|段|列|行|点|種類|番|拍|小節|ステップ|声|枚|か所)(?![A-Za-z]))", "\u00a0", md)   # 数値と単位の間で改行しない
    md = re.sub(r"\b(in|out) (?=[LR12]\b)", "\\1\u00a0", md)   # 端子名の途中で改行しない
    terms = yaml.safe_load(open(os.path.join(ROOT, "data/glossary.yml"), encoding="utf-8"))["ja" if ja else "en"]
    if src.split(".")[0] not in ("index", "changelog", "guide"):
        md += "\n\n" + "\n".join(f"*[{k}]: {v}" for k, v in terms.items()) + "\n"
    if "panel" in used:
        want = set(map(str, c.m["controls"])) | set(map(str, c.m.get("jacks") or {}))
        for k in sorted(want - keys):
            log.warning("%s: 記号 %s の説明が本文にありません", src, k)
        for k in sorted(keys - want):
            log.warning("%s: 記号 %s がパネル図にありません", src, k)
    return md


def on_page_content(content, **_):
    """o'clock の clock は「時計の針の位置」なので、用語集のクロックの注釈を外す。見出しの注釈も外す。"""
    content = re.sub(r"<h[1-3].*?</h[1-3]>", lambda m: re.sub(r"</?abbr[^>]*>", "", m[0]), content, flags=re.S)
    return re.sub(r"(o(?:'|’|&#39;|&rsquo;)|o&#x27;)<abbr[^>]*>(clock)</abbr>", r"\1\2", content)


def on_post_build(config, **_):
    """旧 URL（<slug>/manual/ と <slug>/manual_jp/）から新しいページへ転送する。"""
    for f in os.listdir(os.path.join(ROOT, "data/modules")):
        slug = f[:-4]
        if not os.path.exists(os.path.join(config["site_dir"], slug, "index.html")): continue  # 公開しないモジュール
        for old, new in (("manual", "../"), ("manual_jp", f"../../ja/{slug}/")):
            d = os.path.join(config["site_dir"], slug, old); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
                f'<!doctype html><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0;url={new}"><a href="{new}">{new}</a>\n')
