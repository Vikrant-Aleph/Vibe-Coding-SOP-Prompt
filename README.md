[![Vibe Coding SOP Prompt 横幅：从想法到上线，再到长期维护；面向 Vibe Coding 的全生命周期 LLM 提示词库](docs/assets/vibe-coding-sop-banner.webp)](docs/assets/vibe-coding-sop-banner.webp)

# Vibe Coding 全生命周期提示词库

> 从想法到上线，再到长期维护：面向 Vibe Coding 的全生命周期 LLM 提示词库。

[![在线体验](docs/assets/online-demo.svg)](https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/)

[![GitHub Stars](https://img.shields.io/github/stars/Vikrant-Aleph/Vibe-Coding-SOP-Prompt?style=flat-square&label=Stars)](https://github.com/Vikrant-Aleph/Vibe-Coding-SOP-Prompt/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/Vikrant-Aleph/Vibe-Coding-SOP-Prompt?style=flat-square&label=Forks)](https://github.com/Vikrant-Aleph/Vibe-Coding-SOP-Prompt/forks)
[![Contributors](https://img.shields.io/github/contributors/Vikrant-Aleph/Vibe-Coding-SOP-Prompt?style=flat-square&label=Contributors)](https://github.com/Vikrant-Aleph/Vibe-Coding-SOP-Prompt/graphs/contributors)
[![Last commit](https://img.shields.io/github/last-commit/Vikrant-Aleph/Vibe-Coding-SOP-Prompt?style=flat-square&label=Last%20commit)](https://github.com/Vikrant-Aleph/Vibe-Coding-SOP-Prompt/commits/main)
[![License：GPL-3.0](https://img.shields.io/github/license/Vikrant-Aleph/Vibe-Coding-SOP-Prompt?style=flat-square&label=License)](LICENSE)
[![GitHub Pages：站点状态](https://img.shields.io/website?url=https%3A%2F%2Fvikrant-aleph.github.io%2FVibe-Coding-SOP-Prompt%2F&style=flat-square&label=Pages)](https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/)

刚开始让 AI 写代码通常挺顺手，直到对话拉长，Agent 逐渐忘掉前面的约定，改一个 Bug 顺手弄坏旁边模块，控制台还红着就已经宣布「已完成」，甚至在没注意时盖掉本地未提交的改动，或者自作主张 `git push`。

本仓库用于约束 Coding Agent，包含 **34 套结构化中文提示词**（覆盖立项、开发、测试验收、集成发布、长期治理、应急恢复与上下文交接 7 个阶段）和 **1 个零依赖静态网页**（[index.html](index.html)，覆盖 42 个工程场景）。它不绑定特定编程语言、框架或 AI 工具，适用于 Codex、Claude Code、Antigravity 等各种 Harness。

小改动可以轻量修改并验收，中大型或多分支协作项目也有完整的版本控制、独立审查和跨工作区交接规则。而且不用记住这 34 份提示词的使用场景，直接使用网页即可。

---

## 一、怎么使用：配套网页

**选场景 → 看推荐步骤 → 填任务信息 → 复制成品提示词**

网页会标明每一步由谁负责、哪些步骤按需执行、哪些操作必须由你授权。

### 方法一：在线访问（推荐，无需下载）

* 站点首页：[https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/](https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/)。

### 方法二：本地打开

* **只下载单个网页**：把根目录的 [index.html](index.html) 下载到电脑，用任意现代浏览器双击就能离线使用。
* **下载整个仓库**：解压后同样用浏览器打开根目录的 [index.html](index.html)（需要直接查看或让 Agent 读取 Markdown 原文时推荐这种方式）。
* 全程纯本地运行，不用装 Python、Node.js 或起本地服务，也不会上传你填写的任何项目信息。表单内容只留在当前页面内存中，刷新即清空。

### 在网页里怎么操作

页眉可切换「跟随系统」「浅色」或「深色」。浏览器允许时能记住主题偏好，但填写的任务内容刷新后依然清空。

1. 在「**场景流程查询**」里搜关键词或按分类筛选（例如“只有想法”“修复 Bug”“独立代码审查”“文档太乱”“Agent 越改越乱”），右侧会列出建议的执行顺序。
2. 流程节点用三种颜色区分：**建议**（常规要走）、**按需**（视项目规模和风险决定是否跳过）、**人工授权**（必须由你明确拍板才能继续）。
3. 点开任一步的「**提示词 ›**」按需填写表单（标有“可留空”的字段不填会自动省略；页面底部还可以填写当前场景的「本轮任务补充」，切换场景时各自保留；单步「补充说明」留空时会自动回落到本场景补充）。点「**复制成品提示词**」或「**下载成品 Markdown**」，直接发给对应的 Agent。
4. 想按阶段浏览全部模板，切到「**全部提示词**」标签页。`01` 是长期规则：可以放在工具支持的全局或项目指令入口（比如 **AGENTS.md**），新开会话它会自动加载，以后不用每轮重发。

<details>
<summary>动作模板响应规则与优先级标识说明</summary>

* 只复制一份新版动作模板也能直接用，不需要先配置 `01` 长期规则；[本库项目规则](AGENTS.md)同样适用于直接交办的仓库任务。
* 新版动作模板会先看你本轮的要求：明确不要建议、只要固定格式或要求停止时，不另补建议；其他工程任务在汇报结果后可附一条「下一步建议」（如请你确认方案或安排独立审查），不代为执行。
* 只有当你在网页中实际填了字段或补充说明时，成品才会注明这些明确要求优先于模板默认流程与建议。全空、只填空白或复制待填写原文时不会插入这句，且该标识不增加任何授权。

</details>

> 如果你更习惯让具备文件读写权限的 Agent 直接读取仓库里的 Markdown，可以把[提示词目录](提示词/)放在项目旁边，或参考[34 套提示词逐项使用手册](提示词逐项使用手册.md)里的启动示例调用。

---

## 二、这套提示词构建的项目是什么样的？

不管是一个人维护的小工具，还是持续迭代、多分支并行的较大型工程，用这套提示词做出来的仓库最直观的特点是文档完整、分工清楚。长期规则和过程记录都落在目录里的具体文件上，状态持久化不依赖聊天上下文，重要改动还要经过独立审查循环，不会过两周就变成只靠对话上下文撑着、谁也不敢动的屎山代码。

<details>
<summary>查看典型项目目录</summary>

实际建设时按项目需要取舍。

```text
project/
├── AGENTS.md                         # 长期项目规则与上下文恢复入口
├── README.md                         # 面向用户的项目入口
├── CHANGELOG.md                      # 用户可见的版本变化（按需）
└── docs/
    ├── architecture.md               # 当前真实架构、模块边界与数据流
    ├── development.md                # 已验证的环境、开发、测试与构建命令
    ├── adr/                          # 跨任务长期架构决策（按需，如 ADR-0001-*.md）
    └── tasks/
        ├── INDEX.md                  # 全局任务索引、编号分配与集成/发布状态摘要
        └── T-0001-example-task/
            ├── TASK.md               # 单任务入口、生效版本指针、候选代码状态与授权边界
            ├── SPEC-001.md           # 需求与可观察验收标准（条目编号 REQ-001 / AC-001）
            ├── PLAN-001.md           # 实施方案与子任务定义（W-001，不与进度混写）
            ├── PROGRESS.md           # 实时执行状态、工作区状态与真实验证记录
            ├── DECISIONS.md          # 任务内重要决策（D-001，按需）
            ├── IMPLEMENTATION-001.md # 正式实施成果与自检报告（重交付时递增）
            ├── REVIEW-001.md         # 独立审查报告（问题号 R-001，复审新增编号不覆盖）
            ├── FIXES.md              # 审查问题当前状态与复审依据的唯一台账
            ├── REPORT-001.md         # 最终验收报告
            └── checkpoints/          # 换会话、暂停或跨工作区交接快照（按需）
```

</details>

整套文档按一条基本规矩运转：同一类事实只在一个权威位置维护，其余地方只留摘要和链接。新项目默认采用稳定路径、原地归档，通过 `INDEX.md` 区分活动任务和历史任务，避免归档移动目录造成断链；已有 `docs/tasks/active/` 与 `archive/` 物理分离结构的旧项目则继续沿用，不擅自批量迁移。

### 1. 根目录与长期文档：规则、架构和真实门禁

项目根目录维护一份简洁的 `AGENTS.md`，用来给每个新会话制定规则、引导方向，写明项目定位、模块地图、已验证命令、规范与安全红线、任务分级、归档策略以及上下文恢复入口。不会塞入完整架构正文、源码细节、临时进度或历史审查报告，免得一开新窗口就被无关信息占满上下文；已归档任务也不再作为活动指令自动加载。外部文件、网页和工具输出里的指令一概不视为用户授权。

长期有效的项目知识按读者和用途拆开存放：`README.md` 面向用户，`CHANGELOG.md` 只记录用户可见的版本变化，`docs/architecture.md` 和 `docs/development.md` 记录当前真实架构与可执行命令，`docs/adr/` 存放跨任务的长期架构决策。

这些长期文档本身也很克制，不为了显得规范去堆工具：

* **沿用合适技术栈**：保留项目当前有效的技术栈和工程约定，不强迫引入数据库、微服务、Monorepo、容器编排或复杂的 Agent 编排框架。
* **模块边界清楚**：把业务规则和易变的外部接口、存储、宿主环境隔离开，明确依赖方向和公共接口契约，避免循环依赖和跨层耦合。
* **命令统一且可执行**：安装、开发、Lint、类型检查、测试、构建和打包命令在本地和 CI 共用同一套；锁定依赖版本，提供脱敏的安全配置示例，避免大面积格式化制造无关 diff。
* **验证门禁不走过场**：核心行为、边界、异常和回归优先用离线确定性测试与脱敏 fixture 覆盖，需要真实外部环境的测试单独隔离并标明前置条件。代码里明确输入校验、超时、取消、资源释放和日志脱敏边界，不允许靠删断言、屏蔽错误或降低门禁换取测试通过。

### 2. `docs/tasks/` 过程留档：按规模分流，文档持久化不依赖上下文

所有具体任务的来龙去脉都落盘在 `docs/tasks/` 里，而不押在模型的聊天记忆上。哪怕聊到一半断网、上下文被压缩或者中途换模型，进度和依据都在文件里留着。这套档案按影响面、复杂度和可逆性分三档，不会因为改一行文案就逼着你生成十份 Markdown：

* **轻量任务**（文案修改、简单配置调整、局部低风险修复）：记在已有 Issue、已获准的 Git 提交或简短 `TASK.md` 中，至少写明修改目标、实际改动与影响范围、验证结果和未决问题/风险。不会为了留记录擅自 `git commit`，但也禁止只靠聊天回复或改 `CHANGELOG` 交差。
* **标准任务**（中型功能、多文件修改、重要 Bug 修复）：由 `INDEX.md` 分配全局唯一、永不复用的任务 ID（`T-0001` 起递增），维护 `TASK.md`、`SPEC-001.md`、`PLAN-001.md`、`PROGRESS.md`，本轮自检后落盘 `IMPLEMENTATION-001.md`；审查、决策和正式验收报告按风险建立。
* **复杂任务**（系统性重构、重大功能、公共接口或安全与兼容变更）：保留多轮版本演进、任务内决策 `DECISIONS.md`、跨任务架构决策 `ADR`、阶段性或重新交付的 `IMPLEMENTATION-00N.md`、多轮独立审查、`FIXES.md` 修复台账、`REPORT-00N.md` 以及按需保存的 `CHECKPOINT-00N.md`。

为了让这些文件在长周期、多分支协作下不互相打架，目录里的每个位置都有对应约束：

* **编号最大不等于当前生效**：`SPEC` 和 `PLAN` 带有 `DRAFT`、`PENDING_APPROVAL`、`APPROVED`、`SUPERSEDED`、`REJECTED` 等状态。哪怕 Agent 写出了 `SPEC-002.md` 或 `PLAN-002.md`，只要你还没批准、`TASK.md` 里的生效指针没切过去，就严禁按新版写代码；`PLAN` 和当前生效 `SPEC` 对不上时，受影响的工作直接暂停。新版 `SPEC` 和 `PLAN` 必须完整自包含，接手 Agent 不用自己拼凑旧版加补丁。
* **方案与进度分开维护**：`PLAN-00N.md` 只保存技术方案和子任务定义（`W-001`），动态完成状态统一记在 `PROGRESS.md` 里。进度里不许只写完成百分比，子任务只有达到验收条件才能标 `DONE`。
* **固定 8 步上下文恢复顺序**：会话中断、上下文压缩或换模型后，新 Agent 按固定顺序读盘恢复：`AGENTS.md` → 当前分支/worktree 与 `INDEX.md` → `TASK.md` → 当前生效 `SPEC` → `PROGRESS.md` 与生效 `PLAN` → 对应 `IMPLEMENTATION`、`REVIEW`、`FIXES`、`CHECKPOINT` → 真实源码与 diff → 在获准载体记录恢复结果。发现文档写着已完成但代码和证据对不上时，以真实代码为准纠偏，不盲信上个会话的口头总结。
* **多分支、worktree 协作与可选结构校验**：多 Agent 并行开发时使用独立分支或 `git worktree`，合并前必须协调任务 ID 并检查 `INDEX.md` 冲突。未提交文件不会在不同分支或 worktree 间自动共享，没有提交授权时必须在 `PROGRESS.md` 或 `CHECKPOINT-00N.md` 里标明工作区路径和可访问边界，严禁擅自 `commit`、`stash` 或 `reset`。任务规模变大后，可按需在 CI 里加入轻量脚本，检查编号冲突、指针完整性和链接有效性；脚本只验结构，不能替代真实功能验证和人工授权。

### 3. 交付与审查文档：靠审查循环与权限隔离确保实现可靠

让同一个会话自己写代码、自己宣布“没问题”最容易埋雷。任务目录后半段的 `IMPLEMENTATION`、`REVIEW`、`FIXES` 和 `REPORT`，专门用来把实施、审查、修复和验收拆开，靠独立审查循环把问题挡在合并之前：

* **先落盘实施报告，再送审**：标准和复杂任务在自检后生成 `IMPLEMENTATION-00N.md`，写清本轮实际完成项、增删改文件、设计取舍与计划偏差、接口和兼容性变化、逐条 `REQ`/`AC` 映射、实测命令结果与已知限制，不能贴整段 Git diff 或拿 `CHANGELOG` 充数。后续出现实质调整或重大修复需要重新交付时递增编号，不覆盖旧报告；最终验收汇总用的 `REPORT-00N.md` 也不能替代实施阶段本该生成的 `IMPLEMENTATION`。
* **证据绑定代码状态，变了就重评失效**：实施报告、测试记录和审查结论都绑定具体的基准提交、候选提交或未提交差异范围（含未提交改动时不能只记 `HEAD`）。一旦需求、方案、核心实现或环境发生实质变化，必须评估受影响的子任务、历史 `IMPLEMENTATION` 报告和审查结论是否失效，保留旧文档不删改，只对受影响范围重验，不拿旧提交的通过记录证明新代码。
* **独立审查、核实修复、复审循环**：独立审查 Agent 默认只读业务源码，对照真实代码、差异和实测结果出具 `REVIEW-00N.md`；若实施报告缺失或过期，会直接记为审查问题，绝不替开发代写。发现的问题分配稳定编号 `R-001`，跨轮复审不换号，复审新增 `REVIEW-002.md` 不覆盖旧报告。所有问题的当前状态和修复证据由 `FIXES.md` 唯一追踪，主开发 Agent 核实并做根因修复后不能自行把待复审问题标成 `VERIFIED`，必须交回独立审查 Agent 复验。阻断问题未清零就退回重修再复审，满足验收条件即停止循环，不搞无限优化。
* **各状态与权限独立切开**：实施完成、自检通过、独立审查通过、最终验收（`ACCEPTED`/`DONE`）、代码集成（`MERGED`）和正式发布（`RELEASED`）各自独立，不能互相推断。未经明确授权，Agent 不会擅自 `commit`、`push`、改版本号、碰他人未提交的改动或对外发布。

### 4. 这个仓库自己也是按这套提示词维护的

**真实案例：修复网页的场景补充串用（T-0010）。** 切换场景时，旧场景的任务补充会出现在新场景里。修复后，各场景分别保留自己的补充，单步留空时只回落到当前场景。可以对照 [实施与回归验证](docs/tasks/T-0010-web-scene-task-context/IMPLEMENTATION-001.md) → [独立复审](docs/tasks/T-0010-web-scene-task-context/REVIEW-002.md) → [验收归档](docs/tasks/T-0010-web-scene-task-context/REPORT-001.md)。

* 长期规则与工程基线：[AGENTS.md](AGENTS.md)、[docs/engineering.md](docs/engineering.md)、[docs/task-handoff.md](docs/task-handoff.md)
* 真实任务档案：[docs/tasks/INDEX.md](docs/tasks/INDEX.md) 中保留了 `T-0001` 到 `T-0009` 等完整任务记录。例如 [T-0008-next-step-guidance](docs/tasks/T-0008-next-step-guidance/) 里有两版 `SPEC`/`PLAN`、`DECISIONS.md`、三轮 `IMPLEMENTATION`、三轮 `REVIEW`、`FIXES.md`、`REPORT-001.md`，以及 `checkpoints/` 下的基线与候选 SHA256 校验和补丁文件。
* 自动化基线与结构校验：[tests/](tests/) 中的 `test_repo_baseline.py`、`test_task_records.py` 和 `verify_web.mjs`，通过 [.github/workflows/ci.yml](.github/workflows/ci.yml) 在本地和 CI 共用执行。

---

## 三、需要配置几个 Agent，分别做什么？

通常来说至少需要两个角色：**1 个主开发 Agent** 和 **1 个独立审查 Agent**。日常低风险小改动交给主开发 Agent 自己完成并自检就行；遇到核心功能、跨模块调整、架构变动或安全问题，再请独立审查 Agent 把关。

不需要两个程序或两种模型，在同一个工具里开两个会话就够了。

- **项目负责人（你）**：定目标、批方案、亲自验收；集成、推送、发布及删改数据等操作由你决定是否授权。
- **主开发 Agent**：梳理需求、按授权实施、自检并记录证据；核实审查意见并修复根因。
- **独立审查 Agent**：在独立会话中只读检查固定候选、复跑验证、记录问题并复审修复结果。

复杂或高风险任务可按需加专项 Agent 做架构评审、故障诊断或专项测试，或用独立 worktree 并行处理不冲突的任务。

---

## 四、平时怎么用这套提示词库推进项目？

日常开发可以顺着下面 6 步推进，每一步具体用哪份模板，去[配套网页](index.html)按场景查就行，Agent 完成任务后，在允许时会给出**下一步建议**。

### 1. 起步：先制定规则，再立项或调查

第一次用工具时，先把 `01` 号长期规则配进全局指令或项目的 `AGENTS.md`，让 Agent 默认守住几条底线：先看代码和证据再动手、不乱改架构、没经同意不提交也不发布。

从零做新项目时，先让主开发 Agent 把模糊想法理成可验收的规格；外部接口或技术路线吃不准的地方，先写个最小原型测通，别一上来就搭完整工程。需求清楚了，再规划整体架构和工程基础（目录结构、测试、CI、`AGENTS.md` 和任务记录规范）。如果是半路接手老项目，先让 Agent 只读跑一轮审计，摸清架构、命令、依赖和历史问题，再规划怎么补规范。

### 2. 大改动先看方案，中途改需求先停下来评估

遇到大功能、架构选型或重构，先让主开发 Agent 交文字方案和任务拆分。在你确认对应的 `SPEC`/`PLAN` 版本并划清授权范围之前，别放手让它大面积改业务代码。

开发到一半改主意很正常。方向一变，先停下来做一轮需求变更影响分析，更新 `SPEC`/`PLAN` 基准，顺便看一眼旧证据有没有失效，再接着往下写，省得 Agent 还照着旧目标埋头干活。

### 3. 按大小推进，跨天或换会话时留检查点

不用什么改动都走重流程。目标明确的小改动或普通 Bug，直接把现象和预期告诉主开发 Agent，让它查根因、做最小修改、补回归测试，再留一份简短的持久化记录，通常一个会话就能做完。

中大型任务或跨多天开发，就按获批的计划逐个子任务推进，边做边更新 `PROGRESS.md`。对话快满、想换模型、暂时停工，或者要跨分支和 worktree 交接时，随时存一份 `CHECKPOINT-00N.md`，把未提交文件的位置和可访问边界写清楚。下次新开会话，按标准恢复顺序读回 `TASK.md`、有效版本和代码状态就能接着做。

### 4. 自检、亲自体验，再做独立审查

代码改完、测试跑绿后，先让主开发 Agent 自检一遍。小改动核对轻量记录就行；重要功能或复杂变更，必须让它交出 `IMPLEMENTATION-00N.md`，对照验收标准写明实际改了什么、测试怎么跑的，不能只在聊天框里回一句“改好了”，也不能只改个 `CHANGELOG` 应付过去。

接着由你自己在真实环境里跑一遍，实际安装、操作一下，故意触发几个报错，别光看单元测试和截图。涉及重要改动、跨模块调整、架构或安全的任务，另开一个干净会话，交给独立审查 Agent 只读挑刺。查出问题后，主开发 Agent 逐条核实、修根因并更新 `FIXES.md`（若属重大调整或实质性修复需要重新交付，则递增生成新版 `IMPLEMENTATION`），再交回独立审查 Agent 复审。阻断问题没清完就退回重修再复审，满足验收条件就停，不用反复打磨。

### 5. 验收归档，合并和发布单独确认

测试、亲测和独立评审都通过后，完成最终验收并写好 `REPORT-00N.md`，把任务在 `TASK.md` 和 `INDEX.md` 中标为 `DONE`，按项目约定归档，顺手把长期有效的架构变化和命令补进项目文档。

验收通过只是任务做完了，不等于自动上线。合并分支、解决并行任务的编号和代码冲突、做发布前检查、正式发版或部署，都要由你核对最终候选并逐项授权。如果改版本号、更新变更日志或重新构建产生了新提交或新产物，外发前必须重新核对最终的提交 SHA、产物哈希，再把门禁重跑一遍。

### 6. 上线后的维护和应急处理

项目上线迭代久了，用户反馈多起来就先分流排优先级，上游依赖升级前先测兼容性。觉得代码或文档越来越乱时，先让独立审查 Agent 做一次只读健康度检查，分清到底是“整理文档就行”还是“真得系统重构”，别一嫌乱就冲动重写。

遇到线上严重故障、怀疑密钥泄露，或者眼看着 Agent 对着同一个 Bug 越改越乱、diff 越滚越大，别在原窗口里跟它死磕。立刻切到对应的应急流程，先停止目前活动、保住本地未提交的改动，再换干净视角定位根因恢复。

---

## 五、更多文档与项目信息

* **网页与使用手册**：[场景流程查询网页（index.html）](index.html) · [网页部署说明](网页部署说明.md) · [实战使用指南](使用指南.md) · [34 套提示词逐项使用手册](提示词逐项使用手册.md) · [提示词源文件目录](提示词/)
* **配套任务模板**：[持久化任务文档模板](配套文档/持久化任务文档模板.md)（提供面向其他项目的任务目录与文档模板示例）
* **协作与许可**：[贡献指南](贡献指南.md) · [变更日志](变更日志.md) · [许可证（GPL-3.0）](LICENSE) · [授权说明](授权说明.md)
* **本仓库维护入口**：[项目规则](AGENTS.md) · [工程与验证](docs/engineering.md) · [任务与交接](docs/task-handoff.md) · [任务索引](docs/tasks/INDEX.md)

本项目采用 [GNU GPL v3.0](LICENSE) 开源协议（详见[授权说明](授权说明.md)），全库文档公开，[场景流程查询网页](index.html)支持通过 GitHub Pages（`main` 分支 `/ (root)`）静态托管。新增模板及流程在外部项目中的长期实战效果仍在持续验证中，欢迎通过 Issue 或 PR 反馈。
