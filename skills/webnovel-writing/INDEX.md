<!-- SPDX-License-Identifier: AGPL-3.0-only -->

# 网文连载写作 · 全链路索引（INDEX）

本文件是 wnt- 专家团的"接线图"：问题入口 → 工作流 → 成员 → 模板 → 确定性脚本 → 参考库。

## 一、问题入口 → 工作流
| 用户说法特征 | 进入链路 | 说明 |
|---|---|---|
| 想写某题材/这题材能不能写 | 察风向 → 构波澜 | 题材卡先行 |
| 搭世界观/力量体系 | 筑乾坤 → 构波澜 | 先设定后接口 |
| 设计角色/群像 | 塑群像 → 织章人 | 声音表交接 |
| 要大纲/卷结构/爽点 | 构波澜 → 理伏笔 | ★曲线表不写钩子 |
| 写某一章 | 织章人 → 扣心弦 → 润辞章 | 位置与文本分离 |
| 觉得平淡/埋钩子 | 扣心弦 → 织章人回写 | ★钩子表不写强度 |
| 去 AI 味 | 润辞章 → 理伏笔复核 | 命中表脚本出 |
| 查伏笔/写崩没 | 理伏笔 → 派单 | 超期脚本出 |

## 二、工作流全链路映射
| 链路 | 成员顺序 | 模板序列 | 脚本 | 参考 |
|---|---|---|---|---|
| 立项链 | 察风向→筑乾坤→塑群像→构波澜 | tpl-genre-brief→tpl-world-bible→tpl-character-bible→tpl-plot-outline | payoff_interval, foreshadow_due, template_isolation_check | ref-categories-and-tags, ref-worldbuilding, ref-character-tropes, ref-plot-patterns, ref-source-index, ref-idea-material, ref-book-breakdown, ref-revision-workflow |
| 产出链 | 织章人→扣心弦→润辞章 | tpl-chapter-draft→tpl-hook-options→tpl-polish-table | chapter_wordcount, de_ai_scan, template_isolation_check | ref-de-ai-writing, ref-retention-hooks, ref-source-index, ref-idea-material, ref-book-breakdown, ref-revision-workflow |
| 校验链 | 理伏笔→派单 | tpl-continuity-ledger | foreshadow_due, continuity_check | ref-continuity-method, ref-de-ai-writing, ref-source-index, ref-revision-workflow |

> 全链路通用：ref-source-index.md 为所有成员的来源核验入口，任何手册方法的引用先查此表定三态标注。

## 二·补、新增参考库（4 份，手册方法论注入）
> 均为讲师观点／编者整理，非官方标准；检索/编制日期 2026-12-15；来源核验统一走 ref-source-index.md。来源 ID 为 V01–V26（视频）与 S1–S7（A级文章），两位零填充。

| 文件 | 用途 | 主责成员 | 使用注意 |
|---|---|---|---|
| ref-source-index.md | 手册来源核验索引 | 全体成员 | 引用方法前先定三态：有来源(VNN/SN+2026-12-15) 或【②编者整理·手册附录B.X｜非讲师原话】；口播数字降 D 级占位，禁升级为行业事实 |
| ref-idea-material.md | 灵感卡/素材管理与训练表 | wnt-genre-strategist（主）＋wnt-chapter-writer | 素材条目标来源/时效；训练表为②编者整理，非写作硬规范 |
| ref-book-breakdown.md | 拆书方法与拆书报告（六项） | wnt-genre-strategist＋wnt-chapter-writer | 只写方法化结论，禁抄完整案例原文；报告结论标三态 |
| ref-revision-workflow.md | 三轮改稿与连载复盘 | wnt-continuity-editor（主）＋wnt-prose-polisher＋wnt-genre-strategist | 三轮串行、上轮未清账不进下轮；对应 tpl-continuity-ledger 与 tpl-polish-table 附 A |

> 参考库总量 14 份：上文已列 4 份新增；另 10 份为 ref-glossary / ref-platform-norms / ref-categories-and-tags / ref-worldbuilding / ref-character-tropes / ref-plot-patterns / ref-de-ai-writing / ref-retention-hooks / ref-continuity-method / ref-hotspots-2026（完整清单见 SKILL.md 第三节；本索引"二、工作流全链路映射"已按链路列出常用参考）。

## 三、确定性脚本清单（6 个）
| 脚本 | 模式 | 输入 | 输出 | 公式类型 |
|---|---|---|---|---|
| chapter_wordcount.py | --init / --params / --json | 文本或文本文件 | 汉字/标点/英文词/数字/平台字符估算 | 区间计数+正则 |
| payoff_interval.py | --init / --params / --json | 爽点章号序列 | 间隔序列/均值/极值/预警 | 差分+均值 |
| foreshadow_due.py | --init / --params / --json | 当前章+伏笔清单 | 超期/临近/正常清单 | 章号差分 |
| de_ai_scan.py | --init / --params / --json | 文本+词表 | 命中表+千字密度 | 子串计数+归一化 |
| continuity_check.py | --init / --params / --json | 正文(分章)+称谓对照表 | 违例定位表+通过判定 | 集合差+定位 |
| template_isolation_check.py | 默认 / --json / --strict | templates/ 目录 | 两模板禁用字段命中报告 | 正则扫描 |

## 四、成员速查
| Agent ID | 名号 | 一句话边界 |
|---|---|---|
| wnt-team-lead | 主理 | 只编排与汇编，不代写专业结论 |
| wnt-genre-strategist | 察风向 | 管题材与卖点，不搭设定与大纲 |
| wnt-worldbuilder | 筑乾坤 | 管设定与力量体系，不写情节 |
| wnt-character-designer | 塑群像 | 管人设与声音，不管章稿 |
| wnt-plot-architect | 构波澜 | 管跨章节奏，★不生成章级钩子 |
| wnt-chapter-writer | 织章人 | 管正文，★只标钩子候选位置不写钩子文本 |
| wnt-hook-coach | 扣心弦 | 管单章钩子，★不做跨章强度打分 |
| wnt-prose-polisher | 润辞章 | 管文字，不改剧情/设定/钩子 |
| wnt-continuity-editor | 理伏笔 | 管一致性与派单，不改正文 |

## 五、数据纪律
三态标注 / 可复算 / 时效声明 / 不确定即留白 / 区分口径（详见 SKILL.md 第四节）

## 六、交付物通用要求
表格优先 / 不写空话 / 冲突显性化 / 禁止 LLM 造数 / {必填} 不可空
