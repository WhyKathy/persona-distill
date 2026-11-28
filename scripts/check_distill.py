#!/usr/bin/env python3
"""蒸馏产物质检：frontmatter / 篇幅 / 锚点 / manifest / 公开仓零原文。

用法：
  python3 scripts/check_distill.py                 # 检查全部蒸馏产物
  python3 scripts/check_distill.py books/pyramid-principle
  python3 scripts/check_distill.py --strict        # 警告也视为失败

分级：结构性缺失（frontmatter、manifest、原文泄漏）= error 阻断；
风格与体量（篇幅、金句、锚点数）= warning 不阻断，--strict 时升级为失败。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FM = ["name", "description", "version", "allowed-tools", "user-invocable"]
ORIGINAL_EXT = {".pdf", ".epub", ".mobi", ".azw3"}
GOLDEN_QUOTE = re.compile(r"^#{1,4}\s*(金句|经典语录|golden quotes?)\s*$", re.I | re.M)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def check_skill(slug: str, path: Path) -> tuple[list[str], list[str]]:
    """检查单个蒸馏产物目录，返回 (errors, warnings)。"""
    errors: list[str] = []
    warnings: list[str] = []
    prefix = f"[{slug}]"

    skill = path / "SKILL.md"
    if not skill.exists():
        return [f"{prefix} 缺少 SKILL.md"], []
    text = skill.read_text(encoding="utf-8")
    lines = text.splitlines()

    # frontmatter
    if not lines or lines[0].strip() != "---":
        errors.append(f"{prefix} SKILL.md 缺少 frontmatter 起始 ---")
        fm: dict[str, str] = {}
    else:
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is None:
            errors.append(f"{prefix} frontmatter 未闭合")
            fm = {}
        else:
            fm = {}
            for line in lines[1:end]:
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
                if m:
                    fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
            for key in REQUIRED_FM:
                if key not in fm or not fm[key]:
                    errors.append(f"{prefix} frontmatter 缺必填字段：{key}")

    # 篇幅（目标 60–80 行）
    n = len(lines)
    if n > 100:
        warnings.append(f"{prefix} SKILL.md {n} 行，超过 100（目标 60–80，过长的 skill 会挤占调用上下文）")
    elif n < 40:
        warnings.append(f"{prefix} SKILL.md 仅 {n} 行，检查是否遗漏核心框架")

    # 金句堆砌（用户明确不要）
    if GOLDEN_QUOTE.search(text):
        warnings.append(f"{prefix} 出现「金句」章节——本库约定不写金句堆砌")

    # 人物/书籍分治
    if slug.startswith("books/"):
        notes = path / "sources" / "notes.md"
        manifest = path / "sources" / "manifest.json"
        if not notes.exists():
            errors.append(f"{prefix} 书籍蒸馏缺少 sources/notes.md（摘录与锚点）")
        else:
            anchors = re.findall(r"(?:书页|PDF|Ch\.|p\.)\s*\d+|T\d{2,}", notes.read_text(encoding="utf-8"))
            if len(anchors) < 5:
                warnings.append(f"{prefix} notes.md 锚点不足 5 处，结论难以回溯")

        if not manifest.exists():
            errors.append(f"{prefix} 书籍蒸馏缺少 sources/manifest.json")
        else:
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f"{prefix} manifest.json 非法：{e.msg}")
            else:
                src = data.get("source", {})
                sha = str(src.get("sha256", ""))
                ref = src.get("private_ref")
                if not SHA256_RE.match(sha):
                    errors.append(f"{prefix} manifest sha256 非法（应为 64 位 hex）：{sha[:20]}")
                if ref is None:
                    warnings.append(f"{prefix} private_ref 为 null（模式 A）；确认这是有意为之")
                elif "private" not in str(src.get("access", "")):
                    warnings.append(f"{prefix} 有 private_ref 但 access 未声明 private")
                if not data.get("anchors"):
                    warnings.append(f"{prefix} manifest 未列 excerpts/anchors")
    elif slug.startswith("people/"):
        corpus = [p for p in path.iterdir() if p.is_file() and p.name != "SKILL.md"]
        if not corpus:
            warnings.append(f"{prefix} 人物蒸馏缺少原始语料文件（无法回溯推文来源）")

    return errors, warnings


def check_no_originals() -> tuple[list[str], list[str]]:
    """公开仓不得出现书籍原文。"""
    errors = []
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and p.suffix.lower() in ORIGINAL_EXT:
            errors.append(f"[公开仓] 发现原文文件，必须移到私有仓：{p.relative_to(ROOT)}")
    return errors, []


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--strict" in sys.argv

    if args:
        targets = []
        for a in args:
            p = (ROOT / a).resolve()
            if not p.is_dir():
                raise SystemExit(f"目录不存在：{a}")
            targets.append((a.rstrip("/"), p))
    else:
        targets = []
        for group in ("people", "books"):
            base = ROOT / group
            if base.is_dir():
                for d in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith(".")):
                    targets.append((f"{group}/{d.name}", d))

    if not targets:
        raise SystemExit("未找到蒸馏产物")

    all_errors: list[str] = []
    all_warnings: list[str] = []
    for slug, path in targets:
        e, w = check_skill(slug, path)
        all_errors += e
        all_warnings += w

    e, _ = check_no_originals()
    all_errors += e

    for item in all_errors:
        print(f"[ERROR] {item}")
    for item in all_warnings:
        print(f"[WARN]  {item}")
    if not all_errors and not all_warnings:
        print(f"[OK] {len(targets)} 份蒸馏产物：结构、锚点、manifest 与公开仓检查通过")
    return 1 if all_errors or (strict and all_warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
