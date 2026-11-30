# Review Remediation Ledger — Round 01 & Round 02 (`audit-remediation`)

- **关联审查报告**：[REVIEW-01.md](REVIEW-01.md)、[REVIEW-02.md](REVIEW-02.md)（两份原始审查报告均完整保留，未修改）
- **关联需求规格**：[SPEC.md](SPEC.md)
- **项目规范基线**：[AGENTS.md](../../../AGENTS.md)、[持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)
- **当前阶段**：[Round 03 独立复审][review3]已关闭 `R2-001` 及 `R1-003` 余项；仅余 `AC-005`/`AC-008` 真实浏览器手动验收与 Git 提交授权，未归档。

---

## 1. 发现项核实与处理台账

### 1.1 Round 01 发现项（基于 [REVIEW-01.md](REVIEW-01.md) 与 [REVIEW-02.md](REVIEW-02.md) 复审结论）

| 审查 ID | 原严重度 | 核实结论与真实代码证据 | 实际优先级 | 根因分析 | 拟处理方式 / 修改位置 | 验收标准 | 状态 | 负责人 / 授权 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `R1-001` | P1 | **确认存在（已复现并已由 Round 02 复审关闭）**。[页面模板.html](../../../网页源码/页面模板.html) 第 1478–1491 行已修复 `assembled()` 空行吞并问题；[verify_web.mjs](../../../tests/verify_web.mjs) 第 94–197 行已补齐 `02`–`34` 补充说明与边界用例。 | **P1** | 贪婪正则 `/^## 本次任务信息\r?\n+/m` 未区分下方是否仍有保留字段。 | 已在 [页面模板.html](../../../网页源码/页面模板.html) 第 1478–1491 行按 `hasKeptFields` 控制 `\n` / `\n\n` 并重新生成 [index.html](../../../index.html)。 | `node tests/verify_web.mjs` 168 组用例及边界用例通过（[REVIEW-02.md](REVIEW-02.md) 已复跑通过）。 | **复审通过** | Agent（Round 02 独立复审已关闭） |
| `R1-002` | P2 | **确认存在（文档子项已关闭；Git 提交仍暂缓待授权）**。[AGENTS.md](../../../AGENTS.md) 第 61 行与 [SPEC.md](SPEC.md) 第 4 行状态已回调，[FIXES.md](FIXES.md) 与 [PROGRESS.md](PROGRESS.md) 已同步；`.git` 仍为 `No commits yet`。 | **P2** | 前期过早标记 `COMPLETED`；Git 提交历史策略待维护者决定。 | 1) 文档状态与台账已更新；<br>2) Git 初始提交继续暂缓，待维护者明确授权后执行。 | 任务状态与未决项一致；获授权后形成干净 Git 提交。 | **复审通过**（文档子项）/ **暂缓**（Git 提交待授权） | 文档：Agent（Round 02 已关闭）；Git 提交：待维护者授权 |
| `R1-003` | P2 | **部分关闭，余项转列 `R2-001`**。[REVIEW-02.md](REVIEW-02.md) 确认 `test_web_template_single_source_and_a11y` 第 101 行 `<div class="search-wrap">\s*<svg\b[^>]*\baria-hidden="true"` 精确断言与 `write_index()` 抽出均有效通过；但新增的 `tempfile.TemporaryDirectory()` 写盘测试在 Windows `workspace-write` 沙箱报错失败（转列 `R2-001`）。 | **P2** | Round 01 仅覆盖了无沙箱 ACL 限制的运行方式，未预见 Windows 受限沙箱下 `mkdtemp(0o700)` 的 ACL 剥离行为。 | `<svg aria-hidden="true">` 与 `write_index()` 保持；写盘测试目录创建改为默认权限 `mkdir()`（见 `R2-001`）。 | 见 `R2-001` 验收标准。 | **复审通过**（余项见 `R2-001` 与 [REVIEW-03.md][review3]） | Agent（本轮模板 19 授权） |
| `R1-004` | P3 | **确认存在（已由 Round 02 复审关闭）**。[AGENTS.md](../../../AGENTS.md) 第 20、34 行与 [网页部署说明.md](../../../网页部署说明.md) 第 20 行已明确标注 `Python 3.10+` 标准库。 | **P3** | 维护文档未标注 PEP 604 语法所需的最低 Python 版本。 | 已在两处维护文档明确标注 `Python 3.10+`。 | 文档描述与 `生成网页.py` 语法要求一致（[REVIEW-02.md](REVIEW-02.md) 已关闭）。 | **复审通过** | Agent（Round 02 独立复审已关闭） |

### 1.2 Round 02 新发现项（基于 [REVIEW-02.md](REVIEW-02.md)）

| 审查 ID | 原严重度 | 核实结论与真实代码证据 | 实际优先级 | 根因分析 | 拟处理方式 / 修改位置 | 验收标准 | 状态 | 负责人 / 授权 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `R2-001` | P2 | **确认存在（可从机制与代码复核确认）**。[tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 原第 33–38 行调用 `tempfile.TemporaryDirectory()`，其内部 `tempfile.mkdtemp()` 在 Windows 下调用 `os.mkdir(path, 0o700)`；[REVIEW-02.md](REVIEW-02.md) 第 27–28 行实测证明：在 DSH `workspace-write` 沙箱中 `os.mkdir(p, 0o700)` 导致 `PermissionError: [Errno 13] Permission denied`，而默认权限 `os.mkdir(p)` 可正常写入（注：当前修复会话处于 `danger-full-access` 模式，无法直接以 `workspace-write` 受限令牌复跑该报错，需由独立复审在 `workspace-write` 沙箱复跑最终确认）。 | **P2（必修，阻断受限沙箱基线测试通过）** | CPython 在 Windows 下对 `mode == 0o700` 会构建显式不继承父目录 `TEMP` ACL 的安全描述符，导致受限沙箱令牌失去新建子目录写/删权限。 | 修改 [tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 5–11、36–45 行：改用 `Path(tempfile.gettempdir()) / f"vibe_sop_write_test_{os.getpid()}_{uuid.uuid4().hex[:8]}"` 配合默认权限 `tmp_dir.mkdir()`（继承父目录 `TEMP` ACL），并在 `try ... finally: shutil.rmtree(tmp_dir, ignore_errors=True)` 中清理，保留真实写盘 LF 字节校验。 | 在常规 Windows/Linux 环境与 DSH `workspace-write` 沙箱下运行 `python -B -m unittest discover -s tests -v`，均稳定输出 `Ran 11 tests` 全部 `OK`（退出码 `0`），且不在 `TEMP` 残留临时目录。 | **VERIFIED**（[REVIEW-03.md][review3]） | Round 03 独立复审 |

---

## 2. 暂缓、驳回及外部阻塞依据

- **无误报/驳回项**：`R1-001`～`R1-004` 与 `R2-001` 经对照真实源码与审查复现证据，均成立。
- **暂缓项（`R1-002` 子项：建立 Git 初始提交）**：
  - 原因：工作区当前为 `main` 分支 `No commits yet`（58 个未跟踪文件混合了原始仓库快照、`engineering-baseline`、`audit-remediation` 与多轮修复）。建立基线提交的历史组织方式属于维护者授权边界，不在本轮修复范围内。
  - 解除条件：维护者明确批准 Git 提交策略（例如全量基线提交或拆分提交）。
  - 风险：未提交前无法直接以 `git diff <commit>` 隔离历史轮次，但不影响代码与文档正确性。
- **受阻 / 未关闭的外部验收门禁（非代码缺陷，继续阻断任务最终归档）**：
  - **`AC-005` 与 `AC-008` 真实浏览器手动验收**：当前 CLI 环境无真实/无头浏览器交互能力，尚未在真实桌面与移动视口浏览器（含本地双击 `file://` 打开 `index.html`）实测 `<dialog>` 焦点、键盘 `ArrowLeft`/`ArrowRight` 切换 Tab、空筛选「清除筛选」、Clipboard API / `execCommand` / `#copyDialog` 回退与 `.md` 下载。
  - 解除条件：维护者或具备真实浏览器环境的验收人员完成实测并补充验收记录到 [PROGRESS.md](PROGRESS.md) 或报告。

---

## 3. 完整验证结果与下一轮复审范围

### 3.1 验证记录（Round 01 + Round 02）

| 验证项 | 命令 | 环境 | 退出状态 | 实测结果 |
| --- | --- | --- | --- | --- |
| Round 01 `R1-001` 修复前失败复现 | `node tests/verify_web.mjs`（先补断言、未改 `页面模板.html` 时） | Node.js v24.18.0 / Windows | `1`（预期失败） | `AssertionError: Prompt 2: supplement-only output must keep blank line before body` |
| Round 01 `R1-003` 负向拦截复现 | Python 内存临时移除 `<svg>` `aria-hidden="true"`；Windows 默认 `newline=None` 写入 | Python 3.12.10 / Windows | `0`（预期检出） | 移除 `<svg aria-hidden="true">` 后正则失败；默认 `newline=None` 写出 `\r\n` |
| 静态网页产物一致性 | `python 网页源码/生成网页.py` / `index.html` SHA256 | Python 3.12.10 / Windows | `0` | SHA256 `215584C30EE7C4B7EA4E9ABCEA57C307CE5A5B4FDDEC79778D2260497C08B507`（本轮未修改网页源码与 `index.html`） |
| Round 02 `R2-001` 修复后 Python 全量测试 | `python -B -m unittest discover -s tests -v` | Python 3.12.10 / Windows（`danger-full-access` 会话） | `0` | `Ran 11 tests in 0.128s` 全部 `OK`（`test_generator_script_uses_lf_and_clean_regex` 改用默认权限 `tmp_dir.mkdir()` + `finally` 清理后通过） |
| Round 02 Node.js 前端全量验证 | `node tests/verify_web.mjs` | Node.js v24.18.0 / Windows | `0` | `PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)` |

### 3.2 Round 03 复审结果

[REVIEW-03.md][review3] 已在受限沙箱复跑、核对 `R2-001` 并关闭该代码项；不再列为下一轮待办。[PROGRESS.md](PROGRESS.md) 维护剩余验收和权限前置条件。原始审查报告保留。

[review3]: <REVIEW-03.md>
