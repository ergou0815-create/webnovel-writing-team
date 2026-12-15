---
name: webnovel-writing
description: "网文连载写作专家团的标准产出底座：题材/世界观/角色/情节/章稿/钩子/润色/伏笔 8 类交付物，统一套用 templates/ 的字段骨架，所有节奏与一致性结论由 scripts/ 的闭式公式脚本复算，所有写法参照 references/ 的锚点，工作链路见 INDEX.md。"
---
<!-- SPDX-License-Identifier: AGPL-3.0-only -->


# 网文连载写作 · 标准产出底座

本技能是 wnt- 专家团的"模板与算法底座"。8 名成员的专业产出必须套用 templates/ 对应结构；所有可量化结论（字数、爽点间隔、伏笔超期、AI 味命中、称谓一致性）必须由 scripts/ 计算；所有写法依据来自 references/。禁止成员心算报数、禁止 LLM 直接生成数字。

## 一、使用顺序（含触发条件）

### 1.0 触发条件
- 触发：用户要写/规划网文连载，或要题材研判、世界观设定、角色设定、情节大纲、章节初稿、章末钩子备选、去 AI 味润色、伏笔与一致性台账中的任一交付物。
- 不触发：非连载的单篇短文本创作、纯闲聊、与写作无关的话题（交由主理人截断并说明）。

### 1.1 判定任务类型 → 工作流
| 用户说法特征 | 进入链路 | 说明 |
|---|---|---|
| 想写某题材 / 这题材能不能写 | 察风向 → 构波澜 | 先题材卡，再大纲 |
| 要搭世界观 / 力量体系 | 筑乾坤 → 构波澜 | 设定先于情节接口 |
| 要设计角色 / 人群像 | 塑群像 → 织章人 | 声音表交给执笔 |
| 要大纲 / 卷结构 / 爽点安排 | 构波澜 → 理伏笔 | ★爽点曲线表禁写钩子 |
| 要写某一章 | 织章人 → 扣心弦 → 润辞章 | 钩子位置与文本分离 |
| 觉得平淡 / 要在哪里埋钩子 | 扣心弦 → 织章人回写 | ★钩子表禁写强度 |
| 去 AI 味 / 不像人写的 | 润辞章 → 理伏笔复核 | 命中表由脚本出 |
| 检查伏笔 / 有没有写崩 | 理伏笔 → 派单给对应成员 | 超期清单由脚本出 |

### 1.2 通用执行步骤
1. 判断任务类型 → 查 1.1 选链路
2. 读对应 references（每份带来源/时效/置信度，规范类标"以最新官方文本为准"）
3. 需要量化 → 跑 scripts/ 对应脚本（--init 生成参数模板 → 填参 → --params 计算）
4. 填 templates/ 对应模板（{必填} 不可留空，缺失写"待补"）
5. 交付前自检（第四节 10 条）＋ 隔离模板额外自检（4.1）

## 二、模板索引（8 套，与 8 成员一一对应）
| # | 模板文件 | 主责成员 | 用途 | 必跑脚本 |
|---|---|---|---|---|
| 1 | tpl-genre-brief.md | wnt-genre-strategist 察风向 | 题材卡 | — |
| 2 | tpl-world-bible.md | wnt-worldbuilder 筑乾坤 | 世界观设定集 | — |
| 3 | tpl-character-bible.md | wnt-character-designer 塑群像 | 角色设定集 | continuity_check.py（供读） |
| 4 | tpl-plot-outline.md ★A | wnt-plot-architect 构波澜 | 大纲 | payoff_interval.py、foreshadow_due.py、template_isolation_check.py |
| 5 | tpl-chapter-draft.md | wnt-chapter-writer 织章人 | 章稿 | chapter_wordcount.py、de_ai_scan.py |
| 6 | tpl-hook-options.md ★B | wnt-hook-coach 扣心弦 | 钩子备选 | template_isolation_check.py |
| 7 | tpl-polish-table.md | wnt-prose-polisher 润辞章 | 润色对照 | de_ai_scan.py、continuity_check.py |
| 8 | tpl-continuity-ledger.md | wnt-continuity-editor 理伏笔 | 一致性台账 | foreshadow_due.py、continuity_check.py |

## 三、参考资料（14 份，references/）
| 文件 | 内容 | 使用注意 |
|---|---|---|
| ref-glossary.md | 全团术语表 | 首次出现缩写给中文解释 |
| ref-platform-norms.md | 平台规范索引 | 以最新官方文本为准 |
| ref-categories-and-tags.md | 网文类目与标签 | 类目判定以平台最新官方文本为准 |
| ref-worldbuilding.md | 世界观与力量体系写法 | 区分"设定事实"与"假设估算" |
| ref-character-tropes.md | 角色原型与人设要素 | 原型为参考，不得当圣经 |
| ref-plot-patterns.md | 卷结构与爽点节奏模式 | ★只描述跨章节奏，第六节与钩子参考互为镜像声明 |
| ref-de-ai-writing.md | 去 AI 味写法清单 | 织章人+润辞章共用同一份，禁止分叉 |
| ref-retention-hooks.md | 钩子类型与植入位置 | ★只描述单章钩子，第五节镜像声明 |
| ref-continuity-method.md | 伏笔清单与矛盾定位方法论 | 理伏笔专用；承载事件ID/钩子ID/伏笔ID 三 ID 契约 |
| ref-hotspots-2026.md | 市场热点占位 | 察风向可选引用，带检索日期 |
| ref-source-index.md | 手册来源核验索引（视频 V01–V26／文章 S1–S7 及 B/Z/X/W 级） | 全体成员引用任何手册方法前先查此表：标"有来源(VNN/SN+2026-12-15)"或"【②编者整理·手册附录B.X｜非讲师原话】"；口播数字降 D 级占位，禁当事实 |
| ref-idea-material.md | 灵感卡与素材管理（含训练表） | wnt-genre-strategist 主用＋wnt-chapter-writer；素材条目须标来源/时效，训练表为②编者整理 |
| ref-book-breakdown.md | 拆书方法与拆书报告（六项：定位/主线循环/人物/桥段技法/评价/行动计划） | wnt-genre-strategist＋wnt-chapter-writer；拆书结论为②编者整理／有来源，禁抄案例原文，只写方法化结论 |
| ref-revision-workflow.md | 三轮改稿与连载复盘（结构轮→场景人物轮→句子情绪轮） | wnt-continuity-editor 主用＋wnt-prose-polisher＋wnt-genre-strategist；三轮串行，上轮未清账不进下轮 |

## 四、数据纪律（铁律）
1. **三态标注**：每个数字必须属于 ①有来源（标来源+检索日期）②用户提供 ③假设/估算（显式标注）；无第四态。
2. **可复算**：字数、爽点间隔、伏笔超期、AI 味命中、称谓一致性必须附脚本命令与原始 JSON 输出。
3. **时效声明**：平台规范、类目红线、审核周期类信息标注检索日期 + "以最新官方文本为准"。
4. **不确定即留白**：无法核实的写"待补/待核实"，不得填看似合理的数。
5. **区分口径**：字数统计区分"汉字数/英文词数/平台字符数（估算）"；爽点间隔与钩子表口径物理隔离。
6. **禁止 LLM 造数**：脚本内不得调用任何大模型；LLM 只做定性建议，不产出数字。
7. **AI 生成标注**：AI 生成的正文/设定需标"AI 生成"。

## 五、测算脚本（6 个，纯 Python 3.8+ 标准库 / 闭式 / 无 LLM / 无网络）
统一 CLI 契约：`--init <PATH>` 生成参数模板 → `--params <PATH>` 读参 → `--json` 机器可读输出。
统一输出结构：`{"mode", "inputs", "formulas[]", "result", "notes[]"}`。
| 脚本 | 命令示例 | 公式类型 |
|---|---|---|
| chapter_wordcount.py | `python chapter_wordcount.py --params p.json --json` | Unicode 区间计数 + 正则分词 |
| payoff_interval.py | `python payoff_interval.py --params p.json --json` | 差分序列 + 均值/极值 |
| foreshadow_due.py | `python foreshadow_due.py --params p.json --json` | 章号比较 + 超期差分 |
| de_ai_scan.py | `python de_ai_scan.py --params p.json --json` | 子串计数 + 归一化密度 |
| continuity_check.py | `python continuity_check.py --params p.json --json` | 集合差 + 定位 |
| template_isolation_check.py | `python template_isolation_check.py templates/ --json` | 禁用字段正则扫描 |

## 六、输出自检清单（交付前 10 条 + 隔离 1 条）
- [ ] 结论先行：开头 3 行给核心判断
- [ ] 数字三态：每个数字有来源/用户/估算之一
- [ ] 可复算：量化结论附脚本命令与输出
- [ ] 时效声明：规范类标检索日期 + 以官方最新为准
- [ ] 不确定留白：缺失写"待补"
- [ ] 口径区分：字数/爽点/钩子口径不混
- [ ] 表格优先、不写空话
- [ ] 冲突显性化（取舍写进专章）
- [ ] 首次出现缩写给中文解释
- [ ] 简体中文、AI 生成标"AI 生成"
- [ ] ★6.1 隔离自检：`template_isolation_check.py templates/` 全绿，两个隔离模板禁用字段 0 命中

### 6.1 隔离模板物理隔离说明（硬性验收点）
- ★模板 A `tpl-plot-outline.md` 爽点曲线表：严格 4 列（章区间/类型/强度1-5/间隔估算），禁用字段名"钩子/悬念/收尾句/章末/期待感"，强度枚举内无"悬念/钩子"。
- ★模板 B `tpl-hook-options.md` 备选钩子表：严格 5 列（类型/植入位置/预期反应/下章接口/风险），禁用字段名"章区间/强度/爽点强度/爽点类型/间隔估算"。
- `template_isolation_check.py` 三道保险：①路径隔离（源码无 references 访问路径）②段落隔离（只扫两个表标题之间）③行隔离（只扫 `|` 开头的表格数据行）；禁用声明段用 `<!-- ISOLATION-WHITELIST-BEGIN/END -->` 包裹豁免。

## 七、交付物通用要求 + 输出契约
- 表格优先 / 不写空话 / 冲突必显性化 / 禁止 LLM 造数 / {必填} 不可空
- 脚本 JSON 输出契约（必备字段）：`{"mode":"...", "inputs":{...}, "formulas":["..."], "result":{...}, "notes":["..."]}`
- 模板待补字段统一集中在末尾「待补清单」段落，禁止散落正文。
