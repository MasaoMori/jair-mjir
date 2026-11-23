#!/usr/bin/env python3
"""新しい投稿(お知らせ)のひな形を作る。日本語版・英語版の両方、または日本語版だけを作れる。

使い方:
  python3 scripts/new_post.py mjir2027-call                 # 日本語版 + 英語版
  python3 scripts/new_post.py mjir2027-call --ja-only       # 日本語版だけ(英語版が無い投稿)
  python3 scripts/new_post.py mjir2027-call -c recruit      # 分類を指定(related / recruit / mjir / events)
  python3 scripts/new_post.py mjir2027-call --date 2026-12-01

できるもの: content/posts/<slug>/index.md(日本語)と index.en.md(英語)。
  - 公開URL: 日本語 /YYYY/MM/DD/<slug>/、英語 /en/YYYY/MM/DD/<slug>/(日付は2つのファイルで必ず同じにする)
  - 英語版を作らなかった投稿は、日本語サイトにだけ出る(英語サイトの一覧には出ない)。
  - あとから英語版を足すときは、同じフォルダに index.en.md を作るだけでよい(このスクリプトを --en-only で実行してもよい)。
"""
import argparse, re, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATS = ("related", "recruit", "mjir", "events")
JST = timezone(timedelta(hours=9))

TEMPLATE = '''---
title: "{title}"
date: {date}
news_category: "{cat}"
{draft}---

{body}
'''
BODY = {
    "ja": "ここに本文を書く。画像やPDFは、このフォルダに置いて ![説明](ファイル名) や [表示名](ファイル名) で参照できる。",
    "en": "Write the English text here. Put images and PDFs in this folder and refer to them as ![description](file-name) or [label](file-name).",
}
TITLE = {"ja": "日本語のタイトル", "en": "English title"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", help="フォルダ名・URLの一部になる名前(英数字とハイフン。例: mjir2027-call)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--ja-only", action="store_true", help="日本語版だけを作る")
    g.add_argument("--en-only", action="store_true", help="既存の投稿に英語版(index.en.md)だけを足す")
    ap.add_argument("-c", "--category", default="related", choices=CATS, help="お知らせの分類(既定: related)")
    ap.add_argument("--date", help="公開日 YYYY-MM-DD(既定: 今日)")
    ap.add_argument("--no-draft", action="store_true", help="下書き(draft: true)にしない。既定は下書きで作る")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.slug):
        sys.exit("slug は半角の英小文字・数字・ハイフンだけにしてください(例: mjir2027-call)")
    folder = ROOT / "content/posts" / a.slug
    langs = ["en"] if a.en_only else ["ja"] if a.ja_only else ["ja", "en"]

    date = None
    if a.en_only:
        ja = folder / "index.md"
        if not ja.exists():
            sys.exit(f"{ja} がありません。先に日本語版を作ってください")
        m = re.search(r"^date:\s*(\S+)", ja.read_text(encoding="utf-8"), re.M)
        date = m.group(1) if m else None
    if not date:
        d = datetime.strptime(a.date, "%Y-%m-%d").replace(hour=9, tzinfo=JST) if a.date else datetime.now(JST).replace(microsecond=0)
        date = d.isoformat()

    folder.mkdir(parents=True, exist_ok=True)
    for lang in langs:
        f = folder / ("index.md" if lang == "ja" else "index.en.md")
        if f.exists():
            print(f"すでにあります(上書きしません): {f.relative_to(ROOT)}")
            continue
        f.write_text(TEMPLATE.format(title=TITLE[lang], date=date, cat=a.category,
                                     draft="" if a.no_draft else "draft: true\n", body=BODY[lang]), encoding="utf-8")
        print(f"作成: {f.relative_to(ROOT)}")
    if not a.no_draft:
        print("下書き(draft: true)です。公開するときは、各ファイルの draft: true の行を消してください。")


if __name__ == "__main__":
    main()
