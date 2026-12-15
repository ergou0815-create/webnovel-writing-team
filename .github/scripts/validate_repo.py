#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""webnovel-serial-team 仓库自检脚本（纯标准库，无第三方依赖）。

CI 与本地均可运行：
    python .github/scripts/validate_repo.py

校验内容：
  1. plugin.json 必填字段 / 四锚点 / members 关系 / 展示字段硬约束
  2. agents 9 份 frontmatter name 与 id 对齐
  3. avatars 10 张 PNG 512x512 且 <= 500KB
  4. skills 结构：SKILL.md / INDEX.md / 14 references / 8 templates / 6 scripts
  5. 14 份 references 均含「资料来源与免责声明（不可删块）」头部
  6. 交叉引用：ref-*.md / tpl-*.md / *.py 引用全部指向真实文件
  7. 模板隔离脚本 template_isolation_check.py 通过（0 命中）
  8. 6 个脚本 py_compile 全部通过
  9. Token / 密钥 / 手机号扫描零命中
 10. 旧口径残留扫描（2026-09 检索基准等）
"""
import json
import py_compile
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "webnovel-writing"
errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def check_plugin() -> dict:
    pj = ROOT / ".codebuddy-plugin" / "plugin.json"
    if not pj.is_file():
        err("缺少 .codebuddy-plugin/plugin.json")
        return {}
    try:
        data = json.loads(pj.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"plugin.json JSON 解析失败: {e}")
        return {}

    required = [
        "name", "expertType", "version", "description", "author", "agents",
        "skills", "agentName", "teamInfo", "plugin", "displayName", "profession",
        "displayDescription", "avatar", "categoryId", "tags", "quickPrompts",
        "defaultInitPrompt", "members",
    ]
    for k in required:
        if k not in data:
            err(f"plugin.json 缺少必填字段: {k}")

    if data.get("expertType") != "team":
        err(f"expertType 应为 team，实际 {data.get('expertType')}")
    if data.get("name") != data.get("plugin"):
        err("name 与 plugin 不一致")
    if not re.match(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$", str(data.get("name", ""))):
        err(f"name 命名不合规: {data.get('name')}")
    if data.get("name") != "webnovel-serial-team":
        warn(f"name 非预期值: {data.get('name')}")

    # 四锚点
    settings_p = ROOT / "settings.json"
    if not settings_p.is_file():
        err("缺少 settings.json")
        settings_agent = None
    else:
        settings_agent = json.loads(settings_p.read_text(encoding="utf-8")).get("agent")
    lead = data.get("teamInfo", {}).get("leadAgent")
    if not (data.get("agentName") == lead == settings_agent):
        err(f"三处锚点不一致: agentName={data.get('agentName')} leadAgent={lead} settings.agent={settings_agent}")
    lead_md = ROOT / "agents" / f"{lead}.md"
    if lead_md.is_file():
        m = re.search(r"^name:\s*(\S+)\s*$", lead_md.read_text(encoding="utf-8"), re.M)
        if not m or m.group(1) != lead:
            err("主理人 md frontmatter.name 与 leadAgent 不一致（第四锚点）")
    else:
        err(f"缺少主理人文件 agents/{lead}.md")

    # members 关系
    members = data.get("members", [])
    member_agents = data.get("teamInfo", {}).get("memberAgents", [])
    leads = [m for m in members if m.get("role") == "lead"]
    if len(leads) != 1:
        err(f"role=lead 应恰好 1 个，实际 {len(leads)}")
    if len(members) != 1 + len(member_agents):
        err(f"members.length({len(members)}) != 1 + memberAgents.length({len(member_agents)})")
    member_ids = [m["id"] for m in members if m.get("role") == "member"]
    if set(member_ids) != set(member_agents):
        err("members[role=member].id 与 teamInfo.memberAgents 集合不一致")
    if member_ids != list(member_agents):
        warn("members[role=member] 顺序与 memberAgents 不一致（仅 warn）")

    # agents 路径
    agents_dir = ROOT / "agents"
    agent_files = sorted(p.name for p in agents_dir.glob("*.md")) if agents_dir.is_dir() else []
    if len(agent_files) != len(members):
        err(f"agents/*.md 数量({len(agent_files)}) != members({len(members)})")
    declared = data.get("agents", [])
    if len(declared) != len(members):
        err(f"agents[] 声明数量({len(declared)}) != members({len(members)})")
    for p in declared:
        if not p.startswith("./"):
            err(f"agents[] 路径缺 ./ 前缀: {p}")
        if not (ROOT / p[2:]).is_file():
            err(f"agents[] 指向的文件不存在: {p}")
    for m in members:
        mid = m.get("id")
        f = agents_dir / f"{mid}.md"
        if not f.is_file():
            err(f"缺少 agents/{mid}.md")
            continue
        text = f.read_text(encoding="utf-8")
        fm_block = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not text.startswith("---\n") or not fm_block:
            err(f"agents/{mid}.md 必须以 YAML frontmatter 开头（首行 ---，SPDX 注释须在其后）")
        else:
            fm = re.search(r"^name:\s*(\S+)\s*$", fm_block.group(1), re.M)
            if not fm or fm.group(1) != mid:
                err(f"agents/{mid}.md frontmatter.name 与 id 不一致")
        if m.get("role") == "lead" and declared and declared[0] != f"./agents/{mid}.md":
            err("agents[0] 未指向主理人文件")

    # 展示字段
    zh = data.get("displayDescription", {}).get("zh", "")
    if not (40 <= len(zh) <= 50):
        err(f"displayDescription.zh 长度 {len(zh)} 不在 40-50")
    desc = data.get("description", "")
    if len(desc) > 200:
        err(f"description 长度 {len(desc)} > 200")
    if re.search(r"[\u4e00-\u9fff]", desc):
        err("description 应为英文，检测到中文")
    en = data.get("displayDescription", {}).get("en", "")
    if not (20 <= len(en.split()) <= 60):
        err(f"displayDescription.en 词数 {len(en.split())} 超出 20-60")
    if len(data.get("tags", [])) != 3:
        err(f"tags 应恰好 3 个，实际 {len(data.get('tags', []))}")
    if len(data.get("quickPrompts", [])) != 3:
        err(f"quickPrompts 应恰好 3 个，实际 {len(data.get('quickPrompts', []))}")
    if data.get("defaultInitPrompt") != data.get("quickPrompts", [None])[0]:
        err("defaultInitPrompt 与 quickPrompts[0] 不逐字一致")
    if data.get("categoryId") != "06-ContentCreative":
        warn(f"categoryId 非 06-ContentCreative: {data.get('categoryId')}")
    if data.get("expertType") == "team":
        dn = data.get("displayName", {}); prof = data.get("profession", {})
        if dn.get("zh") != prof.get("zh") or dn.get("en") != prof.get("en"):
            err("Team profession 必须与 displayName 一致（官方 validate_expert 要求）")

    # 头像
    avatars_dir = ROOT / "avatars"
    top_avatar = data.get("avatar")
    if not top_avatar or not (ROOT / top_avatar).is_file():
        err(f"顶层 avatar 不存在: {top_avatar}")
    for m in members:
        av = m.get("avatar")
        if not av or not (ROOT / av).is_file():
            err(f"members[{m.get('id')}].avatar 不存在: {av}")
    pngs = sorted(avatars_dir.glob("*.png")) if avatars_dir.is_dir() else []
    if len(pngs) != len(members) + 1:
        err(f"avatars/*.png 数量({len(pngs)}) != 10")
    for p in pngs:
        raw = p.read_bytes()
        if raw[:8] != b"\x89PNG\r\n\x1a\n":
            err(f"{p.name} 非标准 PNG 签名")
            continue
        # 逐块结构校验：首块 IHDR、CRC 正确、末块 IEND 且无尾随字节
        pos, chunks, idat, broken = 8, [], b"", False
        while pos + 12 <= len(raw):
            ln = struct.unpack(">I", raw[pos:pos + 4])[0]
            typ = raw[pos + 4:pos + 8]
            chunk_data = raw[pos + 8:pos + 8 + ln]
            crc_bytes = raw[pos + 8 + ln:pos + 12 + ln]
            if len(chunk_data) != ln or len(crc_bytes) != 4 or (
                zlib.crc32(typ + chunk_data) & 0xFFFFFFFF
            ) != struct.unpack(">I", crc_bytes)[0]:
                err(f"{p.name} 数据块 CRC/长度异常 @ 偏移 {pos}（{typ.decode('latin1', 'replace')}）")
                broken = True
                break
            chunks.append((typ, chunk_data))
            if typ == b"IDAT":
                idat += chunk_data
            pos += 12 + ln
            if typ == b"IEND":
                break
        if broken:
            continue
        if not chunks or chunks[0][0] != b"IHDR":
            err(f"{p.name} 首块非 IHDR")
            continue
        if chunks[-1][0] != b"IEND" or pos != len(raw):
            err(f"{p.name} 容器结构异常：IEND 不在文件末尾（块 {len(chunks)} 个，解析消耗 {pos}/{len(raw)} 字节）")
            continue
        if len(chunks) < 3 or chunks[1][0] != b"eXIf" or b"AIGC" not in chunks[1][1]:
            err(f"{p.name} 缺少 AIGC 隐式标识（eXIf 块）")
        try:
            dec = zlib.decompress(idat)
            if len(dec) != 512 * (1 + 512 * 3):
                err(f"{p.name} IDAT 解压像素长度异常：{len(dec)}")
        except Exception as e:  # noqa: BLE001
            err(f"{p.name} IDAT 解压失败: {e}")
        w, h = struct.unpack(">II", raw[16:24])
        size = p.stat().st_size
        if (w, h) != (512, 512):
            err(f"{p.name} 尺寸 {w}x{h} 应为 512x512")
        if size > 512000:
            err(f"{p.name} 大小 {size} 字节超过 500KB")

    # skills
    for rel in ("SKILL.md", "INDEX.md"):
        if not (SKILL / rel).is_file():
            err(f"缺少 skills/webnovel-writing/{rel}")
    if (SKILL / "SKILL.md").is_file() and not (SKILL / "SKILL.md").read_text(encoding="utf-8").startswith("---\n"):
        err("skills/webnovel-writing/SKILL.md 必须以 YAML frontmatter 开头")
    if data.get("skills") != ["./skills/webnovel-writing"]:
        warn(f"skills 字段为 {data.get('skills')}")

    refs = sorted((SKILL / "references").glob("*.md")) if (SKILL / "references").is_dir() else []
    tpls = sorted((SKILL / "templates").glob("*.md")) if (SKILL / "templates").is_dir() else []
    scripts = sorted((SKILL / "scripts").glob("*.py")) if (SKILL / "scripts").is_dir() else []
    if len(refs) != 14:
        err(f"references 应为 14 份，实际 {len(refs)}")
    if len(tpls) != 8:
        err(f"templates 应为 8 份，实际 {len(tpls)}")
    if len(scripts) != 6:
        err(f"scripts 应为 6 个，实际 {len(scripts)}")
    for r in refs:
        txt = r.read_text(encoding="utf-8")
        if "资料来源与免责声明（不可删块）" not in txt:
            err(f"{r.name} 缺少「资料来源与免责声明（不可删块）」头部")
    return data


def check_cross_references() -> None:
    ref_names = {p.name for p in (SKILL / "references").glob("*.md")}
    tpl_names = {p.name for p in (SKILL / "templates").glob("*.md")}
    script_names = {p.name for p in (SKILL / "scripts").glob("*.py")}
    scan_files: list[Path] = []
    for sub in ("agents", "skills", "."):
        base = ROOT / sub
        if sub == ".":
            scan_files.extend(p for p in base.glob("*.md") if p.is_file())
        else:
            for ext in ("*.md", "*.py", "*.json", "*.yml", "*.yaml"):
                scan_files.extend(base.rglob(ext))
    ref_pat = re.compile(r"ref-[a-z0-9\-]+\.md")
    tpl_pat = re.compile(r"tpl-[a-z0-9\-]+\.md")
    py_pat = re.compile(r"[a-z_]+\.py")
    for f in scan_files:
        if ".github" in f.parts or f.name == "validate_repo.py":
            continue
        try:
            txt = f.read_text(encoding="utf-8")
        except Exception:  # noqa: BLE001
            continue
        for name in set(ref_pat.findall(txt)):
            if name not in ref_names:
                err(f"交叉引用无效: {f.relative_to(ROOT)} -> {name}")
        for name in set(tpl_pat.findall(txt)):
            if name not in tpl_names:
                err(f"交叉引用无效: {f.relative_to(ROOT)} -> {name}")
        if f.suffix == ".md":
            for name in set(py_pat.findall(txt)):
                if name.startswith(("chapter_", "payoff_", "foreshadow_", "de_ai_", "continuity_", "template_isolation_")):
                    if name not in script_names:
                        err(f"交叉引用无效: {f.relative_to(ROOT)} -> {name}")


def run_checks() -> None:
    # 隔离脚本
    iso = SKILL / "scripts" / "template_isolation_check.py"
    if iso.is_file():
        r = subprocess.run(
            [sys.executable, str(iso), str(SKILL / "templates"), "--json"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        try:
            out = json.loads(r.stdout)
            if not out.get("result", {}).get("pass"):
                err(f"template_isolation_check 未通过: {out.get('result', {}).get('hits')}")
        except Exception as e:  # noqa: BLE001
            err(f"template_isolation_check 输出无法解析: {e}; stdout={r.stdout[:200]}")
    else:
        err("缺少 template_isolation_check.py")

    # py_compile
    for p in sorted((SKILL / "scripts").glob("*.py")):
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as e:  # noqa: BLE001
            err(f"{p.name} 编译失败: {e}")
    # 清理 __pycache__
    cache = SKILL / "scripts" / "__pycache__"
    if cache.is_dir():
        import shutil
        shutil.rmtree(cache, ignore_errors=True)

    # 敏感信息扫描
    token_pat = re.compile(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|Bearer [A-Za-z0-9\-_.]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|password\s*[:=]|api[_-]?key\s*[:=])")
    phone_pat = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
    for f in ROOT.rglob("*"):
        if not f.is_file() or f.suffix not in (".md", ".json", ".py", ".yml", ".yaml", ".txt"):
            continue
        if ".git" in f.parts:
            continue
        try:
            txt = f.read_text(encoding="utf-8")
        except Exception:  # noqa: BLE001
            continue
        if token_pat.search(txt):
            err(f"疑似 Token/密钥: {f.relative_to(ROOT)}")
        for m in phone_pat.finditer(txt):
            if f.name == "validate_repo.py":
                continue
            # 视频 ID / 长数字串中的 11 位片段不算手机号：检查是否被更长数字包围
            s, e = m.span()
            if (s > 0 and txt[s - 1].isdigit()) or (e < len(txt) and txt[e].isdigit()):
                continue
            warn(f"疑似手机号: {f.relative_to(ROOT)} -> {m.group(0)}")

    # 旧口径残留
    for f in list((ROOT / "agents").glob("*.md")) + list(SKILL.rglob("*.md")):
        txt = f.read_text(encoding="utf-8")
        if "2026-09" in txt:
            err(f"旧日期口径 2026-09 残留: {f.relative_to(ROOT)}")


def main() -> int:
    check_plugin()
    check_cross_references()
    run_checks()

    print("=" * 56)
    print("webnovel-serial-team 仓库自检")
    print("=" * 56)
    if errors:
        print(f"\n[FAIL] {len(errors)} 项失败：")
        for e in errors:
            print("  -", e)
    else:
        print("\n[PASS] 全部硬性校验通过")
    if warnings:
        print(f"\n[WARN] {len(warnings)} 项提示：")
        for w in warnings:
            print("  -", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
