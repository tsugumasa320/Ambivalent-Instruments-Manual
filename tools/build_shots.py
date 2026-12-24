#!/usr/bin/env python3
"""マニュアル用のパネル画像・座標・測定波形を、実際のプラグインから書き出す。

data/modules/*.yml の scenes を集め、VCV Rack のスクリーンショット機能で撮影する。
  python3 tools/build_shots.py [slug | slug/シーン名 ...]      # 省略時は全モジュール

出力:
  docs/assets/shots/<slug>-<scene>.webp   パネル画像
  data/shots/<slug>-<scene>.json          つまみ・端子の座標と表示値（図の自動配置に使う）
名前が m- で始まるシーンは測定専用で、tools/.cache/ にだけ出力する。
  tools/.cache/<slug>-<scene>.f32         capture: true のシーンの波形（float32、列は json の columns）

必要なもの: macOS、VCV Rack 2、Rack SDK（RACK_DIR）、ビルド済みプラグイン、pyyaml、pillow。
普段の Rack 環境は変更しない（一時フォルダを -u に渡して起動する）。
"""
import glob, json, os, platform, shutil, subprocess, sys, tempfile
import yaml
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACK = os.environ.get("RACK_BIN", "/Applications/VCV Rack 2 Pro.app/Contents/MacOS/Rack")
SDK = os.path.expanduser(os.environ.get("RACK_DIR", "~/Rack-SDK"))
ARCH = "arm64" if platform.machine() == "arm64" else "x64"
PLUGIN = os.environ.get("AMBV_PLUGIN", os.path.expanduser(
    f"~/Library/Application Support/Rack2/plugins-mac-{ARCH}/Ambivalent-Instruments"))
CACHE = os.path.join(ROOT, "tools", ".cache")


def build_helper():
    src, out = os.path.join(ROOT, "tools/shot/shot.cpp"), os.path.join(CACHE, "shot.dylib")
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src):
        return out
    tmp = f"{out}.{os.getpid()}"
    subprocess.run(["c++", "-std=c++17", "-O2", "-w", "-fPIC", "-arch", "arm64" if ARCH == "arm64" else "x86_64",
                    "-DARCH_MAC", "-DARCH_ARM64" if ARCH == "arm64" else "-DARCH_X64",
                    f"-I{SDK}/include", f"-I{SDK}/dep/include", "-undefined", "dynamic_lookup",
                    "-shared", "-o", tmp, src], check=True)
    os.replace(tmp, out)
    return out


def main(slugs):
    os.makedirs(CACHE, exist_ok=True)
    scenes = []
    for f in sorted(glob.glob(os.path.join(ROOT, "data/modules/*.yml"))):
        slug = os.path.splitext(os.path.basename(f))[0]
        only = {s.split("/")[1] for s in slugs if s.startswith(slug + "/")}
        if slugs and slug not in slugs and not only:
            continue
        d = yaml.safe_load(open(f, encoding="utf-8"))
        for name, sc in {"default": {}, **(d.get("scenes") or {})}.items():
            if only and name not in only:
                continue
            sc = dict(sc or {})
            sc.update(id=f"{slug}-{name}", model=d["model"], measure=name.startswith("m-"))
            sc.setdefault("run", 0.02)
            scenes.append(sc)
    if not scenes:
        sys.exit("シーンがありません")
    helper = build_helper()
    with tempfile.TemporaryDirectory() as u:
        pdir = os.path.join(u, f"plugins-mac-{ARCH}")
        os.makedirs(os.path.join(pdir, "ZShot"))
        shutil.copytree(PLUGIN, os.path.join(pdir, "Ambivalent-Instruments"))
        shutil.copy(helper, os.path.join(pdir, "ZShot", "plugin.dylib"))
        json.dump({"slug": "ZShot", "name": "ZShot", "version": "2.0.0", "license": "proprietary",
                   "brand": "ZShot", "author": "local",
                   "modules": [{"slug": s["id"], "name": s["id"], "tags": []} for s in scenes]},
                  open(os.path.join(pdir, "ZShot", "plugin.json"), "w"))
        sj, out = os.path.join(u, "scenes.json"), os.path.join(u, "out")
        os.makedirs(out)
        json.dump(scenes, open(sj, "w"))
        env = dict(os.environ, SHOT_SCENES=sj, SHOT_OUT=out,
                   CFFIXED_USER_HOME=u)   # 前回の異常終了後に出る「ウインドウを復元」の確認を避ける
        try:
            subprocess.run([RACK, "-u", u, "-t", "3"], env=env, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=110 + sum(s.get("live", 0) for s in scenes))
        except subprocess.TimeoutExpired:
            print("時間切れ: シーン数か run の秒数を減らしてください")
        lp = os.path.join(u, "log.txt")
        logtext = open(lp, errors="replace").read() if os.path.exists(lp) else ""
        for line in logtext.splitlines():
            if "shot.cpp" in line and "warn" in line:
                print(line.strip())
        missing = 0
        for s in scenes:
            png = os.path.join(u, "screenshots/ZShot", s["id"] + ".png")
            js = os.path.join(out, s["id"] + ".json")
            if not (os.path.exists(png) and os.path.exists(js)):
                print("失敗:", s["id"]); missing += 1; continue
            if s["measure"]:   # 測定専用。画像は公開しない
                shutil.copy(js, os.path.join(CACHE, s["id"] + ".json"))
            else:
                Image.open(png).convert("RGB").save(os.path.join(ROOT, "docs/assets/shots", s["id"] + ".webp"), quality=88, method=6)
                shutil.copy(js, os.path.join(ROOT, "data/shots", s["id"] + ".json"))
            f32 = os.path.join(out, s["id"] + ".f32")
            if os.path.exists(f32):
                shutil.copy(f32, os.path.join(CACHE, s["id"] + ".f32"))
        if missing == len(scenes):
            print("Rack が起動できていません。画面が点いていて、ロックされていないことを確認してください。ログの末尾:")
            print("\n".join(logtext.splitlines()[-5:]))
        print(f"{len(scenes) - missing}/{len(scenes)} シーンを書き出しました")
        return missing


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
