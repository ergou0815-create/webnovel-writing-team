<!-- SPDX-License-Identifier: AGPL-3.0-only -->

# 头像目录 · 生成规范与提示词（10 张）

> **状态：10 张已全部生成并校验通过（2026-12-15）。** 实测 10/10 合规：PNG、512×512、单张 ≤500KB，块结构完整（IHDR→eXIf→IDAT→IEND，CRC 正确、无尾随字节），均含 AIGC eXIf 隐式标识。
> 本目录 10 张图均为 **AI 生成（人工智能生成合成内容）**，原创虚构角色；prompt 明确 "original fictional character not based on any real person / no celebrity likeness / no real person portrait / no brand logos"，不含第三方素材。对外发布时请显式标注"AI 生成"。
> 文件：team.png + 9 张 `wnt-{role}.png`，与 plugin.json 的 `avatar` 与 `members[].avatar` 路径逐一对齐。
> `wnt-prose-polisher.png` 于 2026-12-15 按原提示词重新生成（405.4KB，结构完整、含 AIGC 隐式标识）；此前为压体积移除 eXIf 导致容器损坏的版本已弃用——**保留 AIGC 元数据优先于压体积**。
> 10 张均为虚构角色生成图，不指向任何真实人物；因风格或构图偶然与某真人/某既有形象相似纯属巧合，权利人可通知删除。

## 统一色板
主色 墨蓝 #2B3A67 / 辅色1 鎏金 #D4A017 / 辅色2 青碧 #3E8E9E / 背景 米白 #F5F0E6；每位只换主色明度。

## 六约束英文固定串 U（代入每位提示词）
`semi-realistic comic illustration style, flat shading with slight hard shadows, centered half-body composition with head about 45% of frame, subtle neutral cream gradient background, three-quarter front view with main light from upper-left and unified color temperature, unified palette (primary ink-blue #2B3A67 / #D4A017 / #3E8E9E, cream background), one signature prop per character, original fictional character not based on any real person, 512x512 PNG, single file under 500KB.`

## 10 张逐张提示词

| 文件名 | 提示词 |
|---|---|
| team.png | `A minimalist team emblem on a subtle cream-to-ink-blue gradient background, semi-realistic comic illustration style, flat shading with slight hard shadows, centered composition, a stylized golden quill pen crossing an open book wrapped by a small serial-link ribbon, no human figures, unified palette: primary ink-blue #2B3A67 with accents gold #D4A017 and teal #3E8E9E, clean vector-crest aesthetic, 512x512 PNG, under 500KB, no likeness of any real person, no celebrity portrait.` |
| wnt-team-lead.png | `Half-body portrait of a 40-year-old East Asian male chief editor-in-chief, calm authoritative yet approachable expression, holding a golden quill pen and a rolled manuscript, ` + U + ` with primary ink-blue at 100% value.` |
| wnt-genre-strategist.png | `a 32-year-old East Asian female market analyst, sharp curious gaze, holding a compass over a trend chart,` + U + ` (ink-blue +10% value).` |
| wnt-worldbuilder.png | `a 35-year-old East Asian male architect, thoughtful distant look, holding a miniature globe with floating elemental runes,` + U + ` (ink-blue -10% value).` |
| wnt-character-designer.png | `a 30-year-old East Asian female designer, warm observant smile, holding theatre masks in two tones,` + U + ` (ink-blue +5% value).` |
| wnt-plot-architect.png | `a 38-year-old East Asian male strategist, focused expression, holding an unfolded route-map scroll,` + U + ` (ink-blue -5% value).` |
| wnt-chapter-writer.png | `a 29-year-old East Asian female writer, immersed determined look, holding a silver-blue fountain pen,` + U + ` (ink-blue 100% value).` |
| wnt-hook-coach.png | `a 33-year-old East Asian male coach, playful intense gaze, holding a stylized fishing hook with a glowing thread,` + U + ` (ink-blue +15% value).` |
| wnt-prose-polisher.png | `a 31-year-old East Asian female editor, refined gentle smile, holding a slim polishing wand with sparkles,` + U + ` (ink-blue -15% value).` |
| wnt-continuity-editor.png | `a 36-year-old East Asian male editor, meticulous scrutinizing look, holding a magnifying glass over a puzzle piece,` + U + ` (ink-blue 100%, neutral cool tone).` |

## 生成后校验
```bash
python .github/scripts/validate_repo.py
# 判据：10 张均为 512×512、≤512000 字节，逐块校验 IHDR→eXIf→IDAT→IEND、CRC 正确、IEND 在文件末尾、含 AIGC 标识、IDAT 可解压
# 另可跑平台 avatar_spec.py（若可用）核对 total_files==10 / dimensions / size_bytes
```
