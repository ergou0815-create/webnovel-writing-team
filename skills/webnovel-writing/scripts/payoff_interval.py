#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""payoff_interval.py - 爽点间隔核算（差分序列 + 均值/极值/密度）。
纯 Python 3.8+ 标准库 / 闭式公式 / 无 LLM / 无网络。
阈值由用户提供，脚本不内置行业基准；所有间隔/密度标"估算"。
"""
import argparse, json, sys
from pathlib import Path


def validate_inputs(params):
    chapters = params.get("chapters")
    if not isinstance(chapters, list) or len(chapters) < 2:
        raise ValueError("chapters 须为长度>=2 的整数升序列表")
    if not all(isinstance(c, int) and c > 0 for c in chapters):
        raise ValueError("chapters 元素须为正整数")
    if any(chapters[i] >= chapters[i + 1] for i in range(len(chapters) - 1)):
        raise ValueError("chapters 须严格递增且唯一（否则会算出负间隔）")
    at = params.get("alert_threshold")
    if at is not None and (not isinstance(at, int) or at <= 0):
        raise ValueError("alert_threshold 若提供须为正整数")
    tc = params.get("total_chapters")
    if tc is not None and (not isinstance(tc, int) or tc <= 0):
        raise ValueError("total_chapters 若提供须为正整数")
    if tc is not None and chapters[-1] > tc:
        raise ValueError("chapters 中的章号不得超过 total_chapters")
    return True


def compute(params):
    chapters = params["chapters"]
    intervals = [chapters[i + 1] - chapters[i] for i in range(len(chapters) - 1)]
    avg_interval = round(sum(intervals) / len(intervals), 2)
    max_interval = max(intervals)
    min_interval = min(intervals)
    span = chapters[-1] - chapters[0]
    density = round((len(chapters) - 1) / span, 3) if span > 0 else None
    at = params.get("alert_threshold")
    alerts = []
    if at is not None:
        alerts = [{"from": chapters[i], "to": chapters[i + 1], "interval": intervals[i]}
                  for i in range(len(intervals)) if intervals[i] > at]
    return {
        "sorted_chapters": chapters,
        "intervals": intervals,
        "avg_interval": avg_interval,
        "max_interval": max_interval,
        "min_interval": min_interval,
        "density": density,
        "alerts": alerts,
    }


def main():
    ap = argparse.ArgumentParser(description="爽点间隔核算")
    ap.add_argument("--init", metavar="PATH")
    ap.add_argument("--params", metavar="PATH")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.init:
        tpl = {"chapters": [1, 5, 9, 15], "alert_threshold": None, "total_chapters": None}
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
    notes = ["间隔与密度均为估算口径。"]
    if params.get("alert_threshold") is None:
        notes.append("alert_threshold 未提供，未做预警；阈值需用户确认，脚本不内置行业基准。")
    out = {
        "mode": "payoff_interval",
        "inputs": {"chapters": params["chapters"], "alert_threshold": params.get("alert_threshold")},
        "formulas": [
            "intervals[i] = chapters[i+1] - chapters[i]",
            "avg_interval = round(sum(intervals)/len(intervals), 2)",
            "max_interval = max(intervals); min_interval = min(intervals)",
            "density = round((len(chapters)-1)/(chapters[-1]-chapters[0]), 3)  # 跨度>0",
            "alerts = [(from,to,interval) for i if interval > alert_threshold]",
        ],
        "result": result,
        "notes": notes,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("间隔序列 %s / 均值 %s / 最大 %s / 密度 %s / 预警数 %d"
              % (result["intervals"], result["avg_interval"], result["max_interval"],
                 result["density"], len(result["alerts"])))


if __name__ == "__main__":
    main()
