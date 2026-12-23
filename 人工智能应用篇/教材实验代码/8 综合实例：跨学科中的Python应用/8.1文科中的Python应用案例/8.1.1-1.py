# -*- coding: utf-8 -*-
"""抓取诗词。P280–P281/PDF292–PDF293，代码行 1..31。"""

import argparse
import json
import re

import requests
from bs4 import BeautifulSoup
from data.chapter_paths import DATA

POEMS_FILE = DATA / "tang_poems.json"


def crawl_poems(pages=100):
    if not 1 <= pages <= 100:
        raise ValueError("页数须在 1 到 100 之间。")
    poems = []
    seen = set()
    with requests.Session() as session:
        for number in range(1, pages + 1):
            page = "index.html" if number == 1 else f"index_{number}.html"
            url = f"https://m.gushici.net/shici/{page}"
            response = session.get(url, timeout=15)
            response.raise_for_status()
            response.encoding = "utf-8"
            soup = BeautifulSoup(response.text, "html.parser")
            cards = soup.select("div.gushici")
            if not cards:
                raise ValueError(f"{url} 未找到教材中的 div.gushici。")
            for card in cards:
                source = card.select_one("p.source a")
                text = card.select_one("div.gushici-box-text")
                if source and source.get_text(strip=True) == "唐代" and text:
                    poem = re.sub(r"[^\u4e00-\u9fa5]", "", text.get_text(strip=True))
                    if poem and poem not in seen:
                        poems.append(poem)
                        seen.add(poem)
    if not poems:
        raise ValueError("指定页面没有可用的唐代诗词。")
    return poems


def load_poems(path=POEMS_FILE):
    if not path.is_file():
        raise FileNotFoundError(f"缺少 {path}，请先运行本节抓取脚本。")
    poems = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(poems, list)
        or not poems
        or not all(isinstance(poem, str) and poem.strip() for poem in poems)
    ):
        raise ValueError(f"{path} 须包含非空诗词字符串列表。")
    return poems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="抓取唐代诗词，或读取已有数据。")
    parser.add_argument("--fetch", action="store_true", help="从教材网站重新抓取")
    parser.add_argument("--pages", type=int, default=100)
    args = parser.parse_args()
    if args.fetch or not POEMS_FILE.is_file():
        poems = crawl_poems(args.pages)
        POEMS_FILE.parent.mkdir(exist_ok=True)
        POEMS_FILE.write_text(json.dumps(poems, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        poems = load_poems()
    print(f"{len(poems)} 首唐代诗词，文件 {POEMS_FILE}")
    print(poems[:3])
