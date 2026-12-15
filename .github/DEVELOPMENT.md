# 开发与维护说明（开发向 · 不随专家市场上传包发布）

> 本文件位于 `.github/`，只保留在 GitHub 仓库中。`package_expert.py` 打包时会跳过 `.github/` 等隐藏目录，因此专家市场上传包 `dist/webnovel-serial-team.zip` 内**不会**包含本文件、`CHANGELOG.md` 与 `avatar-generation-spec.md`。
> 面向用户的开场说明见根目录 `README.md`（使用者向，已按平台「文件质量检测」要求移除开发者向操作指引与鉴权引导表述）。

## 1. 目录结构

```
webnovel-serial-team/
├── .codebuddy-plugin/plugin.json      # 配置入口（name=plugin=webnovel-serial-team, expertType=team）
├── settings.json                      # agent=wnt-team-lead（四处锚点之一）
├── README.md                          # 使用者向说明（安装与使用 / 成员 / 工作流 / 权限声明 / 许可）
├── LICENSE                            # GNU AGPL-3.0-only 许可证全文
├── NOTICE.md                          # 授权范围 / 第三方来源 / 商标 / AI 生成说明
├── avatars/                           # 10 张 PNG（512×512 ≤500KB），README 为使用者向头像说明
├── agents/                            # 9 个 Agent 定义（主理人 + 8 成员）
├── skills/webnovel-writing/
│   ├── SKILL.md / INDEX.md            # 技能底座与全链路接线图
│   ├── templates/                     # 8 个模板（tpl-plot-outline ★隔离A / tpl-hook-options ★隔离B）
│   ├── references/                    # 14 份参考库
│   └── scripts/                       # 6 个确定性脚本（纯标准库 / 闭式 / 无 LLM / 无网络）
└── .github/                           # 仅仓库保留，不进上传包
    ├── workflows/validate.yml         # push / PR 自动校验
    ├── scripts/validate_repo.py       # 仓库自检脚本（纯标准库）
    ├── CHANGELOG.md                   # 开发向变更记录
    ├── avatar-generation-spec.md      # 头像生成提示词与校验判据
    └── DEVELOPMENT.md                 # 本文件
```

## 2. 关键字段（plugin.json）

- `name` = `plugin` = `webnovel-serial-team`；`expertType` = `team`；`categoryId` = `06-ContentCreative`。
- 四处锚点逐字一致：`settings.json.agent` = `plugin.json.agentName` = `teamInfo.leadAgent` = `wnt-team-lead.md` frontmatter `name` = `wnt-team-lead`。
- `agents[]` 9 条均带 `./`；`members.length` = 9 = 1 + `teamInfo.memberAgents.length`(8)；`role:"lead"` 唯一。
- `tags` 3；`quickPrompts` 3；`defaultInitPrompt` == `quickPrompts[0]`（zh/en 逐字一致）。
- `displayName` = `profession` = 网文写作专家团 / Web Novel Writing Team（官方校验器要求 Team 两者一致）；`homepage` = GitHub 仓库；`license` = AGPL-3.0-only。
- `displayDescription.zh` 含标点 47 字（落 40–50 区间）；`author` = ErGou / ergou0815-create@users.noreply.github.com。

## 3. 本地校验与打包

```bash
# 1) 仓库自检（plugin.json / 四锚点 / 成员 / 头像 PNG 逐块 / 参考库头部 / 交叉引用 / 隔离脚本 / 敏感信息）
python .github/scripts/validate_repo.py

# 2) 模板隔离脚本
python skills/webnovel-writing/scripts/template_isolation_check.py skills/webnovel-writing/templates/ --json

# 3) 官方校验器（路径按本机 cache 实际版本）
python "$HOME/.workbuddy/plugins/cache/workbuddy-builtin/skill-expert-manager/<version>/scripts/validate_expert.py" .

# 4) 打上传包：先复制到名为 webnovel-serial-team 的暂存目录（保证 zip 顶层目录名与 plugin name 一致），再调用官方打包器
#    python .../scripts/package_expert.py <staging>/webnovel-serial-team <dist>
```

> 注意：`.github/` 为隐藏目录，官方 `package_expert.py` 打包时自动跳过（仅保留 `.codebuddy-plugin`），所以开发向文档不会进入上传包。

## 4. 发布前检查清单（使用者可见文件）

- `README.md` / `NOTICE.md` / `avatars/README.md` 内不含：开放平台操作步骤、账号/授权引导、仓库与 CI 命令、内部字段表与质检记录。
- 13 个敏感词复扫：登录 / 扫码 / 认证 / 鉴权 / 实名 / 授权登录 / 开发者 / 上架 / 审核 / 提交发布 / Token / 密钥 / plugin.json 等零命中（`README.md`、`avatars/README.md`）。
- 官方 `validate_expert.py` 通过；`template_isolation_check.py` pass=true、hits=[]。

## 5. 确定性脚本实测记录（本机 Python 3.13，2026-12-14 实测）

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

## 6. 质量校验记录（2026-12-15）

- 官方 `validate_expert.py` → ✅ Expert package is valid!（10 份 md frontmatter 前置、SPDX 移至 frontmatter 后、Team profession=displayName、displayDescription.zh 47 字、homepage/license）。
- `team_spec_check.py .` → 14/14 通过；`avatar_spec.py avatars/` → 10/10 合规；`expert_quality_score.py . --security-check` → 100/100 A 级。
- 数据纪律：三层信息标注（①口播观点 ②编者整理 ③多平台补光）× 三态（有来源 / 用户提供 / 假设估算）；A 级 7 篇 / B 级 7 篇；14 份 references 统一含「资料来源与免责声明（不可删块）」。
- 隔离：`tpl-plot-outline.md` 爽点曲线表禁钩子类字段；`tpl-hook-options.md` 禁爽点类字段；三 ID 契约（事件ID / 钩子ID / 伏笔ID）。
- 手册素材：用户整理《从灵感到追读：网络小说创作全流程实战手册》（26 节抖音课精编 × 多平台补光），二手教研整理非官方标准、非逐字稿。
