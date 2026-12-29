#!/usr/bin/env python3
"""本地跑：articles/<date>/<slug>/article.md -> dist/<date>-<slug>.json + dist/img/*.png
微信标题限 32 字：超了在 32 内最靠后的标点处截断（发布前人工核对标题）。"""
import json, pathlib, shutil, subprocess, markdown
ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
(DIST / "img").mkdir(parents=True, exist_ok=True)

def short_title(t):
    if len(t) <= 32:
        return t
    cut = t[:32]
    m = max(cut.rfind(p) for p in "：，、；")
    return (cut[:m] if m > 10 else cut) + "……"

for path in sorted((ROOT / "articles").rglob("article.md")):
    date, slug = path.parent.parent.name, path.parent.name
    key = f"{date}-{slug}"
    md = path.read_text(encoding="utf-8")
    html = markdown.markdown(md, extensions=["tables"])
    cover = None
    for img in sorted((path.parent / "images").glob("*")):
        if img.suffix == ".svg":  # 微信只收 jpg/png
            png = DIST / "img" / f"{key}-{img.stem}.png"
            subprocess.run(["rsvg-convert", "-w", "1200", "-o", str(png), str(img)], check=True)
            html = html.replace(f"images/{img.name}", f"@@IMG:{png.name}@@")
            cover = f"img/{png.name}"
        else:
            shutil.copy(img, DIST / "img" / f"{key}-{img.name}")
            html = html.replace(f"images/{img.name}", f"@@IMG:{key}-{img.name}@@")
            cover = f"img/{key}-{img.name}"
    (DIST / f"{key}.json").write_text(json.dumps({
        "title": short_title(md.splitlines()[0].lstrip("# ").strip()),
        "author": "何易",
        "content": html,
        "cover": cover,
        "url": f"https://github.com/hyesky/ai-frontier-analysis/blob/main/articles/{date}/{slug}/article.md",
    }, ensure_ascii=False), encoding="utf-8")
    print(key, len(html), cover)
