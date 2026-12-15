#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# -*- coding: utf-8 -*-
"""foreshadow_due.py - 伏笔超期检测（章号比较 + 超期差分）。
纯 Python 3.8+ 标准库 / 闭式公式 / 无 LLM / 无网络。
注意：先判状态（已回收不报超期）再判章号。
"""
import argparse, json, sys
from pathlib import Path

VALID_STATUS = ("未回收", "已回收")


def validate_inputs(params):
    cur = params.get("current_chapter")
    if not isinstance(cur, int) or cur <= 0:
        raise ValueError("current_chapter 须为正整数")
    fs = params.get("foreshadows")
    if not isinstance(fs, list):
        raise ValueError("foreshadows 须为对象列表")
    ids = set()
    for f in fs:
        if not isinstance(f, dict):
            raise ValueError("foreshadows 元素须为对象")
        for k in ("id", "planted", "planned_repay", "status"):
            if k not in f:
                raise ValueError("伏笔条目缺字段: %s" % k)
        if f["id"] in ids:
            raise ValueError("伏笔 id 重复: %s" % f["id"])
        ids.add(f["id"])
        if not isinstance(f["planted"], int) or f["planted"] <= 0:
            raise ValueError("planted 须为正整数: %s" % f["id"])
        if not isinstance(f["planned_repay"], int) or f["planned_repay"] < f["planted"]:
            raise ValueError("planned_repay 须 >= planted: %s" % f["id"])
        if f["status"] not in VALID_STATUS:
            raise ValueError("status 须为 %s: %s" % (VALID_STATUS, f["id"]))
    dw = params.get("due_window")
    if dw is not None and (not isinstance(dw, int) or dw < 0):
        raise ValueError("due_window 若提供须为非负整数")
    return True


def compute(params):
    cur = params["current_chapter"]
    dw = params.get("due_window")
    overdue, due_soon, normal, repaid = [], [], [], []
    for f in params["foreshadows"]:
        if f["status"] == "已回收":
            repaid.append({"id": f["id"], "state": "已回收"})
            continue
        if f["planned_repay"] < cur:
            overdue.append({"id": f["id"], "overdue_amount": cur - f["planned_repay"], "state": "超期"})
        elif dw is not None and f["planned_repay"] - cur <= dw:
            due_soon.append({"id": f["id"], "state": "临近"})
        else:
            normal.append({"id": f["id"], "state": "正常"})
    overdue.sort(key=lambda x: x["overdue_amount"], reverse=True)
    return {
        "overdue_list": overdue,
        "due_soon_list": due_soon,
        "summary": {
            "超期数": len(overdue),
            "临近数": len(due_soon),
            "正常数": len(normal),
            "已回收数": len(repaid),
        },
    }


def main():
    ap = argparse.ArgumentParser(description="伏笔超期检测")
    ap.add_argument("--init", metavar="PATH")
    ap.add_argument("--params", metavar="PATH")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.init:
        tpl = {
            "current_chapter": 30,
            "due_window": 3,
            "foreshadows": [
                {"id": "F001", "planted": 5, "planned_repay": 20, "status": "未回收"},
                {"id": "F002", "planted": 10, "planned_repay": 32, "status": "未回收"},
            ],
        }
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
    notes = ["先判 status=已回收（不报超期）再判章号；due_window 需用户提供。"]
    if params.get("due_window") is None:
        notes.append("due_window 未提供，'临近'判定关闭；窗口值需用户确认。")
    out = {
        "mode": "foreshadow_due",
        "inputs": {"current_chapter": params["current_chapter"], "due_window": params.get("due_window"),
                   "foreshadows": params["foreshadows"]},
        "formulas": [
            "overdue_amount = current_chapter - planned_repay  (当 >0 且 status=未回收)",
            "state = 已回收 if status=已回收 else 超期 if planned_repay<current else 临近 if planned_repay-current<=due_window else 正常",
            "sorted(overdue, key=overdue_amount, reverse=True)",
        ],
        "result": result,
        "notes": notes,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("超期 %d / 临近 %d / 正常 %d / 已回收 %d"
              % (result["summary"]["超期数"], result["summary"]["临近数"],
                 result["summary"]["正常数"], result["summary"]["已回收数"]))


if __name__ == "__main__":
    main()
