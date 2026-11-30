# 独立代码审查与验收报告 — Round 01（`audit-remediation`）

- **审查对象**：`audit-remediation` 轮次开发成果（基于 [AUDIT.md](../../archive/AUDIT.md) 与 [SPEC.md](SPEC.md)）
- **审查方式**：独立只读审查、独立复现与离线验证（未修改任何业务源码、提示词或生成产物）
- **基准与 Git 状态**：工作区于 `2026-11-26 16:46:21` 初始化了本地 Git（分支 `main`，`No commits yet`，57 个文件均为 untracked，无基准提交与 `git diff` 基线）；文件修改时间显示本轮改动集中在 `2026-11-26 16:34:59`–`16:40:27`
- **审查环境**：Windows（PowerShell 沙箱）、`Python 3.12.10`、`Node.js v24.18.0`、`git 2.51.1`
- **审查结论**：**未通过（待修复 P1 缺陷并完成复审与真实浏览器验收）**

---

## 1. 审查范围与现场核实

### 1.1 核实的本轮主要变更文件（依据文件时间戳与内容对照 [AUDIT.md](../../archive/AUDIT.md) / [REPORT.md](../engineering-baseline/REPORT.md)）

- 模板与文档修复：
  - [配套文档/持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)（附录 D 编号修正，`FR-001`）
  - [提示词/05-长期维护与项目治理/27-项目健康度检查与技术债务评估.md](../../../提示词/05-长期维护与项目治理/27-项目健康度检查与技术债务评估.md) 与 [28-文档与知识治理.md](../../../提示词/05-长期维护与项目治理/28-文档与知识治理.md)（补齐 `## 通用执行约束（适用于本任务）`，`FR-002`）
  - [变更日志.md](../../../变更日志.md)（章节时序与历史打包标注整理，`FR-007`）
- 网页构建与前端源码：
  - [网页源码/生成网页.py](../../../网页源码/生成网页.py)（`ROLE_LABELS` 单一数据源、`validate_prompt_text()`、`newline='\n'`、正则清理，`FR-003` / `FR-004` / `FR-006`）
  - [网页源码/页面模板.html](../../../网页源码/页面模板.html)（移除硬编码 `const roles` 与静态指标 `34`/`7`、修复 `openPrompt()`/`saveDraft()` 草稿同步、调整 `assembled()` 边界处理、补齐可访问性与源码格式化，`FR-004` / `FR-005` / `FR-006` / `FR-008`）
  - [index.html](../../../index.html)（重新生成产物，SHA256 `70DCDF4FC31EAC354D041FC3C7857C86A2ADCFC1CD9AF680139E7752D4B92D98`）
- 测试与配套说明：
  - [tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py)、[tests/verify_web.mjs](../../../tests/verify_web.mjs)、[AGENTS.md](../../../AGENTS.md)、[网页部署说明.md](../../../网页部署说明.md)、[贡献指南.md](../../../贡献指南.md)、[SPEC.md](SPEC.md)

### 1.2 边界与授权核实

- 仍保留 0 外部 URL、0 运行时第三方依赖，未擅自创建 `LICENSE` 或修改 [授权说明.md](../../../授权说明.md)。
- 未对 32 份原有提示词的正文通用约束做抽离删除（符合 `SPEC.md` 非目标与 `AUD-010`）。
- 34 份提示词除 `27`、`28` 补齐尾部通用约束外，其余 32 份保持原始快照时间戳（`15:49:48`）。

---

## 2. 独立验证记录

> 以下全部命令均由审查者在只读状态下独立复跑。

| 验证项 | 执行命令 / 方法 | 环境 | 退出状态 | 实测结果 |
| --- | --- | --- | --- | --- |
| Git 状态与产物哈希 | `git status -uall` / `Get-FileHash index.html` | Git 2.51.1 / Windows | `0`（`git log` 无提交） | `main` 分支 `No commits yet`；`index.html` SHA256 `70DCDF4FC31EAC354D041FC3C7857C86A2ADCFC1CD9AF680139E7752D4B92D98` |
| Python 离线基线测试 | `python -B -m unittest discover -s tests -v` | Python 3.12.10 | `0` | `Ran 11 tests` 全部 `OK` |
| Node.js 生产脚本校验 | `node tests/verify_web.mjs` | Node.js v24.18.0 | `0` | `PASS`（102 组 `assembled()` 常规用例 + 边界用例 + DOM 状态/可访问性模拟，42 场景，47 DOM ID） |
| Windows `newline='\n'` 内存构建一致性 | 内存调用 `build_page(root)` 并以 `io.TextIOWrapper(..., newline='\n')` 编码比对 `index.html` 字节 | Python 3.12.10 | `0` | `has CRLF: False`；`sha256 match: True` |
| `DATA` 字段消费与手工核对 | Python 遍历 `DATA.prompts`/`DATA.scenarios` 全部键并对照 `页面模板.html` 与 `提示词逐项使用手册.md` | Python 3.12.10 | `0` | 12 个 prompt 键、6 个 scenario 键全部被前端消费，无死载荷；34 条 `ROLE_LABELS` 与手册「交给谁」语义一致 |
| `assembled()` 仅填补充说明专项复现 | Node.js `vm` 提取真实 `assembled()`，对 `02`–`34` 共 33 套模板输入 `{ values: {}, context: '测试补充' }` | Node.js v24.18.0 | `0`（发现缺陷） | **33 / 33 套模板均丢失 `- 补充说明` 与正文之间的空行**（见 `R1-001`） |
| 真实浏览器手动 UI/UX 与剪贴板体验 | — | — | **未运行** | 无无头浏览器；桌面/移动端视口、真实 `<dialog>` 焦点、`Clipboard API`/`execCommand` 与下载未实测 |

---

## 3. 验收标准矩阵

| AC ID | 对应需求 | 实现证据 | 独立验证证据 | 结论 |
| --- | --- | --- | --- | --- |
| `AC-001` | `FR-001` | [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md) 第 185–189 行已更新为 `08/09`、`34`、`18`、`19`、`20`、`21` | `test_appendix_d_and_non_historical_template_references` 通过；全库非历史 `.md` 扫描无残余旧引用 | **通过** |
| `AC-002` | `FR-002` | [27](../../../提示词/05-长期维护与项目治理/27-项目健康度检查与技术债务评估.md) 与 [28](../../../提示词/05-长期维护与项目治理/28-文档与知识治理.md) 末尾已补齐 `## 通用执行约束（适用于本任务）` | `test_prompts_format_placeholders_and_common_constraints` 验证全部 34 份该区块字节完全一致，且 `index.html` 同步更新 | **通过** |
| `AC-003` | `FR-003` | [生成网页.py](../../../网页源码/生成网页.py) 第 119 行使用 `open('w', encoding='utf-8', newline='\n')`；第 79 行已去除 `.replace('\\[ ', '\\[')` | 内存模拟 `newline='\n'` 写入与磁盘 `index.html` SHA256 一致且无 `\r\n`；另有测试写法建议见 `R1-003` | **通过** |
| `AC-004` | `FR-004` | `const roles` 与 `<strong>34</strong>`/`<strong>7</strong>` 已移除；`ROLE_LABELS` 注入 `DATA.prompts[].role`；指标改为动态赋值 | Python 全字段扫描确认无未消费死载荷；`verify_web.mjs` 验证 `42`/`34`/`7` 动态展示及 34 条角色非空 | **通过** |
| `AC-005` | `FR-005` | [页面模板.html](../../../网页源码/页面模板.html) 第 1428–1430、1452–1459 行引入 `contextTouched` 标志且仅在输入时写草稿 | Node.js `domSandbox` 模拟验证各场景状态切换通过；**真实浏览器手动验收待执行** | **待真实浏览器验收** |
| `AC-006` | `FR-006` | `validate_prompt_text()` 校验结构与负向用例通过；**但 `assembled()` 修改导致“仅填补充说明”时丢失空行** | Node.js 实测 `02`–`34` 全部 33 套模板在仅填补充说明时均出现段落粘连（`R1-001`） | **未通过（`R1-001`）** |
| `AC-007` | `FR-007` | [变更日志.md](../../../变更日志.md) 按时间倒序重排，历史 26 套版 ZIP 记录已明确标注适用早期版本 | 人工通读检查无时序冲突；`test_markdown_relative_links` 全库 0 断链 | **通过** |
| `AC-008` | `FR-008` | 搜索 `<svg>` 含 `aria-hidden="true"`、`#mainTabs` 支持 `ArrowLeft`/`ArrowRight`、`#emptyRoute` 新增 `#clearFilters` 按钮、CSS/JS 已格式化 | Node.js DOM 模拟与属性断言通过；**真实浏览器桌面/移动视口手动验收待执行** | **待真实浏览器验收** |

---

## 4. 发现清单

### R1-001 · `assembled()` 在仅填写「补充说明 / 本轮任务补充」而模板字段留空时吞掉字段区与正文之间的空行

- **严重级别**：**P1**（重要功能回归，发布前应修复）
- **位置**：[网页源码/页面模板.html](../../../网页源码/页面模板.html) 第 1481–1485 行（`assembled()` 函数），及生成产物 [index.html](../../../index.html) 第 1481–1485 行；测试漏检位置：[tests/verify_web.mjs](../../../tests/verify_web.mjs) 第 95–102 行。
- **触发条件**：在静态网页打开 `02`–`34` 任一提示词模板，保留模板自身所有 `- 字段：【提示】` 输入框为空，仅在主页面「本轮任务补充」或弹窗「补充说明」填写任意内容，查看预览、复制或下载成品。
- **实际结果**：
  1. 第 1469–1477 行移除空字段行后，`## 本次任务信息\n\n- 字段...\n\n正文` 变成 `## 本次任务信息\n\n\n正文`。
  2. 第 1481–1485 行使用贪婪正则 `/^## 本次任务信息\r?\n+/m` 吞掉了全部 3 个换行符，并只写回单个 `\n`：
     ```js
     result = result.replace(
       /^## 本次任务信息\r?\n+/m,
       () => '## 本次任务信息\n\n- 补充说明：' + formatValue(supplement) + '\n'
     );
     ```
  3. 实测全部 33 套可填写模板（`02`–`34`）均输出粘连文本，例如：
     ```markdown
     ## 本次任务信息

     - 补充说明：测试补充
     请优先从当前仓库和任务记录中核实尚不明确的信息；无法确认的内容标为待确认，不自行假设需求或授权。
     ```
- **预期行为**：当补充说明下方没有其他已保留的 `- 字段：值` 列表项时，应在 `- 补充说明：...` 与后续正文之间保留一个空行（`\n\n`）；当下方仍有已保留字段时，保持单换行 `\n` 连接列表项。
- **影响范围**：全部 33 套任务模板（`02`–`34`），且主页面「本轮任务补充（`#taskContext`）」正是针对“无需逐个填写模板子字段、只补通用背景”的常见高频场景。在 Markdown 语法中缺少空行会导致首段正文被解析为列表项续行。
- **证据与根因线索**：原版本替换固定字符串 `'## 本次任务信息\n\n'` 时恰好保留了字段块结尾的空行；本轮为适配无空行边界将正则改为 `\r?\n+`（贪婪匹配所有换行）但替换结果仍固定以单 `\n` 结尾。`verify_web.mjs:99` 仅做 `includes('## 本次任务信息\n\n- 补充说明：line1\n  line2 $1 $&')` 子串检查而未检查其后是否为 `\n\n`，导致回归漏过测试。
- **最小修复建议**：
  1. 在 `assembled()` 记录插入补充说明前已保留的字段数（`const hasKeptFields = keptCount > 0;`），若 `hasKeptFields` 为假（或后方不紧跟 `- ` 列表项），在 `- 补充说明：` 行尾使用 `\n\n`（文末仍由 `trim() + '\n'` 规范化）。
  2. 在 `tests/verify_web.mjs` 中对 `02`–`34` 的补充说明用例补充检查 `- 补充说明：line1\n  line2 $1 $&\n\n`（随后接正文首行），并保留已有边界用例。
  3. 重新运行 `python 网页源码/生成网页.py` 更新 `index.html`。
- **复验方法**：执行 `node tests/verify_web.mjs` 与 `python -B -m unittest discover -s tests -v`，确认 `02`–`34` 在“仅填补充说明”、“仅填部分字段 + 补充说明”、“全填 + 补充说明”及 FR-006 负向边界用例均格式正确。

### R1-002 · 任务状态过早标记为 `COMPLETED`，且缺乏本轮过程记录与 Git 基准提交

- **严重级别**：**P2**
- **位置**：[AGENTS.md](../../../AGENTS.md) 第 61 行、[docs/tasks/audit-remediation/SPEC.md](SPEC.md) 第 4 行及 `.git` 仓库状态。
- **触发条件**：核对项目规范、活动任务索引与实际验证完成度。
- **实际结果**：
  1. `AGENTS.md:61` 与 `SPEC.md:4` 均将 `audit-remediation` 标为 `COMPLETED`，但两者同时注明 `真实浏览器手动验收待用户确认`，且当时尚未完成独立代码审查与 `R1-001` 修复，不符合 [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md) 第 102、169 行“实施完成和独立验收通过分开记录”“没有验收证据不能标 DONE”的约定。
  2. `docs/tasks/audit-remediation/` 目录下无 `PROGRESS.md` 或 `REPORT.md` 记录本轮实施改动范围与验证详情。
  3. `.git` 在本轮修改完成（`16:40:27`）之后的 `16:46:21` 才初始化且尚未创建任何提交（`No commits yet`），无法用 `git diff` 隔离 `engineering-baseline` 与 `audit-remediation` 两轮改动。
- **影响范围**：后续会话与验收人员可能因 `COMPLETED` 状态误判已全部验收通过；缺乏提交历史增加了独立审查核对净增量的成本。
- **最小修复建议**：在完成 `R1-001` 修复、复审及真实浏览器手动验收前，将 `AGENTS.md` 与 `SPEC.md` 状态调整为 `IN_PROGRESS` / `PENDING_REVIEW`；获维护者授权后，将基线与已验收改动形成明确本地 Git 提交。
- **复验方法**：核对 `AGENTS.md`、`SPEC.md` 状态字段、`REPORT.md` 验收记录与 `git log`。

### R1-003 · `tests/test_repo_baseline.py` 部分断言偏重源码字符串匹配而非真实行为校验

- **严重级别**：**P2**
- **位置**：[tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 28–31 行、第 94 行；[.github/workflows/ci.yml](../../../.github/workflows/ci.yml) 第 14 行。
- **触发条件**：检查测试是否在真实缺陷出现时必然失败。
- **实际结果**：
  1. `test_generator_script_uses_lf_and_clean_regex`（第 30 行）只断言 `生成网页.py` 文本中存在 `"newline='\\n'"`，不真正执行写入路径验证无 `\r\n`。
  2. `test_web_template_single_source_and_a11y`（第 94 行）仅检查 `aria-hidden="true"` 是否存在于 `页面模板.html` 全文，但 `<span class="mark" aria-hidden="true">V</span>` 原先就有该属性，因此即使搜索图标 `<svg>` 遗漏 `aria-hidden="true"`，该 Python 测试也不会报错（当前依赖 `verify_web.mjs:332` 兜底）。
  3. CI 工作流仅配置了 `ubuntu-latest`，不会直接测试 Windows `os.linesep == '\r\n'`。
- **影响范围**：仅运行 Python 测试时对这两项回归的拦截力不足。
- **最小修复建议**：将第 94 行改为精确检查搜索框 `<svg ... aria-hidden="true">`；为 `生成网页.py` 的写入逻辑增加临时输出或包装流测试，实际校验写出字节不含 `\r\n`。
- **复验方法**：临时移除 `<svg>` 的 `aria-hidden="true"` 或将 `newline` 改为 `None`，确认测试准确失败后还原。

### R1-004 · 维护文档未明确标注 `生成网页.py` 的最低 Python 版本要求（`3.10+`）

- **严重级别**：**P3**
- **位置**：[网页部署说明.md](../../../网页部署说明.md) 第 20 行、[网页源码/生成网页.py](../../../网页源码/生成网页.py) 第 52、70、76–77 行。
- **证据与影响**：`生成网页.py` 使用 `str | Path`、`Path | None`（PEP 604，需 Python 3.10+）与 `dict[int, ...]`（需 Python 3.9+），而 `网页部署说明.md` 仅写“仅需 Python 3 标准库”。在 Python 3.8 / 3.9 环境直接运行会报 `TypeError`。
- **最小修复建议**：在 [网页部署说明.md](../../../网页部署说明.md) 与 [AGENTS.md](../../../AGENTS.md) 明确标注 `Python 3.10+`（或加 `from __future__ import annotations` 并将要求标为 `Python 3.9+`）。

---

## 5. 未验证事项与剩余风险

1. **真实浏览器手工体验与兼容性（阻断 `AC-005` / `AC-008` 最终验收）**：当前沙箱无无头浏览器，尚未在桌面端与移动端浏览器（尤其是 `file://` 本地双击打开场景）实测 `<dialog>` 渲染与焦点管理、键盘 `ArrowLeft`/`ArrowRight` 切换 Tab、空筛选「清除筛选」、Clipboard API / `execCommand` / `#copyDialog` 回退及 `.md` 文件下载。
2. **远程 GitHub Actions 执行**：`.github/workflows/ci.yml` 尚未推送至 GitHub 仓库实际运行验证。
3. **34 套提示词实战有效性**：仍如 [README.md](../../../README.md) 声明，尚待真实 Coding Agent 项目运行验证。

---

## 6. 审查结论与下一步建议

### 结论：**未通过**

**明确理由**：
1. 本轮 `FR-006` 引入了已证实的 **P1** 功能回归（`R1-001`）：在仅填写「本轮任务补充 / 补充说明」而保留模板字段为空时，全部 33 套模板（`02`–`34`）的成品输出丢失 `- 补充说明` 与正文之间的空行。
2. `AC-005` 与 `AC-008` 明确的**真实浏览器手动验收**尚未执行，且任务状态已在验收前被标为 `COMPLETED`（`R1-002`）。

### 建议修复优先级与复审范围

1. **必须先修（P1）**：修复 `R1-001`（`页面模板.html` 的 `assembled()` 补充说明空行逻辑），补齐 `tests/verify_web.mjs` 精确断言并重新执行 `python 网页源码/生成网页.py` 更新 `index.html`。
2. **建议同步处理（P2）**：
   - 处理 `R1-002`：回调 `AGENTS.md` / `SPEC.md` 状态为待验收状态，补齐本轮修复/自检记录；待用户授权后建立干净 Git 提交。
   - 处理 `R1-003`：加强 `tests/test_repo_baseline.py` 中对 `<svg aria-hidden="true">` 与 LF 写入行为的真实断言。
3. **可选（P3）**：补充 `Python 3.10+` 版本说明（`R1-004`）。
4. **下一轮复审范围（按模板 19 → 20）**：针对 `R1-001`～`R1-003` 的修改 diff、重新生成的 `index.html`、`python -m unittest discover -s tests -v`、`node tests/verify_web.mjs`，以及用户或实施者补充的**真实浏览器手动验收记录（`AC-005` / `AC-008`）**。
