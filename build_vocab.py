#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
四六级完整词库构建脚本

从 data/sources/CET4_edited.txt 和 CET6_edited.txt 解析单词、音标、释义，
合并已有的 words-cet46.json 中的人工例句，输出：

    words-cet4.json    仅 CET-4
    words-cet6.json    仅 CET-6（已去除与 CET-4 重复的词）
    words-cet46.json   CET-4 + CET-6 合并（应用默认加载）

数据源：mahavivo/english-wordlists（开源大学英语四六级大纲词表）
        https://github.com/mahavivo/english-wordlists
"""

from __future__ import annotations

import io
import json
import os
import re
import sys
from typing import Dict, List

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(ROOT, "data", "sources")
CET4_TXT = os.path.join(SRC_DIR, "CET4_edited.txt")
CET6_TXT = os.path.join(SRC_DIR, "CET6_edited.txt")

OUT_CET4 = os.path.join(ROOT, "words-cet4.json")
OUT_CET6 = os.path.join(ROOT, "words-cet6.json")
OUT_MERGED = os.path.join(ROOT, "words-cet46.json")

# 形如  word [音标] 词性. 释义...
LINE_RE = re.compile(
    r"^(?P<word>[A-Za-z][A-Za-z\-\.\' ]*?)"     # 单词（允许连字符、空格、点）
    r"\s*\[(?P<phonetic>[^\]]+)\]\s*"            # [音标]
    r"(?P<definition>.+)$"                       # 释义剩余
)

# 没有音标的兜底行：  word 词性. 释义
LINE_NO_PHONETIC_RE = re.compile(
    r"^(?P<word>[A-Za-z][A-Za-z\-\.\' ]*?)"
    r"\s+(?P<definition>(?:n|v|vt|vi|a|ad|adj|adv|prep|conj|pron|int|num|aux|art)\b.*)$"
)


def parse_wordlist(path: str, level: str) -> List[Dict[str, str]]:
    """解析一份四六级词表文件为词条列表。"""
    entries: List[Dict[str, str]] = []
    seen: set[str] = set()

    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip().lstrip("﻿")  # 去 BOM
            if not line:
                continue
            # 跳过单字母分组标题、统计行等
            if len(line) <= 2:
                continue
            if line.startswith("(") or line.startswith("大学英语"):
                continue

            m = LINE_RE.match(line)
            if not m:
                m = LINE_NO_PHONETIC_RE.match(line)
                if not m:
                    continue
                word = m.group("word").strip()
                phonetic = ""
                definition = m.group("definition").strip()
            else:
                word = m.group("word").strip()
                phonetic = m.group("phonetic").strip()
                definition = m.group("definition").strip()

            key = word.lower()
            if key in seen:
                continue
            seen.add(key)

            # 释义清洗：压缩空白
            definition = re.sub(r"\s+", " ", definition)
            # 音标统一加斜杠
            phonetic_fmt = f"/{phonetic}/" if phonetic and not phonetic.startswith("/") else phonetic

            entries.append({
                "word": word,
                "phonetic": phonetic_fmt,
                "definition": definition,
                "example": "",
                "level": level,
            })

    return entries


def load_existing_examples() -> Dict[str, Dict[str, str]]:
    """读取旧版词库中的人工例句，按 word 索引返回。"""
    if not os.path.exists(OUT_MERGED):
        return {}
    try:
        with open(OUT_MERGED, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}

    out: Dict[str, Dict[str, str]] = {}
    for w in data:
        word = w.get("word", "").strip()
        if not word:
            continue
        out[word.lower()] = {
            "example": (w.get("example") or "").strip(),
            "phonetic": (w.get("phonetic") or "").strip(),
            "definition": (w.get("definition") or "").strip(),
        }
    return out


def merge_examples(entries: List[Dict[str, str]],
                   curated: Dict[str, Dict[str, str]]) -> None:
    """把人工编辑过的例句 / 更优音标合并进新词条（原地修改）。"""
    for e in entries:
        old = curated.get(e["word"].lower())
        if not old:
            continue
        if old.get("example"):
            e["example"] = old["example"]
        # 旧词库的音标格式更规范（带 /…/）；只在新条目缺音标时补
        if not e["phonetic"] and old.get("phonetic"):
            e["phonetic"] = old["phonetic"]


def write_json(path: str, data: List[Dict[str, str]]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main() -> int:
    if not (os.path.exists(CET4_TXT) and os.path.exists(CET6_TXT)):
        print(f"[ERR] 缺少源文件：{CET4_TXT} / {CET6_TXT}")
        print("请先把 mahavivo/english-wordlists 的 CET4_edited.txt / CET6_edited.txt")
        print("放到 data/sources/ 下，再运行本脚本。")
        return 1

    print("=" * 60)
    print("解析 CET-4 ...")
    cet4 = parse_wordlist(CET4_TXT, "cet4")
    print(f"  CET-4: {len(cet4)} 词")

    print("解析 CET-6 ...")
    cet6_all = parse_wordlist(CET6_TXT, "cet6")
    cet4_set = {e["word"].lower() for e in cet4}
    cet6 = [e for e in cet6_all if e["word"].lower() not in cet4_set]
    print(f"  CET-6: 原始 {len(cet6_all)} 词，去除与 CET-4 重复后 {len(cet6)} 词")

    print("合并现有人工例句 ...")
    curated = load_existing_examples()
    print(f"  从旧词库读取到 {len(curated)} 条人工例句/音标")
    merge_examples(cet4, curated)
    merge_examples(cet6, curated)

    cet4.sort(key=lambda x: x["word"].lower())
    cet6.sort(key=lambda x: x["word"].lower())
    merged = cet4 + cet6
    merged.sort(key=lambda x: (0 if x["level"] == "cet4" else 1, x["word"].lower()))

    write_json(OUT_CET4, cet4)
    write_json(OUT_CET6, cet6)
    write_json(OUT_MERGED, merged)

    print()
    print("=" * 60)
    print(f"✓ 已写入 {OUT_CET4}（{len(cet4)} 词）")
    print(f"✓ 已写入 {OUT_CET6}（{len(cet6)} 词）")
    print(f"✓ 已写入 {OUT_MERGED}（{len(merged)} 词，CET-4 + CET-6）")
    print()
    with_phonetic = sum(1 for e in merged if e["phonetic"])
    with_example = sum(1 for e in merged if e["example"])
    print(f"  含音标: {with_phonetic}/{len(merged)}")
    print(f"  含例句: {with_example}/{len(merged)}（其余可后续补充）")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
