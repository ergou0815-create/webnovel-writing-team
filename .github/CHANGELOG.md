<!-- SPDX-License-Identifier: AGPL-3.0-only -->

# Changelog

本项目的所有重要变更记录在此文件。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [1.0.1] - 2026-12-15

### 变更
- 上传包版本号递增至 1.0.1（平台要求新上传的包内版本号必须大于当前最新版本 1.0.0）
- 内容与 1.0.0 审核整改一致：README 与头像说明为纯使用者向，开发向文档仅在 `.github/`（不进上传包）
- 重新打包上传包：55 文件 / 顶层 `webnovel-serial-team/`

## [1.0.0] - 2026-12-15

### 新增
- 完整专家团资产包：1 主理人（提纲领 wnt-team-lead）+ 8 成员（察风向 / 筑乾坤 / 塑群像 / 构波澜 / 织章人 / 扣心弦 / 润辞章 / 理伏笔）
- 技能底座 `skills/webnovel-writing/`：SKILL.md + INDEX.md + 8 套模板 + 14 份参考库 + 6 个确定性脚本
- 6 个预设 Workflow（W1 完整开书 / W2 卡文急救 / W3 爽点节奏诊断 / W4 单章打磨 / W5 设定崩坏排查 / W6 题材市场定位）+ W7 双平台定制
- 番茄/起点双平台适配：按平台出版本（非一稿两投），附官方签约规则实测数据（2026-12-15）
- 手册方法论注入：新增 `ref-source-index` / `ref-idea-material` / `ref-book-breakdown` / `ref-revision-workflow` 4 份参考库；7 份现有参考库与 6 套模板增补「附A」字段
- 10 张原创 AI 生成头像（512×512 PNG，团队徽记 + 9 角色）
- GitHub 发布配套：GNU AGPL-3.0-only LICENSE、NOTICE.md、CHANGELOG、`.github/workflows/validate.yml`、`.github/scripts/validate_repo.py` 仓库自检脚本（纯标准库）

### 许可
- 全仓库采用 **GNU AGPL-3.0-only**（LICENSE 为官方全文原样）；v1.0.0 发布前由本地草稿 MIT 标注变更为 AGPL-3.0-only（无对外发布、无既定受许可人）
- 新增 NOTICE.md：授权范围边界、第三方来源/商标、AI 生成说明、输出归属与 AGPL 第 2 条澄清

### 修复
- 重新生成 `avatars/wnt-prose-polisher.png`（改为结构完整、保留 eXIf AIGC 隐式标识、512×512 405.4KB），弃用此前因移除元数据而容器损坏的版本
- `validate_repo.py` 增加 PNG 逐块校验（IHDR→…→IEND、CRC、无尾随字节、eXIf AIGC 标识、IDAT 解压）

### 合规修订（2026-12-15 第三方复核）
- 第三方账号只保留平台公开主名"寒露小记"，删除昵称后缀引流话术的转录与解释；"视频号"误称更正为"抖音"
- 撤回未核实的 26 条视频发布日与"合计约 12.5 小时"数字，改标"待核实"；索引标题标注"编者缩写，非原标题全文"
- NOTICE §2 加固：商标/名称指示性使用、以官方登记为准、编目摘要性质、全包通知—更正条款
- 来源索引增补摘要声明、S7 为 S1 转载非独立样本、与所据手册的切割声明
- avatars/README 增补虚构角色相似巧合可通知删除；README 人工协助路径改为官方渠道表述、脱敏句同步

### 标识变更（2026-12-15）
- 专家唯一标识 `name`/`plugin` 由 `webnovel-writing-team` 改为 `webnovel-serial-team`（原标识在专家市场被占用，平台解析报错）；显示名「网文写作专家团」不变；GitHub 仓库地址不变

### 上架合规（2026-12-15 · 官方校验器）
- 修复 9 个 agents md 与 SKILL.md：SPDX 注释移至 YAML frontmatter 之后，frontmatter 回到文件首行
- Team profession 与 displayName 统一为「网文写作专家团 / Web Novel Writing Team」（官方校验器要求）；displayDescription.zh 同步 47 字
- plugin.json 补 `homepage`（GitHub 仓库）与 `license`（AGPL-3.0-only）可选字段
- 通过官方 `validate_expert.py`（Expert package is valid）；本地注册 `my-experts`；官方上传包 `dist/webnovel-serial-team.zip`

### 审核整改（2026-12-15 · 专家市场文件质量检测）
- 按平台驳回意见整改 README：移除开发者向的内部操作指引（入口、账户流程、发布/审核步骤等），改写为使用者向「安装与使用」
- 新增「8.1 权限与依赖声明」：无 MCP/连接器依赖（未声明 dependencies）、不收集任何账号凭据、仅处理用户主动提供的对话与文件、脚本纯标准库离线运行；对照平台专家说明给出能力边界
- 其余内容不变，官方 validate_expert.py 复验通过

### 安全与合规
- 三层信息标注（视频口播 / 编者整理 / 多平台补光）与三态数据纪律（有来源 / 用户提供 / 假设估算）双轴标注
- 来源分级：A 级 7 篇（全文核读）/ B 级 7 篇（仅索引摘要，未核全文）
- 14 份参考库统一「资料来源与免责声明（不可删块）」头部；口播数字降 D 级占位，不覆盖官方实测数据
- AI 生成内容标注契约写入主理人输出契约与章节执笔输出规范；不仿冒名人肖像；不承诺上架收益
- Token / 密钥 / 手机号扫描零命中

### 审核整改（2026-12-15 · 全包清除开发者向内容）

- `README.md` 重写为纯使用者向：仅保留「能帮你做什么 / 九位专家 / 七个工作流 / 怎么开始 / 双平台双投 / 内容与数据说明 / 权限与依赖声明 / 使用须知 / 许可」
- README 移除：徽章、`git clone` 与 Releases 下载、本地校验命令（`validate_repo.py` 等）、CI 工作流说明、§0 结论先行、§1 目录结构、§4 关键字段、§5 脚本实测、§6 合规与一致性、§7 冲突与取舍、§9 待用户提供、§10 检索日期记录、§11 手册注入、§12 终检记录
- `avatars/README.md` 改为使用者向「头像说明」（AI 生成原创虚构角色、AIGC 隐式标识、相似巧合可通知更正）；生成规范与逐张提示词移入 `.github/avatar-generation-spec.md`（开发留档，不进上传包）
- `CHANGELOG.md` 移入 `.github/CHANGELOG.md`（开发向，不进上传包）；`NOTICE.md` 去除仓库/Issue 等开发者表述与许可变更史
- 新增 `.github/DEVELOPMENT.md`：目录结构、锚点字段、校验与打包命令、发布前检查清单、实测与质检记录（开发向，不进上传包）
- 上传包内不再包含任何开发者向文档；`scripts/`、`agents/`、`templates/`、`references/`、`SKILL.md`、`INDEX.md` 为技能运行所需资产，保持原样
