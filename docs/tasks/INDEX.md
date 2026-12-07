# 任务索引（INDEX.md）

- 项目归档策略：新任务采用稳定路径与原地归档（`docs/tasks/T-000N-<slug>/`），通过本索引状态区分活动任务与历史任务；既有旧制任务目录保留原位置与原 ID，不未经授权批量重命名或迁移。
- 当前默认活动任务：无（`T-0010` 已归档；并行任务须按用户指示与工作区定位）
- 下一个可分配任务编号：`T-0011`
- 最近更新时间：2026-12-03

## 活动与当前体系任务

| 任务 ID | 任务名称 | 类型 | 状态 | 集成 / 发布 | 任务入口 | 负责角色 | 说明 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `T-0001` | 任务持久化与上下文恢复协议升级 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [T-0001-persistence-protocol-upgrade/TASK.md](T-0001-persistence-protocol-upgrade/TASK.md) | 主开发 Agent | 本次专项升级已完成验收（[REPORT-001.md](T-0001-persistence-protocol-upgrade/REPORT-001.md)）；原地归档不再作活动指令加载；已随 2026-12-01 首次提交合并到 `main` 并经 GitHub Pages 发布 |
| `T-0002` | 全面只读审计与工程基线（第 2 轮） | governance / audit | `DONE`（报告已交付，原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0002] | 审计 Agent | [审计报告][audit-t0002]；后续处置待维护者决定，不构成实施或发布授权；已随首次提交合并并发布 |
| `T-0003` | 工程基础与可恢复交接 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0003] | 主开发 Agent | 本地验收与独立复审通过；已随首次提交合并并发布，旧任务人工验收仍未执行 |
| `T-0004` | 开源许可、公开脱敏与 GitHub Pages 准备 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0004] | 主开发 Agent | GPL-3.0 `LICENSE`、公开脱敏、`main / (root)` Pages 说明与第 3 轮独立复审通过（[REPORT-001.md][report-t0004]）；已提交、推送并启用 Pages，上线后浏览器验收待执行 |
| `T-0005` | 实施成果持久化与多 Agent 协作机制优化及全库同步 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0005] | 主开发 Agent | 已完成 34 篇提示词优化与全库同步，第 2 轮独立复审（[REVIEW-002.md][rev2-t0005]）通过且 `R-001`/`R-002` 闭环为 `VERIFIED`；最终验收报告见 [REPORT-001.md][report-t0005]（原根目录 `REVIEW-04.md` 已迁回本目录 [REVIEW-001.md][review4]，原地归档不再作活动指令加载） |
| `T-0006` | 仓库健康度问题治理与基线收敛 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0006] | 主开发 Agent | REQ-001～REQ-005 已实施并重建 `index.html`，第 1 轮独立审查（[REVIEW-001.md][rev1-t0006]）通过且无新增缺陷；最终验收报告见 [REPORT-001.md][report-t0006]（原地归档，不再作活动指令加载） |
| `T-0007` | 根目录历史审查与审计报告归档保留 | governance | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口][task-t0007] | 主开发 Agent | 已将根目录 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md` 归档至 `docs/archive/`，并将 `REVIEW-04.md` 迁回 `T-0005/REVIEW-001.md`，同步全库 22 份引用与测试；第 1 轮独立审查（[REVIEW-001.md][rev1-t0007]）通过且无新增缺陷，最终验收报告见 [REPORT-001.md][report-t0007]（原地归档，不再作活动指令加载） |
| `T-0008` | 提示词库使用中的引导优化 | feature | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口](<T-0008-next-step-guidance/TASK.md>) | 主开发 Agent | 34 套提示词与本库规则统一收尾判定，网页成品仅在有实际输入时加标识；第 3 轮复审通过，`R-001` 已修复、`R-002` 为误报，最终验收报告见 [REPORT-001.md](<T-0008-next-step-guidance/REPORT-001.md>)（原地归档，不再作为活动指令加载）。 |
| `T-0009` | 网页深色模式与 README 横幅替换 | feature | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口](<T-0009-web-dark-mode/TASK.md>) | 主开发 Agent | 第 1 轮独立审查（[REVIEW-001.md](<T-0009-web-dark-mode/REVIEW-001.md>)）通过且未发现 P0–P3；最终验收报告见 [REPORT-001.md](<T-0009-web-dark-mode/REPORT-001.md>)（原地归档，不再作为活动指令加载）；已提交并推送至 `main`，由 GitHub Pages 自动发布。 |
| `T-0010` | 网页本轮任务补充按场景隔离与单步回落 | bugfix | `DONE`（原地归档） | `MERGED` / `RELEASED` | [任务入口](<T-0010-web-scene-task-context/TASK.md>) | 主开发 Agent | 已复现并修复场景补充跨场景继承、删除单步补充后不回落的缺陷。第 1 轮审查与第 2 轮复审通过，唯一 P3 `R-001` 记录精度问题关闭为 `VERIFIED`（[FIXES.md](<T-0010-web-scene-task-context/FIXES.md>)）；最终验收见 [REPORT-001.md](<T-0010-web-scene-task-context/REPORT-001.md>)。Python 34 项、Node 207 组用例及真实 Chrome 验证通过；按维护者「已人工验收完成，归档+push」的授权提交并推送至 `main`，由 GitHub Pages 自动发布。 |

## 旧制兼容任务（保留原 ID 与路径）

| 任务 ID | 任务名称 | 兼容映射 | 状态 | 集成 / 发布 | 任务入口 | 说明 |
| --- | --- | --- | --- | --- | --- | --- |
| `audit-remediation` | 仓库审计问题修复与网页基线加固 | 旧制任务 ID（保留原目录） | `IN_PROGRESS` | `MERGED` / `RELEASED` | [audit-remediation/SPEC.md](audit-remediation/SPEC.md) | 基于 [AUDIT.md](../archive/AUDIT.md) 的整改，`REVIEW-01`~`REVIEW-03` 已完成代码闭环；GitHub Pages 已上线，真实浏览器手动验收待执行；Git 提交与推送已完成（见 [PROGRESS.md](audit-remediation/PROGRESS.md)） |
| `engineering-baseline` | 全面审计与工程基础建立（第 1 轮） | 旧制任务 ID（保留原目录） | `DONE`（历史已完成归档，仅参考） | `MERGED` / `RELEASED` | [engineering-baseline/REPORT.md](engineering-baseline/REPORT.md) | 历史第 1 轮只读审计与基线建立交付报告（原地保留，不作活动指令加载） |

> 兼容说明与归档审查档案边界（仅追溯保留，不作为活动指令加载；均已由 `T-0007` 自根目录迁出）：
> - [AUDIT.md](../archive/AUDIT.md)：第 1 轮全面只读审计基线报告（原地归档至 `docs/archive/`）。
> - [REVIEW.md](../archive/REVIEW.md) 与 [REVIEW-02.md](../archive/REVIEW-02.md)：先于 `T-0001` 编号体系的历史轮次审查记录（已迁入 `docs/archive/`），仅适用各自当时工作区快照。
> - [REVIEW-03.md](../archive/REVIEW-03.md)：涵盖 `T-0001`～`T-0004`（已迁入 `docs/archive/`），仅适用 `2026-11-27 01:15` 旧产物 `index.html`（SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`）；已在其顶部补注时效边界，**不覆盖**随后的 `01:29` 轻量变更、`T-0005` 交付及 `T-0006`。
> - [REVIEW-04.md（已迁回 T-0005/REVIEW-001.md）](T-0005-implementation-delivery-sync/REVIEW-001.md)：`T-0005` 第 1 轮独立审查原件（`R-001`/`R-002` 已在 `T-0005` 修复，经 [T-0005/REVIEW-002.md][rev2-t0005] 复审关闭并随 [REPORT-001.md][report-t0005] 归档）。
> - **轻量变动追溯（2026-11-27 01:29）**：目标是将网页步骤按钮「填写提示词 ›」精简为「提示词 ›」并补齐步骤 20 与修复循环退回提示；实际修改了 [页面模板.html](../../网页源码/页面模板.html)、[场景数据.py](../../网页源码/场景数据.py)、[变更日志.md](../../变更日志.md)、[test_repo_baseline.py](../../tests/test_repo_baseline.py)、[verify_web.mjs](../../tests/verify_web.mjs) 与当时重建的 [index.html](../../index.html)（旧 SHA-256 `7ab5f04fa427b971808522dcb776271569e29a27ca2d563446ae51a5993f9c79`）；当时 Python 22 项与 Node 168+ 校验均通过（退出码 `0`），之后被 `T-0005` 与 `T-0006` 延续覆盖；未验证/剩余风险为真机浏览器视觉体验（留待 Pages 上线后确认）。
> - **发布落地追溯（2026-12-01）**：本地 `main` 首个提交 `bc5f3fc`（163 个文件）已推送到 <https://github.com/Vikrant-Aleph/Vibe-Coding-SOP-Prompt>，GitHub Pages 以 `main` / `/ (root)` 发布 <https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/>（强制 HTTPS，线上 `index.html` SHA-256 `2DF32D08EE9C8F3DA47EBA889599959FF7CC5562F19D228C5C9F3100160FE43C` 与本地一致），推送触发的远程 CI 已通过（Python 与 Node 两步）；据此把上表各任务的集成 / 发布状态置为 `MERGED` / `RELEASED`，并同步 [README.md](../../README.md)、[engineering.md](../engineering.md)、[网页部署说明.md](../../网页部署说明.md) 与 [变更日志.md](../../变更日志.md) 的远端与站点状态；历史审查、进度与实施报告正文未改写，真实浏览器人工验收（`AC-005` / `AC-008`）仍待执行。

## 轻量任务记录

### 2026-12-07 · 01 号长期规则补充变更日志约定

- 目标与改动：在 [01-全局工程原则与长期规则](../../提示词/01-立项与规划/01-全局工程原则与长期规则.md) 的「验证和完成定义」新增 `CHANGELOG` 条款，明确按项目既有约定维护用户可见版本变化、只在有用户可感知变化时更新、不虚构未验证声明、保留已发布历史，并重申其不替代任务实施／审查／验收记录；同步更新 [变更日志.md](../../变更日志.md) 并重建 [index.html](../../index.html)。未改动其他提示词正文、通用执行约束、网页交互与场景数据。
- 验证：`python -B -m unittest discover -s tests -v` 通过 35 项（退出码 `0`）；`node tests/verify_web.mjs` PASS（207 组真实组装用例及边界、主题、DOM/a11y 检查，退出码 `0`）；`git diff --check` 通过；新增文本为 UTF-8 无 BOM、LF。
- 独立审查：第 1 轮通过（[REVIEW-001.md](<2026-12-07-changelog-rule/REVIEW-001.md>)）；未发现 P0–P2，条款语义专用断言、浏览器与远端验证限制见报告。
- 集成：已本地提交 `0664406`；推送因 GitHub HTTPS `receive-pack` 网络阻断未完成，`main` 领先 `origin/main`；回退基准为 `56625bd`。

### 2026-12-04 · README 首屏与排版

- 目标与改动：[README](../../README.md) 首屏只保留「在线体验」主入口，用[本地 SVG](../assets/online-demo.svg)呈现蓝紫渐变、暖橙箭头底的圆角按钮，并在箭头圆底背后加上粉橙霞光和两道淡云，呼应头图的落日背景。左侧白字区、按钮尺寸和链接不变，既有徽章留在按钮下方；增加一行使用流程，折叠典型目录树，展示 T-0010 修复、复审和验收记录，将角色表改为短列表。更新[结构校验](../../tests/test_repo_baseline.py)与[变更日志](../../变更日志.md)。不加截图或外部依赖，不改网页源码及产物。
- 验证：`python -B -m unittest discover -s tests -q` 通过 35 项（含单独成行的在线体验链接、折叠结构与相对链接检查）；按钮 SVG 通过 XML 解析及 UTF-8 无 BOM、LF 检查；改色后抽查渐变色标，白字最低对比度 6.22:1，箭头最低 7.39:1；`node tests/verify_web.mjs` 通过 207 组组装用例及边界、DOM 等检查；`git diff --check` 通过。
- 验收与集成：维护者确认验收通过并授权推送。首屏排版、按钮与下列徽章改动作为同一候选提交至 `main`，回退基准为 `b39709d`；推送触发现有 GitHub Pages 分支部署，线上渲染和部署结果不以本地校验代替。

### 2026-12-03 · README 顶部徽章

- 目标：把 [README.md](../../README.md) 顶部的静态自我描述徽章替换为能体现社区认可与维护活跃度的动态徽章，优先展示 Stars、Forks、Contributors、Last commit、License 和在线站点状态；提示词数量、场景数量、零依赖、离线、CI、欢迎贡献等不再单独占徽章。
- 修改与范围：[README.md](../../README.md) 在横幅与一级标题之间放置 6 枚 shields.io `flat-square` 动态徽章，分别链接到仓库的 stargazers、forks、contributors、`main` 提交历史、`LICENSE` 和在线站点；移除上一轮新增、尚未提交的 `docs/assets/badges/` 本地 SVG 资产与 [.gitattributes](../../.gitattributes) 中的 `*.svg` 规则；[test_repo_baseline.py](../../tests/test_repo_baseline.py) 将测试改为 `test_readme_uses_dynamic_github_badges`，校验 6 类徽章的仓库标识、统一样式、URL 唯一性及不再引用已删除资产；[变更日志.md](../../变更日志.md) 同步改写。未改动提示词正文、网页源码、`index.html`、任务编号与历史任务记录。
- 验证：`python -B -m unittest discover -s tests -v` 35 项全部通过（退出码 `0`）；`node tests/verify_web.mjs` PASS（207 组真实组装用例、42 个场景、48 个 DOM ID，退出码 `0`）；`git diff --check` 通过（退出码 `0`）；README 通过 UTF-8 无 BOM、LF 断言。徽章为外部动态图片，测试只校验 URL 形态，未联网校验 shields.io 返回值。
- 验收与集成：与上条 README 首屏排版共用同一验收及推送候选；最终徽章位于在线体验按钮下方。
- 未解决/风险：GitHub API 于 2026-12-03 返回 Stars / Forks 为 0、Contributors 为 1，说服力会随项目积累增长；动态徽章依赖 shields.io 网络请求，断网或服务不可用时显示替代文本或破图；本环境 Chrome 受沙箱限制，未完成 GitHub 页面视觉核验；Release / 版本徽章待产生首个 Tag 或 Release 后再加，避免当前显示“no releases”。

### 2026-12-02 · README 全文替换为叙事版

- 目标：把 [README.md](../../README.md) 全文替换为维护者提供的新版首页稿，修正其中笔误、标点、状态枚举与恢复步骤表述，并让首页结构校验与新文案一致。
- 修改与范围：[README.md](../../README.md) 按提供稿整体替换，保留本地横幅、在线/本地使用入口、角色分工、日常流程与文档索引；修正「赖静态网页」为「零依赖静态网页」、去掉「推荐步骤 、」中的多余空格、为 `SPEC`/`PLAN` 状态枚举补「等」、在 8 步恢复链补第 8 步「在获准载体记录恢复结果」、把「自动建议下一步」改为「在允许时给出下一步建议」、把「六个状态」改为不限定数量的「各状态」、统一典型目录树的注释列对齐；[test_repo_baseline.py](../../tests/test_repo_baseline.py) 的横幅与角色断言适配新文案；[变更日志.md](../../变更日志.md) 登记。未改动提示词正文、网页源码、`index.html`、任务编号体系与历史任务记录。
- 验证：`python -B -m unittest discover -s tests -v` 34 项通过；`node tests/verify_web.mjs` PASS；`git diff --check` 通过；README 为 UTF-8 无 BOM、LF。
- 验收与集成：维护者验收通过并授权推送；内容提交 `b52cbf0` 已推送 `origin/main`，GitHub Pages 随 `main` 自动发布。
- 未解决/风险：`[details]` 折叠区与横幅外链的线上渲染以维护者验收结论为准；不同分支/worktree 不自动共享本条记录。

### 2026-12-01 · README 顶部横幅与结构重组

- 目标：为 [README.md](../../README.md) 顶部加入仓库横幅图；重排首页结构，把「在线访问」提升为方法一；把 Agent 分工改写为「至少 1 个主开发 Agent + 1 个独立审查 Agent，其他专项 Agent 按需配置」。
- 修改与范围：新增 [横幅图](<../assets/vibe-coding-sop-banner.webp>)（`docs/assets/vibe-coding-sop-banner.webp`，2172×724，SHA-256 `c4a28dd0…d3a5`）；[README.md](../../README.md) 改为五个编号章节（使用方式、项目形态、Agent 配置、日常推进、文档索引），方法一/方法二互换，Agent 表新增「配置建议」列与「其他专项 Agent」按需行；同步[变更日志](../../变更日志.md) 与[首页结构校验](../../tests/test_repo_baseline.py)，`.gitattributes` 声明 `*.webp binary`。未改动提示词正文、网页源码、`index.html` 与任务编号体系。
- 验证：`python -B -m unittest discover -s tests -v` 通过 34 项（新增 1 项）；`node tests/verify_web.mjs` 通过 202 个组装用例；`git diff --check` 通过；图片哈希与附件一致、尺寸 2172×724、无 EXIF/XMP/ICC 元数据。
- 验收与集成：维护者确认验收并授权推送；提交 `98ee81e` 已推送 `origin/main`，远程 CI（Python 与 Node 两步）与 Pages 构建均成功；线上横幅 `docs/assets/vibe-coding-sop-banner.webp` HTTP 200、SHA-256 `c4a28dd0…d3a5`，线上 `index.html` SHA-256 `aba8d466372d5d54f1f564a097d33a913176853be580f07e77130f28ede66343` 与本地一致；回退基准为 `e0d5b3a`。
- 未解决/风险：真实 GitHub 页面与移动端窄屏的人工视觉验收仍未执行；不同分支/worktree 不自动共享未提交改动；`main` 推送即发布，后续改版需重新核对最终提交与产物。

### 2026-12-01 · 提示词正文标明接收角色

- 目标：让接收角色明确且唯一的模板在独立发送时也能说明「你是谁」。以[逐项手册](<../../提示词逐项使用手册.md>)的分工和模板实际指令为准，不把推荐、复核或人工授权误作接收角色。
- 修改与范围：为 `02`、`03`、`05`、`07`–`13`、`17`、`19`、`22`–`26`、`28`、`29` 加主开发 Agent 开场，为 `18`、`20` 加独立审查 Agent 开场。其余 13 份保持不变；例如 `14` 可交独立诊断、`27` 只推荐独立审查、`33`/`34` 按当前或接手任务的角色使用。同步手册、贡献指南和变更日志，重建[离线网页](<../../index.html>)。场景、输入字段、网页逻辑及授权边界均未改变。
- 验证：`python -B 网页源码/生成网页.py` 成功生成 42 场景、34 模板；`python -B -m unittest discover -s tests -v` 通过 33 项；`node tests/verify_web.mjs` 通过 202 个组装用例及模拟预览、原文复制、成品复制和下载一致性验证；新增角色断言在重建前因 `02` 缺少开场按预期失败。与 `HEAD` 的网页内嵌数据对照仅 21 份正文开场改变，`git diff --check` 通过。
- 独立审查：第 1 轮[审查报告](2026-12-01-prompt-recipient-role/REVIEW-001.md)通过，候选为基线 `7c8b14d` 加 27 个未提交文件（补丁 blob `2c35a100`），无 P0–P2；`R-001` 为 P3 测试盲区（非固定角色模板可用同义措辞绕过负向断言），不阻断交付，未修复。审查重跑 Python 33 项与 Node 202 个组装用例均退出 `0`，并独立重建确认产物逐字节一致。
- 浏览器抽验：本环境 Chrome 158 在受限会话下首轮无头启动以 `0xFFFF7001` 退出，未取得渲染；经单次授权用隔离临时配置打开本地网页后，14 号「填写并预览」以「请调查以下缺陷……」开头，无角色开场，符合该模板可交独立诊断的分工。维护者确认整体浏览器验收通过；系统剪贴板、实际下载权限和外部 Agent 表现仍由维护者侧结论覆盖，未见独立记录。
- 集成与发布：已提交 `a2723c3` 并推送 `origin/main`，GitHub Pages 线上 `index.html` 经 HTTP 200 取回校验 SHA-256 为 `aba8d466372d5d54f1f564a097d33a913176853be580f07e77130f28ede66343`，与候选产物一致；未创建 Tag 或 GitHub Release。回退基准为 `7c8b14d`（产物 `2DF32D08…`）。
- 归档：轻量记录（本节）、审查报告与本条状态已随归档提交入库；本任务未建 `T-xxxx` 目录，审查报告路径为 `docs/tasks/2026-12-01-prompt-recipient-role/`，不代表标准任务编号体系。

[task-t0002]: <T-0002-repository-audit/TASK.md>
[audit-t0002]: <T-0002-repository-audit/AUDIT-001.md>
[task-t0003]: <T-0003-engineering-handoff/TASK.md>
[task-t0004]: <T-0004-public-release-prep/TASK.md>
[report-t0004]: <T-0004-public-release-prep/REPORT-001.md>
[task-t0005]: <T-0005-implementation-delivery-sync/TASK.md>
[impl-t0005]: <T-0005-implementation-delivery-sync/IMPLEMENTATION-001.md>
[fixes-t0005]: <T-0005-implementation-delivery-sync/FIXES.md>
[rev2-t0005]: <T-0005-implementation-delivery-sync/REVIEW-002.md>
[report-t0005]: <T-0005-implementation-delivery-sync/REPORT-001.md>
[task-t0006]: <T-0006-health-remediation/TASK.md>
[spec-t0006]: <T-0006-health-remediation/SPEC-001.md>
[plan-t0006]: <T-0006-health-remediation/PLAN-001.md>
[rev1-t0006]: <T-0006-health-remediation/REVIEW-001.md>
[report-t0006]: <T-0006-health-remediation/REPORT-001.md>
[task-t0007]: <T-0007-root-review-archive/TASK.md>
[spec-t0007]: <T-0007-root-review-archive/SPEC-001.md>
[impl-t0007]: <T-0007-root-review-archive/IMPLEMENTATION-001.md>
[rev1-t0007]: <T-0007-root-review-archive/REVIEW-001.md>
[report-t0007]: <T-0007-root-review-archive/REPORT-001.md>
[review4]: <T-0005-implementation-delivery-sync/REVIEW-001.md>
