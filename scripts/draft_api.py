#!/usr/bin/env python3
"""server70 上跑：python3 draft_api.py <WX_APPSECRET> dist/2026-12-28.json ...
只用 stdlib+requests（服务器 python3 已带 requests）。"""
import sys, json, re, pathlib, requests

APPID = "wx94be870e0e914712"
SECRET = sys.argv[1]
BASE = "https://api.weixin.qq.com"
ROOT = pathlib.Path(sys.argv[2]).resolve().parent if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parent


def token():
    r = requests.post(f"{BASE}/cgi-bin/stable_token", json={
        "grant_type": "client_credential", "appid": APPID, "secret": SECRET})
    d = r.json()
    assert d.get("access_token"), d
    return d["access_token"]


def uploadimg(tk, p):
    with open(p, "rb") as f:
        r = requests.post(f"{BASE}/cgi-bin/media/uploadimg", params={"access_token": tk},
                          files={"media": f}).json()
    assert r.get("url"), r
    return r["url"]


def add_cover(tk, p):
    with open(p, "rb") as f:
        r = requests.post(f"{BASE}/cgi-bin/material/add_material", params={"access_token": tk, "type": "image"},
                          files={"media": f}).json()
    assert r.get("media_id"), r
    return r["media_id"]


tk = token()
for spec in sys.argv[2:]:
    a = json.loads(pathlib.Path(spec).read_text(encoding="utf-8"))
    for m in set(re.findall(r"@@IMG:([^@]+)@@", a["content"])):
        a["content"] = a["content"].replace(f"@@IMG:{m}@@", uploadimg(tk, ROOT / "img" / m))
    art = {"title": a["title"], "author": a["author"], "content": a["content"],
           "thumb_media_id": add_cover(tk, ROOT / a["cover"]),
           "content_source_url": a["url"], "need_open_comment": 1}
    body = json.dumps({"articles": [art]}, ensure_ascii=False).encode("utf-8")
    r = requests.post(f"{BASE}/cgi-bin/draft/add", params={"access_token": tk},
                      data=body, headers={"Content-Type": "application/json; charset=utf-8"}).json()
    print(spec, "->", r)
