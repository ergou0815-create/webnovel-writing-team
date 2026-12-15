#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""chapter_wordcount.py - 章节字数统计（区分中文/标点/英文词/数字）。
纯 Python 3.8+ 标准库 / 闭式公式 / 无 LLM / 无网络。
CLI: --init <PATH> 生成参数模板 -> --params <PATH> 读参 -> --json 机器可读输出。
"""
import argparse, json, re, sys
from pathlib import Path

HAN_PUNCT = set("，。！？；：、""''（）《》—…")


def validate_inputs(params):
    has_text = bool(params.get("text"))
    has_file = bool(params.get("text_file"))
    if has_text == has_file:
        raise ValueError("text 与 text_file 必须二选一且不可同时为空/同时提供")
    if has_file:
        p = Path(params["text_file"])
        if not p.is_file():
            raise ValueError("text_file 不存在: %s" % params["text_file"])
    mode = params.get("count_mode", "all")
    if mode not in ("all", "hanzi_only"):
        raise ValueError("count_mode 必须为 all 或 hanzi_only")
    return True


def compute(params):
    text = params.get("text")
    if params.get("text_file"):
        text = Path(params["text_file"]).read_text(encoding="utf-8")
    hanzi = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
    han_punct = sum(1 for c in text if c in HAN_PUNCT)
    en_words = re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)*", text)
    digits = re.findall(r"\d+", text)
    platform_chars_est = hanzi + han_punct + sum(len(w) for w in en_words) + sum(len(d) for d in digits)
    result = {
        "hanzi": hanzi,
        "han_punct": han_punct,
        "en_words": len(en_words),
        "digits": len(digits),
        "platform_chars_est": platform_chars_est,
        "total_chars_incl_whitespace": len(text),
    }
    return result


def main():
    ap = argparse.ArgumentParser(description="章节字数统计")
    ap.add_argument("--init", metavar="PATH", help="生成参数模板 JSON")
    ap.add_argument("--params", metavar="PATH", help="读取参数 JSON")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    args = ap.parse_args()
    if args.init:
        tpl = {"text": "在此粘贴章节正文，或使用 text_file", "text_file": "", "count_mode": "all"}
        Path(args.init).write_text(json.dumps(tpl, ensure_ascii=False, indent=2), encoding="utf-8")
        print("已生成参数模板: %s" % args.init)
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
        "mode": "chapter_wordcount",
        "inputs": {"count_mode": params.get("count_mode", "all"),
                   "source": "text" if params.get("text") else "text_file"},
        "formulas": [
            "hanzi = count(c for c in text if '\\u4e00' <= c <= '\\u9fff')",
            "han_punct = count(c in HAN_PUNCT for c in text)",
            "en_words = len(re.findall(r\"[A-Za-z]+(?:['-][A-Za-z]+)*\", text))",
            "digits = len(re.findall(r'\\d+', text))",
            "platform_chars_est = hanzi + han_punct + sum(len(w) for w in en_words) + sum(len(d) for d in digits)",
        ],
        "result": result,
        "notes": ["platform_chars_est 为估算口径，以目标平台计数器为准。",
                  "字数类数字为估算；交付时标注'估算'。"],
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("汉字 %d / 中文标点 %d / 英文词 %d / 数字 %d / 平台字符估算 %d"
              % (result["hanzi"], result["han_punct"], result["en_words"],
                 result["digits"], result["platform_chars_est"]))


if __name__ == "__main__":
    main()
