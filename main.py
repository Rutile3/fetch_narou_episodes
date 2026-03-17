import json
import re
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

N_CODE = "n9736dt"
PARAGRAPH_BREAKS = 2  # 1 or 2
PARAGRAPH_SEP = "\n" * PARAGRAPH_BREAKS

BASE = f"https://ncode.syosetu.com/{N_CODE}"
OUT_DIR = Path("downloads") / N_CODE
OUT_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (compatible; NarouTextFetcher/1.0; +local script)"
})

def get_total_episodes(ncode: str) -> int:
    url = "https://api.syosetu.com/novelapi/api/"
    params = {
        "out": "json",
        "of": "ga",
        "ncode": ncode,
    }
    r = session.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    # 先頭は allcount、2件目以降が作品
    if len(data) < 2:
        raise RuntimeError(f"API result invalid: {data}")
    return int(data[1]["general_all_no"])

def normalize_filename(name: str) -> str:
    # Windowsでも扱いやすいように危ない文字を置換
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip()

def extract_paragraph_text(p):
    # ルビの読み仮名は不要なので除去
    for tag in p.select("rt, rp"):
        tag.decompose()

    # 段落内は改行を入れず、そのまま連結
    return p.get_text("", strip=False)

def extract_title_and_body(html: str):
    soup = BeautifulSoup(html, "html.parser")

    # タイトル候補
    title = None
    for sel in ["#novel_subtitle", ".p-novel__title", "h1"]:
        node = soup.select_one(sel)
        if node and node.get_text(strip=True):
            title = node.get_text(strip=True)
            break

    # 本文候補
    body = None
    for sel in [".p-novel__body", ".js-novel-text", "#novel_honbun"]:
        node = soup.select_one(sel)
        if node:
            paragraphs = node.select("p")
            if paragraphs:
                texts = [extract_paragraph_text(p) for p in paragraphs]
                body = PARAGRAPH_SEP.join(t for t in texts if t.strip())
            else:
                for tag in node.select("rt, rp"):
                    tag.decompose()
                body = node.get_text("", strip=False)
            break

    # フォールバック
    if body is None:
        candidates = soup.select("p")
        texts = [extract_paragraph_text(p) for p in candidates]
        body = PARAGRAPH_SEP.join(t for t in texts if t.strip())

    if not title:
        raise RuntimeError("タイトルが取れませんでした")
    if not body or not body.strip():
        raise RuntimeError("本文が取れませんでした")

    return title, body.strip()

def fetch_episode(ep_no: int):
    url = f"{BASE}/{ep_no}/"
    r = session.get(url, timeout=20)
    r.raise_for_status()
    r.encoding = r.apparent_encoding
    return extract_title_and_body(r.text)

def main():
    total = get_total_episodes(N_CODE)
    print(f"total episodes = {total}")

    for ep_no in range(1, total + 1):
        try:
            title, body = fetch_episode(ep_no)
            filename = OUT_DIR / f"{ep_no:03d}_{normalize_filename(title)}.txt"
            filename.write_text(body, encoding="utf-8")
            print(f"saved: {filename}")
            time.sleep(1.0)  # 負荷軽減
        except Exception as e:
            print(f"failed: {ep_no}: {e}")
            time.sleep(3.0)

if __name__ == "__main__":
    main()