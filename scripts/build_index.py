#!/usr/bin/env python3
"""Generate the Pages index cards from the distillation directories.

Design mirrors the daily-radar build_index.py:
  - only replace content between marker pairs; never rewrite the whole file
  - idempotent: writing is skipped when rendered output is unchanged
  - stdlib only

Usage:
  python3 scripts/build_index.py
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
REPO = "https://github.com/WhyKathy/persona-distill/blob/master"
MARKERS = {
    "stats": ("<!-- stats:start -->", "<!-- stats:end -->"),
    "cards": ("<!-- cards:start -->", "<!-- cards:end -->"),
}
FM_FIELD = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")


def read_frontmatter(skill: Path) -> dict[str, str]:
    """Parse the simple frontmatter used by the skills (no yaml dependency)."""
    fm: dict[str, str] = {}
    lines = skill.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return fm
    for line in lines[1:]:
        if line.strip() == "---":
            break
        m = FM_FIELD.match(line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm


def short_description(desc: str, limit: int = 108) -> str:
    """Take the first clause so the card stays scannable."""
    first = re.split(r"[。；;]", desc, maxsplit=1)[0].strip()
    if len(first) > limit:
        first = first[:limit].rstrip() + "…"
    return first


def collect(group: str) -> list[dict]:
    """Read one group (people|books) and return card data."""
    base = ROOT / group
    cards = []
    if not base.is_dir():
        return cards
    for d in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith(".")):
        skill = d / "SKILL.md"
        if not skill.exists():
            continue
        fm = read_frontmatter(skill)
        lines = skill.read_text(encoding="utf-8").splitlines()
        desc = short_description(fm.get("description", ""))

        meta: list[str] = [f"{len(lines)} 行", f"v{fm.get('version', '—')}"]
        if group == "people":
            tweets = d / "tweets.md"
            if tweets.exists():
                n = len(re.findall(r"^###\s+T\d+", tweets.read_text(encoding="utf-8"), re.M))
                if not n:
                    n = len(re.findall(r"\bT\d{2,}\b", tweets.read_text(encoding="utf-8")))
                if n:
                    meta.append(f"{n} 条语料")
        else:
            manifest = d / "sources" / "manifest.json"
            if manifest.exists():
                meta.append("摘录 + 私有原文")

        target = fm.get("name", d.name)
        install = f"cp -r {group}/{d.name} ~/.workbuddy/skills/{target}"
        links = [("SKILL.md", f"{REPO}/{group}/{d.name}/SKILL.md")]
        if group == "people" and (d / "tweets.md").exists():
            links.append(("原始语料", f"{REPO}/{group}/{d.name}/tweets.md"))
        else:
            notes = d / "sources" / "notes.md"
            if notes.exists():
                links.append(("摘录笔记", f"{REPO}/{group}/{d.name}/sources/notes.md"))
            manifest = d / "sources" / "manifest.json"
            if manifest.exists():
                links.append(("manifest", f"{REPO}/{group}/{d.name}/sources/manifest.json"))

        cards.append({
            "slug": d.name,
            "group": group,
            "badge": "人物" if group == "people" else "书籍",
            "badge_cls": "badge-person" if group == "people" else "badge-book",
            "avatar": fm.get("avatar", "") if group == "people" else "",
            "desc": desc,
            "meta": meta,
            "install": install,
            "links": links,
        })
    return cards


def render_stats(people: list[dict], books: list[dict]) -> str:
    total = len(people) + len(books)
    return (
        '<h2>概览</h2>'
        f'<div class="stat"><span>蒸馏产物</span><b>{total}</b></div>'
        f'<div class="stat"><span>人物人格</span><b>{len(people)}</b></div>'
        f'<div class="stat"><span>书籍方法论</span><b>{len(books)}</b></div>'
    )


def render_cards(cards: list[dict]) -> str:
    if not cards:
        return '<p class="loading">暂无蒸馏产物。</p>'
    out = ['<div class="cards">']
    for c in cards:
        out.append('<article class="card">')
        out.append('<div class="card-head">')
        if c["avatar"]:
            out.append(
                f'<img class="avatar" src="{html.escape(c["avatar"], quote=True)}" '
                f'alt="{html.escape(c["slug"], quote=True)} avatar">'
            )
        out.append(f'<span class="badge {c["badge_cls"]}">{c["badge"]}</span>')
        out.append(f'<code class="slug">{html.escape(c["slug"])}</code>')
        out.append('</div>')
        out.append(f'<h3>{html.escape(c["slug"])}</h3>')
        out.append(f'<p>{html.escape(c["desc"])}</p>')
        out.append('<div class="meta">')
        for m in c["meta"]:
            out.append(f'<span>{html.escape(m)}</span>')
        out.append('</div>')
        out.append(f'<div class="install"><code>{html.escape(c["install"])}</code></div>')
        out.append('<nav class="card-links">')
        for label, url in c["links"]:
            out.append(f'<a href="{url}">{html.escape(label)}</a>')
        out.append('</nav></article>')
    out.append('</div>')
    return "".join(out)


def replace_block(text: str, marker: str, content: str) -> str:
    start, end = MARKERS[marker]
    i = text.find(start)
    j = text.find(end)
    if i < 0 or j < 0 or j < i:
        raise SystemExit(f"index.html missing marker pair for {marker}")
    return text[: i + len(start)] + content + text[j:]


def main() -> None:
    people = collect("people")
    books = collect("books")
    original = INDEX.read_text(encoding="utf-8")
    updated = replace_block(original, "stats", render_stats(people, books))
    updated = replace_block(
        updated,
        "cards",
        f'<h2 id="people">人物人格</h2>{render_cards(people)}'
        f'<h2 id="books">书籍方法论</h2>{render_cards(books)}',
    )
    if updated == original:
        print("[build_index] no change")
        return
    INDEX.write_text(updated, encoding="utf-8")
    print(f"[build_index] wrote {INDEX.name}: {len(people)} people + {len(books)} books")


if __name__ == "__main__":
    main()
