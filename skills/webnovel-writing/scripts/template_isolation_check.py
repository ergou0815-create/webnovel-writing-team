#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""template_isolation_check.py - 隔离模板机械校验（硬性验收点）。
校验构波澜爽点曲线表与扣心弦钩子表的字段物理隔离，防止章级钩子/爽点字段越界混用。
三道保险：①路径隔离（只读两个模板，源码无 references 访问路径）②段落隔离（只扫指定表段落）③行隔离（只扫 '|' 开头表格数据行）。
白名单标记 <!-- ISOLATION-WHITELIST-BEGIN/END --> 包裹禁用声明段，避免自我命中。
纯 Python 3.8+ 标准库 / 闭式正则 / 无 LLM / 无网络。
"""
import argparse, json, re, sys
from pathlib import Path

TARGETS = {
    "tpl-plot-outline.md": {
        "section": "爽点曲线表",
        "forbidden": [r"钩子类型", r"悬念句", r"章末", r"追读风险等级", r"信息差缺口",
                      r"钩子ID", r"钩子", r"悬念", r"收尾句", r"期待感"],
        "allowed": "事件ID/爽点类型/爽点强度(1-5)/章区间(别名:卷内位置)/触发条件/兑现方式/间隔估算",
    },
    "tpl-hook-options.md": {
        "section": "备选钩子表",
        "forbidden": [r"爽点强度", r"爽点类型", r"卷结构", r"全书曲线", r"卷内位置",
                      r"事件ID", r"章区间", r"间隔估算", r"强度"],
        "allowed": "钩子ID/钩子类型/植入位置/兑现章节/追读风险等级/信息差缺口/预期反应/下章接口",
    },
}
WL_BEGIN = "<!-- ISOLATION-WHITELIST-BEGIN -->"
WL_END = "<!-- ISOLATION-WHITELIST-END -->"


def scan(filepath, cfg):
    """只在 section 段标题到下一同级标题之间、且仅表格数据行扫描禁用词。"""
    lines = Path(filepath).read_text(encoding="utf-8").splitlines()
    in_section, in_whitelist = False, False
    hits = []
    for n, line in enumerate(lines, 1):
        stripped = line.strip()
        # 白名单区间跳过
        if WL_BEGIN in line:
            in_whitelist = True
            continue
        if WL_END in line:
            in_whitelist = False
            continue
        if in_whitelist:
            continue
        # 段落隔离：进入目标段 / 遇下一同级标题退出
        if stripped.startswith("#") and cfg["section"] in stripped:
            in_section = True
            continue
        if in_section and stripped.startswith("#"):
            break
        if not in_section:
            continue
        # 行隔离：只扫表格数据行
        if not stripped.startswith("|"):
            continue
        for pat in cfg["forbidden"]:
            if re.search(pat, line):
                hits.append({"line": n, "pattern": pat, "text": stripped[:120]})
    return hits


def validate_inputs(templates_dir):
    d = Path(templates_dir)
    if not d.is_dir():
        raise ValueError("templates_dir 不存在: %s" % templates_dir)
    missing = [f for f in TARGETS if not (d / f).is_file()]
    if missing:
        raise ValueError("缺少隔离模板: %s" % ", ".join(missing))
    return d


def main():
    ap = argparse.ArgumentParser(description="隔离模板字段机械校验")
    ap.add_argument("templates_dir", help="templates/ 目录路径")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="命中即 exit 1（CI 模式）")
    args = ap.parse_args()
    try:
        d = validate_inputs(args.templates_dir)
    except ValueError as e:
        print("[参数错误] %s" % e, file=sys.stderr)
        sys.exit(1)
    all_hits, per_file = [], {}
    for fname, cfg in TARGETS.items():
        hits = scan(d / fname, cfg)
        per_file[fname] = hits
        all_hits.extend({"file": fname, **h} for h in hits)
    passed = len(all_hits) == 0
    out = {
        "mode": "template_isolation_check",
        "inputs": {"templates_dir": str(d), "checked_files": list(TARGETS)},
        "formulas": [
            "hits = [(file, pattern, line_no, text) for each forbidden pattern re.search in section table rows]",
            "pass = (len(hits) == 0)",
            "三道保险：路径隔离(无 references 参数) / 段落隔离(仅目标段) / 行隔离(仅 '|' 开头行)",
            "白名单：<!-- ISOLATION-WHITELIST-BEGIN/END --> 区间跳过",
        ],
        "result": {
            "pass": passed,
            "hits": all_hits,
            "scope": {f: {"section": c["section"], "forbidden_count": len(c["forbidden"]),
                          "allowed": c["allowed"]} for f, c in TARGETS.items()},
            "checked_files": list(TARGETS),
        },
        "notes": ["本脚本唯一入参为 templates_dir，源码无 references 访问路径，负面清单段落物理上扫不到。",
                  "镜像声明（references 内）含对方字段字面属负面清单，不在本脚本扫描范围。"],
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("隔离校验: %s / 命中数 %d" % ("通过" if passed else "失败", len(all_hits)))
        for h in all_hits:
            print("  %s:%d 命中[%s]: %s" % (h["file"], h["line"], h["pattern"], h["text"]))
    if args.strict and not passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
