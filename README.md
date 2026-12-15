<!-- SPDX-License-Identifier: AGPL-3.0-only -->

# 网文写作专家团 · webnovel-serial-team

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![WorkBuddy Expert Team](https://img.shields.io/badge/WorkBuddy-Expert%20Team-2B3A67.svg)](#)

> 1 位主理人 + 8 位成员，覆盖「题材 → 世界观 → 人设 → 大纲 → 执笔 → 钩子 → 润色 → 一致性校对」八环节的网文连载写作专家团。
> 支持番茄 / 起点双平台定制（按平台出版本，非一稿两投）；内置 14 份参考库、8 套模板、6 个确定性校验脚本。
> 形态：WorkBuddy 专家团插件（`expertType: "team"`，类目 `06-ContentCreative`）｜版本 1.0.0｜更新 2026-12-15

> 注：专家唯一标识（plugin.json `name`）为 **`webnovel-serial-team`**（原 `webnovel-writing-team` 在专家市场被占用）；GitHub 仓库路径沿用 `ergou0815-create/webnovel-writing-team`，两者互不影响。

## 快速开始（GitHub）

**方式一：作为 WorkBuddy 专家团使用**
1. `git clone` 本仓库，或从 Releases 下载 `webnovel-serial-team-v1.0.0.zip`
2. 在 WorkBuddy 的「专家」入口导入该插件包
3. 选中「网文写作专家团」，首句可直接点示例问题：「我想写一部网文，帮我做题材市场定位、世界观和人设，并给出完整开书方案」

**方式二：本地校验（纯 Python 标准库，无第三方依赖）**
- `python .github/scripts/validate_repo.py` — 仓库自检（plugin.json / 四锚点 / 成员 / 头像 / 参考库 / 交叉引用 / 隔离脚本 / 敏感信息）
- `python skills/webnovel-writing/scripts/template_isolation_check.py skills/webnovel-writing/templates/ --json`
- `.github/workflows/validate.yml` 已配置，push / PR 自动运行

> 交付日期：2026-12-14｜最近更新：2026-12-15（检索日期联网实测；双平台适配；手册方法论注入 10→14 参考库＋模板升级）
> 面向用户：网文连载作者（番茄/起点等平台日更作者）＋工作室写手＋责编＋新人
> 时效：平台规范类以最新官方文本为准（2026-12-15 实测核对）；references 内检索日期已实测填入。
> 许可：AGPL-3.0-only（见 [LICENSE](LICENSE)、§13 与 [NOTICE.md](NOTICE.md)）；手册来源与数据纪律见 §11–§12。

## 0. 结论先行
- 交付物：1 主理人 + 8 成员专家团，覆盖题材→世界观→人设→大纲→正文→钩子→润色→一致性八环节。
- 一致性校验：设计态 8 阶段全绿、12 条清单 + 2 加分项通过；6 个确定性脚本已实测运行通过。
- 合规结论：有条件通过；放行条件 B1（AI 标注写入输出契约）/ B2（反范围 8 条逐 agent 落禁止越界）已满足；B4（references 检索日期实测填入）已于 2026-12-15 联网实测完成。
- 交付状态：**打包前阻断项已全部清零**——author 已填（ErGou）、10 张头像已生成并校验 10/10 合规、检索日期已实测填入。已通过官方规范校验，可直接导入使用。

## 1. 目录结构
```
webnovel-serial-team/
├── .codebuddy-plugin/plugin.json      # 配置入口（name=plugin=webnovel-serial-team, expertType=team）
├── settings.json                      # agent=wnt-team-lead（四处锚点之一）
├── README.md                          # 本文件
├── LICENSE                            # GNU AGPL-3.0-only 许可证全文
├── NOTICE.md                          # 授权范围 / 第三方来源 / 商标 / AI 生成说明
├── CHANGELOG.md                       # 变更记录
├── .github/                           # CI 与仓库自检
│   ├── workflows/validate.yml         # push/PR 自动校验
│   └── scripts/validate_repo.py       # 仓库自检脚本（纯标准库）
├── agents/                            # 9 个 Agent 定义（主理人 + 8 成员）
│   ├── wnt-team-lead.md               # 主理人（role=lead, maxTurns=200）
│   ├── wnt-genre-strategist.md        # 察风向（题材市场, 50）
│   ├── wnt-worldbuilder.md            # 筑乾坤（世界观, 50）
│   ├── wnt-character-designer.md      # 塑群像（人设, 50）
│   ├── wnt-plot-architect.md          # 构波澜（大纲, 60）
│   ├── wnt-chapter-writer.md          # 织章人（执笔, 80）
│   ├── wnt-hook-coach.md              # 扣心弦（钩子, 80）
│   ├── wnt-prose-polisher.md          # 润辞章（润色, 80）
│   └── wnt-continuity-editor.md       # 理伏笔（一致性, 80）
├── avatars/                           # 10 张 PNG（见 avatars/README.md 提示词；512×512 ≤500KB）
│   └── README.md                      # 生成规范与逐张提示词
└── skills/webnovel-writing/
    ├── SKILL.md                       # 技能底座（7 段 + 隔离说明）
    ├── INDEX.md                       # 全链路接线图
    ├── templates/                     # 8 个模板（与 8 成员一一对应）
    │   ├── tpl-genre-brief.md / tpl-world-bible.md / tpl-character-bible.md
    │   ├── tpl-plot-outline.md  ★隔离A / tpl-chapter-draft.md
    │   ├── tpl-hook-options.md  ★隔离B / tpl-polish-table.md / tpl-continuity-ledger.md
    ├── references/                    # 14 份参考库（均含来源/时效/置信度/假设标注）
    │   ├── ref-glossary.md / ref-platform-norms.md（全团共用）
    │   ├── ref-categories-and-tags / ref-worldbuilding / ref-character-tropes /
    │   │   ref-plot-patterns / ref-de-ai-writing / ref-retention-hooks /
    │   │   ref-continuity-method / ref-hotspots-2026
    │   └── 【手册方法论注入·新增4】ref-source-index（来源核验/源ID V01-V26+S1-S7+B级7篇）
    │       ref-idea-material（灵感素材/脑洞/验证卡/附录E训练表）/
    │       ref-book-breakdown（拆书六项七步+报告模板）/ ref-revision-workflow（三轮改稿+连载复盘）
    └── scripts/                       # 6 个确定性脚本（纯标准库/闭式/无LLM无网络）
        ├── chapter_wordcount.py       # 章节字数统计
        ├── payoff_interval.py         # 爽点间隔核算
        ├── foreshadow_due.py          # 伏笔超期检测
        ├── de_ai_scan.py              # 去 AI 味特征词扫描
        ├── continuity_check.py        # 称谓一致性比对
        └── template_isolation_check.py# 隔离模板机械校验（★硬性验收点）
```

## 2. 成员阵容
| Agent ID | 名字 | 职业 | 核心职责（原子边界） |
|---|---|---|---|
| wnt-team-lead | 提纲领 | 网文总编 | 路由/中转/冲突裁决/汇编；不代写专业产出 |
| wnt-genre-strategist | 察风向 | 题材市场分析师 | 品类映射/爽点雷点/市场研判；不搭设定大纲 |
| wnt-worldbuilder | 筑乾坤 | 世界观架构师 | 力量体系五件套/势力格局；不写情节 |
| wnt-character-designer | 塑群像 | 人设关系设计师 | 人设五要素/关系网/称谓声音表；不管章稿 |
| wnt-plot-architect | 构波澜 | 剧情架构师 | 卷结构/爽点曲线/因果链；★不生成章级钩子 |
| wnt-chapter-writer | 织章人 | 章节执笔 | 章稿/去 AI 味自检；★只标钩子候选位置 |
| wnt-hook-coach | 扣心弦 | 钩子留存教练 | 章级钩子 3 备选；★不做跨章强度打分 |
| wnt-prose-polisher | 润辞章 | 文笔润色师 | 去 AI 味/句式节奏；不改剧情设定钩子 |
| wnt-continuity-editor | 理伏笔 | 连载一致性校对 | 伏笔清单/矛盾定位；不改正文 |

## 3. 工作流（主理人 7 个预设 Workflow）
| 工作流 | 触发 | 输出 |
|---|---|---|
| W1 完整连载开书包 | "开新书/全套设定大纲" | 题材卡+设定集+人设集+大纲爽点表+样章+三审校报告 |
| W2 卡文急救 | "卡文/断更边缘" | 结构解法+支线+钩子+续写段落 |
| W3 爽点节奏诊断 | "节奏平/追读掉了" | 爽点曲线表+掉追读预警+钩子 |
| W4 单章打磨 | "改这章/去 AI 味" | 润色对照表+一致性核对+钩子 |
| W5 设定崩坏排查 | "设定写崩/前后矛盾" | 矛盾表+修订建议 |
| W6 题材市场定位 | "选什么题材/读者是谁" | 题材定位卡+差异化切口 |
| **W7 双平台定制**（默认双投） | "番茄起点都投"/"出双平台版本" | 双平台适配表+两版爽点曲线+两版钩子+两版章稿+独家风险提示 |

物理连接星形（成员零直连、全部经主理人中转）；逻辑拓扑＝主线流水线 + 审校并行扇出；8 阶段 SOP（P0 解构→P7 汇编），每阶段原文传递、禁止摘要。

## 4. 关键字段（plugin.json 摘选）
- `name` = `plugin` = `webnovel-serial-team`；`expertType` = `team`；`categoryId` = `06-ContentCreative`。
- 四处锚点逐字一致：`settings.json.agent` = `plugin.json.agentName` = `teamInfo.leadAgent` = `wnt-team-lead.md` frontmatter `name` = `wnt-team-lead`。
- `agents[]` 9 条均带 `./`；`members.length` = 9 = 1 + `teamInfo.memberAgents.length`(8)；`role:"lead"` 唯一。
- `tags` 3（网文创作/小说写作/连载更新）；`quickPrompts` 3；`defaultInitPrompt` == `quickPrompts[0]`（zh/en 逐字一致）。
- `displayName` = `profession` = 网文写作专家团 / Web Novel Writing Team（官方校验器要求 Team 两者一致）；`homepage` = GitHub 仓库；`license` = AGPL-3.0-only。
- `displayDescription.zh` = "网文写作专家团由9位专家分八环节协作，覆盖选题、设定、执笔到校对，番茄起点双平台定制完整连载稿"（含标点 47 字，落 40-50 区间；体现双平台卖点）。
- `quickPrompts[2]` 已改为双平台定制场景（第 0 条与 defaultInitPrompt 逐字一致不受影响）。
- `author.name/email` 已填：ErGou / ergou0815-create@users.noreply.github.com。

## 5. 确定性脚本实测（本机 Python 3.13，2026-12-14 实测）
| 脚本 | 实测结果 |
|---|---|
| 语法检查（py_compile 全 6 个） | 通过 |
| chapter_wordcount | 汉字/标点/英文词/数字分列计数正确 |
| payoff_interval | 间隔[4,4,6]、均值4.67、密度0.214 正确；阈值由用户填 |
| foreshadow_due | 已回收不报超期、F001 超期10章、F002 临近 正确 |
| de_ai_scan | 命中表+千字密度正确；词表用户提供 |
| continuity_check | 违例定位到第2章 正确 |
| template_isolation_check | 当前两模板全绿（0 命中）；strict 模式 exit 0；白名单不自我误报 |
| 参数鲁棒性（非递增章号） | 正确报错 exit 1 |
> 以上为真实运行输出；脚本全部纯 Python 标准库、无 LLM、无网络、阈值不内置行业基准。

## 6. 合规与一致性
- 合规（审律）：有条件通过；类目 06 触发 4 条边界（AI 标注/不仿冒名人肖像/内容审核/未授权素材）均可规避；Token 扫描设计态零命中。
- 放行条件：**B1** AI 生成标注写入主理人终稿输出契约与 chapter-writer 输出规范（已落实）；**B2** 反范围 8 条逐 agent 落"禁止越界"（已落实）；**B4** 10 份 references 检索日期实测（✅ 2026-12-15 完成，见下节）。
- 一致性（核检）：设计态 12 条 + 2 加分项全通过；三处必查点（断链 ref-continuity-method / 隔离链双正则 / 路径口径分层）已闭合。

## 7. 冲突与取舍（主理人裁决留档）
| 冲突点 | 裁决 | 牺牲指标 | 补偿 |
|---|---|---|---|
| 7 人精简 vs 9 人完整 | 9 人完整 | 轻量性 | 审校三维 P5 并行扇出抵消耗时；主理 maxTurns 200 |
| 构波澜爽点曲线 vs 扣心弦章级钩子 | 字段物理隔离 | 单表信息密度 | 双正则 template_isolation_check 机械拦截 |
| 展示文案"可上架"歧义 | 改"结构完整的连载稿" | 无（字数不变） | 消除保证上架误读，审核风险降低 |
| **单平台 vs 双平台（用户明确双投）** | **双平台定制、按平台出版本（非一稿两投）** | 统一调性/单次产出效率 | 复用同一题材+设定底座，察风向出双平台适配表、构波澜出两版爽点曲线、扣心弦出两版钩子；显式提示独家同签风险 |
| 引用文件断链（理伏笔） | 定名 ref-continuity-method.md | 无 | 匠术/知辑逐字对齐，10 份清单齐备 |
| 路径口径（wnt-/包名/暂存目录） | 包内相对路径为准 | 无 | plugin.json 不出现外层目录名 |

## 8. 安装与使用

- **导入**：在 WorkBuddy 的「专家·技能·连接器 → 专家 → 我的专家」导入本专家团（或使用分发的插件包）即可召唤使用。
- **零依赖**：`skills/webnovel-writing/scripts/` 的 6 个脚本仅使用 Python 标准库，离线运行，无网络请求、无第三方依赖。
- **官方校验**：`validate_expert.py` → Expert package is valid；上传包 `dist/webnovel-serial-team.zip`（56 文件 / 顶层 `webnovel-serial-team/`）。

### 8.1 权限与依赖声明

- **无外部依赖**：本专家团不依赖任何 MCP 服务、连接器或第三方接口（`plugin.json` 未声明 `dependencies`）。
- **无凭据收集**：不索取、不读取、不记录任何账号凭据（账号、密码、验证码、Token、Cookie 等），不发起任何外部账户操作或权限申请。
- **数据边界**：仅处理你在对话中主动提供的文本、文件与指令；不收集通讯录、精确定位、设备标识、生物特征或产品外浏览记录。
- **离线运行**：全部校验脚本为纯本地计算（封闭公式、标准库），结果由脚本复算，不依赖网络。

> 对照平台专家说明：专家本身不主动获取系统权限，仅处理您主动提供的对话与上传文件；只有配备 Skill / MCP 时才会在用户许可下间接访问文件或外部服务。本专家团无 MCP / 连接器配置、无额外权限需求。

## 9. 待用户提供的信息（打包已不阻塞，以下是可选优化）
- 平台侧重 ✅ 已明确：**番茄 + 起点双投**，已落为 W7 双平台定制工作流（共享题材/设定底座，按平台出版本，显式提示独家同签风险）。
- 主类型聚焦、是否既有资产需继承——影响后续精细化，非交付阻断项。
- 已完成项：author（ErGou/ergou0815-create@users.noreply.github.com）、10 张头像、检索日期实测、双平台适配。

## 10. 检索日期实测记录（2026-12-15）
四份时效敏感文件已联网核对并填入真实检索日期，共落入 8 条官方/权威来源：
- **AI 标识办法**（ref-platform-norms）：国信办通字〔2025〕2号，四部门 2025-03-07 印发、**2025-09-01 施行**，配套 GB 45438-2025。原文 cac.gov.cn/2025-03/14/c_1743654684782215.htm；发布说明 gov.cn/.../content_7014283.htm。
- **平台字数门槛**（ref-platform-norms）：番茄签约 2万/5万/8万字节点、长篇连载≥8万字（fanqienovel.com 作家专区）；起点自主签约正文满 10 万字、6000 字编辑交叉审读（write.qq.com/about/copyright.html）。
- **行业规模/题材分布**（ref-categories-and-tags）：《2025 中国网络文学蓝皮书》——作品超 3300 万部、读者 5.25 亿、营收约 490 亿、现实题材近 200 万部、微短剧改编授权约 9000 部（同比+463%）。PDF 与 China Writer 报道链接已入档。
- **热点条目**（ref-hotspots-2026）：短篇潮流兴起、IP 转化前移、00 后成创新主力、平台反同质化治理——4 条均带来源与检索日期。
- 其余 6 份通用方法论文件标注"检索日期：不适用（无外部时效来源）"，符合数据纪律。
> 严格遵循三态标注：查到官方来源的填实测日期，方法论类填不适用，仍未查证的题材级热度保留"待用户提供/待核实"，未编造任何日期。

## 11. 手册方法论注入（2026-12-15）

> 素材：《从灵感到追读：网络小说创作全流程实战手册》（用户整理，26 节抖音课精编 × 多平台补光，0.3MB）
> 性质：**二手教研整理，非官方标准、非逐字稿、非授权出版物**；三层信息标注＋A/B 级来源分级原样继承。

### 11.1 注入结果
| 项 | 注入前 | 注入后 |
|---|---|---|
| references | 10 份 | **14 份**（新增 ref-source-index / ref-idea-material / ref-book-breakdown / ref-revision-workflow） |
| 充实 references | — | 7 份增补"手册注入"段落（worldbuilding/character-tropes/plot-patterns/retention-hooks/de-ai-writing/categories-and-tags/glossary） |
| templates | 8 份 | 仍 8 份，6 份增补"附A"字段（卖点验证卡/规则例外表/三层目标与配角功能表/四层大纲与事件因果卡/三轮改稿） |
| SKILL / INDEX | 10 份参考 | 14 份登记 + "二·补"新增参考库节 |
| agents | — | 9 份"参考"行补入新增 references 引用（含 ref-source-index 来源入口） |
| 脚本 | 6 个 | 不变；隔离脚本实测 pass=true 0 命中 |

### 11.2 数据纪律（注入全程遵守）
- **三层信息标注**（①视频口播讲师观点 ②编者整理/模板 ③多平台补光）与**三态**（有来源/用户提供/假设估算）**双轴正交**，不互相覆盖。
- **来源分级**：A 级 7 篇（全文核读）／**B 级 7 篇**（仅索引摘要、未核全文——不扩写、不升 A 级）；每条观点带源 ID（V01–V26／S1–S7／B 级 7 篇）。
- **口播数字全降 D 级占位**（男频 14 类、书量、月票、平台调性、短剧节奏、付费短篇字数分界），不覆盖 ref-platform-norms 的 2026-12-15 官方实测数据。
- **版权**：只注方法论框架，不注逐字口播/时间码/完整案例原文/S1–S7 全文；B 级零复制；真人同人/授权提示原样保留。
- **脱敏**：账号只记平台公开主名"寒露小记"作溯源（"第三方公开账号，非本团背书、无合作或授权"）；不转录其昵称后缀引流话术、不使用其头像标识、不写主页简介/联系方式；26 条抖音 URL 与 A/B 级 URL 保留；发布日/时长未核实处已标"待核实"。
- 14 份 references 顶部统一含"资料来源与免责声明（不可删块）"。

### 11.3 合规裁决（主理人）
| 事项 | 裁决 |
|---|---|
| 检索日期口径 | 统一 **2026-12-15**（审律自纠撤回 2026-09，B 级篇数由 8 改 7） |
| B.8 三十天训练表 | 作 `ref-idea-material.md` 附录 E 保留，标"E 级·编者设计·非视频原话·非交付契约" |
| 注入后合规复验 | 审律按 C1–C5 定向复验（见 §12 终检） |

## 12. 注入后终检（2026-12-15）

| 校验方 | 结论 | 关键结果 |
|---|---|---|
| 审律（合规复验） | **通过** | C1–C5 全部通过；0 阻断、0 必改；2 条可选建议（glossary 体例、来源锚点注记） |
| 审律（二次复核 · 第三方账号名/署名） | **通过** | 侵权 0 阻断；数据纪律 4 项已修（撤回无据发布日/时长、标标题缩写、删昵称后缀引流话术、纠正平台误称）；M1–M6 加固已落地 |
| 核检（一致性终检） | **通过（可打包）** | 12 条一致性清单 12/12 通过；2 加分项通过；`expert_quality_score` 100/100 A 级；隔离脚本 0 命中；交叉引用 0 无效 |

**核检实测（真实运行）**：
- `team_spec_check.py .` → 14/14 ✅ 通过，失败 0
- `avatar_spec.py avatars/` → 10/10 合规（512×512，≤500KB）
- `template_isolation_check.py templates/ --json` → `pass=true`、`hits=[]`
- 6 个脚本 `py_compile` 全通过；`chapter_wordcount`/`payoff_interval`/`foreshadow_due`/`de_ai_scan`/`continuity_check` 抽测输出符合闭式公式
- `expert_quality_score.py . --security-check` → 100/100 A 级

**建议项处理**（核检 6 条，已修 4 条、留档 2 条）：
| # | 项 | 处置 |
|---|---|---|
| S1 | README 中 author 仍写"待用户提供" | ✅ 已改为"已填：ErGou / ergou0815-create@users.noreply.github.com" |
| S3 | INDEX 未列旧 3 份参考 | ✅ 已补"参考库总量 14 份"说明行 |
| S4 | "E 级"未在源 ID 编码规则登记 | ✅ ref-source-index §一 已补 E 级定义 |
| S5 | tpl-genre-brief 燃点强度口径可能与爽点曲线混淆 | ✅ 已加边界声明（仅供选题排序，正式强度以 tpl-plot-outline 为准） |
| S2 | 目录名 `novel-writing-team` ≠ 包名 `webnovel-serial-team` | 📌 打包时注意：zip 顶层请命名为 `webnovel-serial-team/`（见 §8） |
| S6 | `prompt_scaffold.py --check` 因主理人 H2 带中文编号报 4 段缺失 | 📌 脚本口径误报（四段内容齐全）；不改也不影响平台解析 |

**打包提醒（S2）**：建议 `mv novel-writing-team webnovel-serial-team` 后再 zip，使 zip 顶层目录与 plugin name 一致；或打包时手动指定顶层名。

**官方规范校验（2026-12-15）**：`validate_expert.py` → ✅ Expert package is valid；修复项：10 份 md 的 frontmatter 前置（SPDX 移至 frontmatter 后）、Team profession=displayName、displayDescription.zh 对齐 47 字、补 homepage/license。

**文件质量整改（2026-12-15）**：按平台驳回意见，已移除 README 中面向开发者的操作指引，改为使用者向「安装与使用」；新增 §8.1「权限与依赖声明」（无 MCP/连接器依赖、无凭据收集、数据边界、离线运行）。

## 13. 许可与权属（AGPL-3.0-only）

本仓库以 **GNU AGPL-3.0-only** 发布，许可证全文见 [LICENSE](LICENSE)；授权范围边界、第三方来源与商标、AI 生成说明见 [NOTICE.md](NOTICE.md)。

- **你的产出归你**：依 AGPL-3.0 第 2 条，运行本包所得的输出，仅当其内容本身构成 covered work 时才适用该许可。你用本团产出的选题、设定、大纲、章稿**不构成 covered work**，不适用 AGPL-3.0，不要求你开源或再许可。本团不对你的稿件主张任何权利。
- **使用与修改**：可自由使用、修改、分发；分发修改版须以 AGPL-3.0 同许可发布并注明改动；如把修改版作为网络服务提供给远程用户且该版本支持远程交互，须按 §13 向这些用户提供对应源码（本仓库已公开全部源码，未修改直接使用无额外义务）。
- **版权与署名**：再分发时保留本许可与版权声明；AI 生成内容按平台规则显式标注。
- **范围边界**：平台规则数字、来源标题/链接、视频标题/ID 等事实性信息不在许可范围；平台规则以官方最新文本为准（检索 2026-12-15）；不提供任何担保（AGPL-3.0 §15–17）。
- **许可变更**：v1.0.0 首次公开发布即采用 AGPL-3.0-only（此前 MIT 仅为本地草稿期标注，无对外发布、无既定受许可人）。
