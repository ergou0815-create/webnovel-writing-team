#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""de_ai_scan.py - 去 AI 味特征词扫描（子串计数 + 归一化密度）。
纯 Python 3.8+ 标准库 / 闭式公式 / 无 LLM / 无网络。
★词表必须由用户提供；--init 生成的示例词表标注"占位示例"，脚本不内置权威词表。
"""
import argparse, json, re, sys
from pathlib import Path


def hanzi_count(text):
    return sum(1 for c in text if "\u4e00" <= c <= "\u9fff")


def validate_inputs(params):
    text = params.get("text")
    has_text = bool(text)
    has_file = bool(params.get("text_file"))
    if has_text == has_file:
        raise ValueError("text 与 text_file 必须二选一")
    if has_file and not Path(params["text_file"]).is_file():
        raise ValueError("text_file 不存在: %s" % params["text_file"])
    wl = params.get("wordlist")
    if not isinstance(wl, list) or not wl or not all(isinstance(w, str) and w for w in wl):
        raise ValueError("wordlist 须为非空字符串列表（由用户提供）")
    th = params.get("threshold_per_1000")
    if th is not None and (not isinstance(th, (int, float)) or th < 0):
        raise ValueError("threshold_per_1000 若提供须 >=0")
    return True


def compute(params):
    text = params.get("text") or Path(params["text_file"]).read_text(encoding="utf-8")
    hz = hanzi_count(text)
    wordlist = list(dict.fromkeys(params["wordlist"]))  # 去重保序
    hit_table = []
    for w in wordlist:
        hits = text.count(w)
        per_1000 = round(hits / max(1, hz) * 1000, 2)
        hit_table.append({"word": w, "hits": hits, "per_1000": per_1000})
    total_hits = sum(r["hits"] for r in hit_table)
    th = params.get("threshold_per_1000")
    flagged = [r["word"] for r in hit_table if th is not None and r["per_1000"] > th]
    hit_table.sort(key=lambda x: x["hits"], reverse=True)
    return {
        "hanzi_count": hz,
        "total_hits": total_hits,
        "hit_table": hit_table,
        "flagged": flagged,
    }, len(params["wordlist"]) - len(wordlist)


def main():
    ap = argparse.ArgumentParser(description="去 AI 味特征词扫描")
    ap.add_argument("--init", metavar="PATH")
    ap.add_argument("--params", metavar="PATH")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.init:
        tpl = {
            "text": "在此粘贴待扫描正文，或使用 text_file",
            "text_file": "",
            "wordlist": ["值得注意的是", "综上所述", "众所周知", "总而言之"],
            "threshold_per_1000": None,
        }
        Path(args.init).write_text(json.dumps(tpl, ensure_ascii=False, indent=2), encoding="utf-8")
        print("已生成参数模板: %s （wordlist 为占位示例，须按作者文风替换）" % args.init)
        return
    if not args.params:
        ap.error("请提供 --params <PATH> 或 --init <PATH>")
    params = json.loads(Path(args.params).read_text(encoding="utf-8"))
    try:
        validate_inputs(params)
    except ValueError as e:
        print("[参数错误] %s" % e, file=sys.stderr)
        sys.exit(1)
    result, dup_count = compute(params)
    notes = ["wordlist 必须由用户提供；示例词表为占位，不代表权威标准。",
             "命中数为子串精确计数；per_1000 分母用汉字数口径（与 chapter_wordcount.py 一致）。"]
    if dup_count:
        notes.append("wordlist 中有 %d 个重复词已去重。" % dup_count)
    if params.get("threshold_per_1000") is None:
        notes.append("threshold_per_1000 未提供：flagged 为空，命中表仅供人工判断；阈值需用户确认。")
    out = {
        "mode": "de_ai_scan",
        "inputs": {"source": "text" if params.get("text") else "text_file",
                   "wordlist": params["wordlist"], "threshold_per_1000": params.get("threshold_per_1000")},
        "formulas": [
            "hits_i = text.count(word_i)  # 子串精确匹配",
            "per_1000_i = round(hits_i / max(1, hanzi_count) * 1000, 2)",
            "flagged = [word_i for i if per_1000_i > threshold_per_1000]  # 阈值缺则不判定",
        ],
        "result": result,
        "notes": notes,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("汉字数 %d / 总命中 %d / 超阈值词 %d" %
              (result["hanzi_count"], result["total_hits"], len(result["flagged"])))
        for r in result["hit_table"]:
            print("  %s: %d 次 (%.2f/千字)" % (r["word"], r["hits"], r["per_1000"]))


if __name__ == "__main__":
    main()
