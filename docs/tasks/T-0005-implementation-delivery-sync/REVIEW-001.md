# 独立代码审查与验收报告 — Round 04（`REVIEW-04.md`）

- **审查对象**：34 篇提示词正文专项优化（引入 `IMPLEMENTATION-00N.md` 实施成果持久化、轻量任务四要素、有效实施报告指针、`CHANGELOG` 不替代实施记录及多 Agent 协作/恢复机制；对应实施者在对话中提供的修改说明，尚未建档为独立 `T-000N` 任务目录）
- **审查轮次**：第 1 轮独立审查（对应本次 34 篇提示词专项优化；沿用根目录既有独立编号审查序列 [REVIEW.md](../../archive/REVIEW.md) → [REVIEW-02.md](../../archive/REVIEW-02.md) → [REVIEW-03.md](../../archive/REVIEW-03.md) → 本报告 `REVIEW-04.md`，未修改前序报告）
- **对应规格 / 计划**：本轮未在 [docs/tasks/INDEX.md](../INDEX.md) 分配编号任务或创建 `SPEC-00N.md` / `PLAN-00N.md`（范围依据用户提供的实施修改说明与仓库长期规范 [AGENTS.md](../../../AGENTS.md)）
- **基准与候选状态**：本地 `main` 分支尚无提交（`No commits yet`）；工作区最近一轮修改时间为 `2026-11-27 01:57:20`–`02:03:47`，**仅修改了 [提示词/](../../../提示词) 下全部 34 份 `.md` 文件**，其余文件（含 `01:29:54` 生成的 [index.html](../../../index.html)、[AGENTS.md](../../../AGENTS.md)、[docs/](../..)、[tests/](../../../tests)、[配套文档/](../../../配套文档)、[使用指南.md](../../../使用指南.md)、[提示词逐项使用手册.md](../../../提示词逐项使用手册.md)）均未改动
- **审查环境**：Windows（DSH `workspace-write` 沙箱）、`Python 3.12.10`、`Node.js v24.18.0`
- **审查结论**：**未通过（仓库级门禁未通过）** — 34 篇提示词正文自身内容与格式经独立审查及临时重建测试均未发现缺陷；但因 [index.html](../../../index.html) 未随源码同步重建，导致必跑基线测试 `python -B -m unittest discover -s tests -v` 失败（`exit code 1`），且配套文档/协议/测试尚未同步，当前候选尚不可直接集成或发布。

---

## 1. 范围核实与独立检查方法

1. **文件改动范围核实**：通过文件时间戳核对 `2026-11-27 01:15` 之后的工作区变化，确认确实仅 [提示词/](../../../提示词) 全部 34 份 `.md` 被修改，与实施说明中“未写入任何非提示词文件、未重建 `index.html`”的声明一致。
2. **提示词正文逐篇审读与结构扫描**：直接审读并脚本扫描全部 34 篇提示词（重点核查 `01`、`07`、`08`、`09`–`14`、`15`–`21`、`22`–`24`、`25`–`29`、`30`–`32`、`33`–`34`），检查 Markdown 表格列数、围栏代码块闭合、行内反引号配对、占位符作用域、授权边界与规则间一致性。
3. **隔离临时副本重建验证**：在不修改工作区 [index.html](../../../index.html) 的前提下，于系统临时目录复制 `提示词/`、`网页源码/`、`tests/` 与 `提示词逐项使用手册.md`，独立执行 `write_index()` 重建并运行 `verify_web.mjs`。

---

## 2. 独立验证记录

| 验证项 | 执行命令 / 方法 | 环境 | 退出状态 | 实测结果 |
| --- | --- | --- | --- | --- |
| 仓库离线基线与任务结构全量测试 | `python -B -m unittest discover -s tests -v` | Python 3.12.10 / Windows DSH 沙箱 | **`1`（FAIL）** | `Ran 22 tests in 0.743s`：**21 项 `ok`，1 项 `FAIL`**（`test_index_html_matches_in_memory_build_bytes`：期望 `0242e5b07ef651144d30de027290a6e94bc4a249b71822ebb66f846b1ef73e73`，磁盘 `index.html` 为 `7ab5f04fa427b971808522dcb776271569e29a27ca2d563446ae51a5993f9c79`） |
| 临时副本重建网页与前端全量验证 | 复制至临时目录运行 `生成网页.py` + `node tests/verify_web.mjs` | Python 3.12.10 + Node.js v24.18.0 | `0`（PASS） | 临时构建成功（`42 scenarios, 34 prompts`）；`verify_web.mjs: PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)` |
| 仓库内现存 `index.html` 前端脚本校验 | `node tests/verify_web.mjs` | Node.js v24.18.0 | `0`（注：测的是旧产物） | 对旧快照 `index.html` 通过，**不覆盖本轮修改后的 34 篇提示词正文** |
| 全库 34 篇提示词 Markdown 结构扫描 | Python 检查表格列对齐、代码块围栏、行内反引号与 `Agent A/B` 称呼 | Python 3.12.10 | `0`（PASS） | 34 篇全部通过：无表格列错位、无未闭合围栏、无奇数反引号、无 `Agent A/B` 残留、无跨模板编号引用、`## 通用执行约束（适用于本任务）` 字节完全一致 |
| 真实浏览器与外部项目实战 | — | — | **未运行** | 无 GUI/无头浏览器交互实测；新引入的 `IMPLEMENTATION-00N.md` 机制与 34 篇提示词在真实 Coding Agent 项目中的实战效果待验证 |

---

## 3. 验收核对矩阵

| 审查维度 | 核查内容与证据 | 结论 |
| --- | --- | --- |
| **34 篇提示词核心机制设计** | `01`、`07`–`21`、`22`–`34` 已清晰分离 `PROGRESS.md`（动态进度）、`IMPLEMENTATION-00N.md`（特定候选正式实施交付）、`REVIEW-00N.md`（独立审查）、`FIXES.md`（问题台账，局部修复不强建新版实施报告，实质修复递增编号）、`REPORT-00N.md`（最终验收）与 `CHANGELOG`（用户可见变化）；禁止审查者代写实施报告，禁止为留记录擅自 `commit`/`push` | **通过** |
| **格式契约与兼容约束** | `test_prompts_format_placeholders_and_common_constraints`、`test_prompt_fields_are_inside_the_only_task_information_block`、`test_persistence_protocol_and_supporting_docs` 与 `test_text_files_utf8_no_bom_and_lf` 全部通过；临时副本生成网页并通过 168+ `assembled()` 用例 | **通过** |
| **安全与授权边界** | `08`/`22`/`24`/`30`/`31` 均保留人工明确授权与脱敏底线；`11`/`14`/`33` 明确禁止为保存轻量记录擅自提交/推送；`31` 明确安全实施记录须脱敏且不写入明文凭据 | **通过** |
| **构建产物同步与 CI 门禁** | [index.html](../../../index.html) 未随 [提示词/](../../../提示词) 重新生成，`python -B -m unittest discover -s tests -v` 实际失败（退出码 `1`），违反 [AGENTS.md](../../../AGENTS.md) 产物同步约束且会导致 [.github/workflows/ci.yml](../../../.github/workflows/ci.yml) 失败 | **未通过（`R-001`）** |
| **配套文档、本库协议与测试同步** | [配套文档/持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)、[提示词逐项使用手册.md](../../../提示词逐项使用手册.md)、[docs/task-handoff.md](../../task-handoff.md)、[tests/test_task_records.py](../../../tests/test_task_records.py) 与 [变更日志.md](../../../变更日志.md) 尚未同步 `IMPLEMENTATION-00N.md` 规则（实施者已列入后续待办） | **待同步（`R-002`）** |

---

## 4. 发现清单

### R-001 · [index.html](../../../index.html) 未随 34 篇提示词更新重新生成，导致基线测试与 CI 门禁失败

- **严重级别**：**P1**（发布/集成阻断项：关键自动化校验失败）
- **位置**：[index.html](../../../index.html)（当前 SHA-256 `7ab5f04fa427b971808522dcb776271569e29a27ca2d563446ae51a5993f9c79`）与 [tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 141–152 行（`test_index_html_matches_in_memory_build_bytes`）
- **触发条件**：在当前工作区直接运行仓库标准门禁命令 `python -B -m unittest discover -s tests -v` 或触发 CI [.github/workflows/ci.yml](../../../.github/workflows/ci.yml)。
- **实际结果**：测试退出码为 `1`（`FAILED (failures=1)`），报错 `index.html is out of sync`；当前 [index.html](../../../index.html) 中内嵌的 34 套提示词文本仍为本轮修改前的旧快照。
- **预期行为**：修改 [提示词/](../../../提示词) 后必须运行 `python -B 网页源码/生成网页.py` 同步更新 [index.html](../../../index.html)，使 `unittest` 与 CI 全部退出码 `0` 且静态网页用户可获取最新提示词。
- **影响范围**：所有本地离线门禁、CI 流水线、以及直接打开 [index.html](../../../index.html) 使用提示词的网页用户。
- **根因线索**：本轮实施阶段按对话范围限定仅修改 [提示词/](../../../提示词) 目录并有意暂缓重建根目录 [index.html](../../../index.html)（见实施说明第 5.1/5.2 节），未作为代码错误遗漏，但客观上使仓库处于不可集成/不可发布的半成品状态。
- **最小修复建议**：在获准更新产物的独立任务或收尾步骤中，执行 `python -B 网页源码/生成网页.py` 重新生成 [index.html](../../../index.html)（预期新 SHA-256 为 `0242e5b07ef651144d30de027290a6e94bc4a249b71822ebb66f846b1ef73e73`）。
- **复验方法**：执行 `python -B -m unittest discover -s tests -v` 与 `node tests/verify_web.mjs`，确认退出码均为 `0`。

### R-002 · 配套模板、使用手册、本库任务协议、结构校验与变更日志尚未同步 `IMPLEMENTATION-00N.md` 机制

- **严重级别**：**P2**（已知跨文档/协议未同步范围，不阻断 34 篇提示词文本正确性，但影响全库工程一致性）
- **位置**：[配套文档/持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)、[提示词逐项使用手册.md](../../../提示词逐项使用手册.md)（如第 135、283、293、339 行）、[使用指南.md](../../../使用指南.md)、[README.md](../../../README.md)、[贡献指南.md](../../../贡献指南.md)、[docs/task-handoff.md](../../task-handoff.md)、[tests/test_task_records.py](../../../tests/test_task_records.py)、[tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py)、[变更日志.md](../../../变更日志.md)
- **触发条件**：对比新版 `07`/`17`/`18`/`19`/`20`/`21` 提示词与仓库配套模板、手册及自动化结构校验脚本。
- **实际结果**：
  1. [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md) 的 `A1`–`A11` 与 `附录 D` 仍未包含 `IMPLEMENTATION-00N.md` 模板及 `TASK.md` 候选/有效实施报告指针。
  2. [提示词逐项使用手册.md](../../../提示词逐项使用手册.md) 对 `07`/`17`/`18`/`21` 的说明仍沿用旧文档列表（未体现 `IMPLEMENTATION-00N.md`）。
  3. [docs/task-handoff.md](../../task-handoff.md)、[tests/test_task_records.py](../../../tests/test_task_records.py) 与 [tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 尚未纳入新协议校验；[变更日志.md](../../../变更日志.md) 尚未登记本轮改动；[docs/tasks/INDEX.md](../INDEX.md) 尚无本轮任务编号登记。
- **预期行为**：按实施说明第 5.2 节规划，在后续获授权任务中将配套模板、手册指南、本库协议与回归测试同步升级并与 34 篇提示词保持单一事实来源一致。
- **最小修复建议**：按项目任务协议建档并分批更新上述配套文件与测试断言后重新生成 [index.html](../../../index.html)。
- **复验方法**：复核上述文档与新增回归测试，运行 `python -B -m unittest discover -s tests -v` 与 `node tests/verify_web.mjs` 全通过。

---

## 5. 未验证事项与剩余风险

1. **真实项目实战效果**：新增 `IMPLEMENTATION-00N.md` 多轮交付、轻量任务四要素及 34 篇提示词在真实 Coding Agent 外部项目中的上下文负担与执行效果尚未经过真实项目验证。
2. **真实浏览器与线上 Pages**：受限于无浏览器环境与未重建根目录产物，网页端新文本在真实桌面/移动浏览器的展示与交互仍待后续同步产物后验证。
3. **Git 历史基线**：本地 `main` 仍为 `No commits yet`，尚未建立可对比 `git diff` 的基准提交。

---

## 6. 结论与复审建议

### 结论：**未通过（仓库级门禁未通过；34 篇提示词正文内容修改通过）**

**明确理由**：
1. 本轮修改的 34 篇提示词正文经逐篇审读、结构脚本扫描与临时副本重构验证，**内容设计、格式契约与安全授权边界均无缺陷**，如实符合实施说明中的范围边界。
2. 然而当前仓库中 [index.html](../../../index.html) 与 [提示词/](../../../提示词) 源码处于不同步状态，标准门禁 `python -B -m unittest discover -s tests -v` 实际失败（`R-001` · P1），且配套文档/协议/测试尚待同步（`R-002` · P2）。依据独立审查规则，关键验证失败时不得对仓库候选判通过。

### 建议修复优先级与下一轮复审范围

1. **优先处理（P1 · `R-001`）**：在获得同步产物授权后运行 `python -B 网页源码/生成网页.py` 更新 [index.html](../../../index.html)，使 `unittest` 与 `verify_web.mjs` 对同一最终产物全数通过。
2. **建议接续推进（P2 · `R-002`）**：按既定任务协议分配任务编号，分批同步 [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)、[提示词逐项使用手册.md](../../../提示词逐项使用手册.md)、[docs/task-handoff.md](../../task-handoff.md)、自动化结构/基线测试及 [变更日志.md](../../../变更日志.md) 后再重建 [index.html](../../../index.html)。
3. **下一轮复审范围**：核对重建后的 [index.html](../../../index.html) 哈希与两项全量测试结果（若 `R-002` 同步实施则一并审查受影响配套文件与新增测试断言）。
