#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""continuity_check.py - 称谓/名词一致性比对（集合差 + 章节号定位）。
纯 Python 3.8+ 标准库 / 闭式公式 / 无 LLM / 无网络。
只做字符串精确比对，不做语义判断；定位到章节号便于理伏笔派单。
"""
import argparse, json, sys
from pathlib import Path


def validate_inputs(params):
    am = params.get("address_map")
    if not isinstance(am, list) or not am:
        raise ValueError("address_map 须为非空对象列表")
    for entry in am:
        if not isinstance(entry, dict) or not entry.get("canonical"):
            raise ValueError("address_map 元素须含非空 canonical")
        fb = entry.get("forbidden")
        if not isinstance(fb, list) or not fb or not all(isinstance(x, str) and x for x in fb):
            raise ValueError("forbidden 须为非空字符串列表: %s" % entry.get("canonical"))
    chs = params.get("chapters")
    if not isinstance(chs, list) or not chs:
        raise ValueError("chapters 须为非空对象列表")
    seen = set()
    for ch in chs:
        if not isinstance(ch, dict):
            raise ValueError("chapters 元素须为对象")
        c = ch.get("chapter")
        if not isinstance(c, int) or c <= 0 or c in seen:
            raise ValueError("chapter 须为正整数且唯一: %s" % c)
        seen.add(c)
        if not isinstance(ch.get("text"), str):
            raise ValueError("chapter %s 缺 text 字符串" % c)
    if not isinstance(params.get("case_sensitive", True), bool):
        raise ValueError("case_sensitive 须为布尔值")
    return True


def compute(params):
    cs = params.get("case_sensitive", True)
    chapters = params["chapters"]
    if not cs:
        chapters = [{"chapter": c["chapter"], "text": c["text"].lower()} for c in chapters]
    violations, clean = [], []
    for entry in params["address_map"]:
        canonical = entry["canonical"]
        key = canonical if cs else canonical.lower()
        for forbidden in entry["forbidden"]:
            variant = forbidden if cs else forbidden.lower()
            hits = {}
            for ch in chapters:
                n = ch["text"].count(variant)
                if n > 0:
                    hits[ch["chapter"]] = n
            if hits:
                violations.append({
                    "canonical": canonical,
                    "forbidden": forbidden,
                    "total": sum(hits.values()),
                    "chapters": sorted(hits),
                })
            else:
                clean.append({"canonical": canonical, "forbidden": forbidden})
    involved = sorted({c for v in violations for c in v["chapters"]})
    return {
        "violations": violations,
        "clean_pairs": clean,
        "pass": len(violations) == 0,
        "summary": {"违例数": len(violations), "涉及章节号": involved},
    }


def main():
    ap = argparse.ArgumentParser(description="称谓/名词一致性比对")
    ap.add_argument("--init", metavar="PATH")
    ap.add_argument("--params", metavar="PATH")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.init:
        tpl = {
            "case_sensitive": True,
            "address_map": [
                {"canonical": "林墨", "forbidden": ["林默", "林 墨"]}
            ],
            "chapters": [
                {"chapter": 1, "text": "林墨走出山门。"},
                {"chapter": 2, "text": "林默回头看了一眼。"}
            ],
        }
        Path(args.init).write_text(json.dumps(tpl, ensure_ascii=False, indent=2), encoding="utf-8")
        print("已生成参数模板: %s （address_map 须取自塑群像的称谓对照表）" % args.init)
        return
    if not args.params:
        ap.error("请提供 --params <PATH> 或 --init <PATH>")
    params = json.loads(Path(args.params).read_text(encoding="utf-8"))
    try:
        validate_inputs(params)
    except ValueError as e:
        print("[参数错误] %s" % e, file=sys.stderr)
        sys.exit(1)
    result = compute(params)
    out = {
        "mode": "continuity_check",
        "inputs": {"case_sensitive": params.get("case_sensitive", True),
                   "address_map": params["address_map"],
                   "chapter_count": len(params["chapters"])},
        "formulas": [
            "counts = {chapter: text.count(forbidden_variant) for each chapter}",
            "hits = {ch:c for ch,c in counts.items() if c > 0}",
            "violation = {canonical, forbidden, total:sum(hits.values()), chapters:sorted(hits)} if hits",
            "pass = (len(violations) == 0)",
        ],
        "result": result,
        "notes": ["只做字符串精确比对，不做语义判断；定位到章节号便于理伏笔派单。",
                  "address_map 取自 ref-character-tropes.md 的称谓对照表，脚本只读不改。"],
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("通过: %s / 违例数 %d / 涉及章节 %s"
              % (result["pass"], result["summary"]["违例数"], result["summary"]["涉及章节号"]))
        for v in result["violations"]:
            print("  %s -> 禁用变体'%s' 命中 %d 次，章节 %s"
                  % (v["canonical"], v["forbidden"], v["total"], v["chapters"]))


if __name__ == "__main__":
    main()
