# 独立复审与验收报告 — Round 02（`audit-remediation`）

- **复审对象**：[REVIEW-01.md](REVIEW-01.md) 整改成果，重点覆盖 [页面模板.html](../../../网页源码/页面模板.html)、[生成网页.py](../../../网页源码/生成网页.py)、[index.html](../../../index.html)、[tests/verify_web.mjs](../../../tests/verify_web.mjs)、[tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py)、[FIXES.md](FIXES.md)、[PROGRESS.md](PROGRESS.md)、[SPEC.md](SPEC.md)、[AGENTS.md](../../../AGENTS.md) 与 [网页部署说明.md](../../../网页部署说明.md)
- **复审方式**：独立只读审查、独立复跑验证与逐项关闭判定（未修改任何业务源码或测试文件）
- **基准与 Git 状态**：分支 `main`，`No commits yet`（所有文件均在未提交工作区，无 `git diff` 历史基线）；`index.html` 当前 SHA256 为 `215584C30EE7C4B7EA4E9ABCEA57C307CE5A5B4FDDEC79778D2260497C08B507`
- **复审环境**：Windows（DSH `workspace-write` 沙箱）、`Python 3.12.10`、`Node.js v24.18.0`、`git 2.51.1`
- **复审结论**：**未通过（不准予归档）**

---

## 1. Round 01 发现项复验台账（关闭 / 重开判定）

| 原审查 ID | 原严重度 | 修改位置 | 复审独立核实结果 | 关闭状态 |
| --- | --- | --- | --- | --- |
| `R1-001` | P1 | [页面模板.html](../../../网页源码/页面模板.html) 第 1478–1491 行、[verify_web.mjs](../../../tests/verify_web.mjs) 第 94–197 行、[index.html](../../../index.html) | `assembled()` 已记录 `hasKeptFields = keptCount > 0`，仅在存在保留字段时使用 `\n`、无保留字段时使用 `\n\n`；兼容标题位于文末无换行及缺失标题场景；`verify_web.mjs` 已补齐 `02`–`34` 仅填补充说明 `\n\n`、部分/全填字段 + 补充说明及边界用例并实测全部通过 | **已关闭** |
| `R1-002` | P2 | [AGENTS.md](../../../AGENTS.md) 第 61 行、[SPEC.md](SPEC.md) 第 4 行、[FIXES.md](FIXES.md)、[PROGRESS.md](PROGRESS.md) | `AGENTS.md` 已回调为 `IN_PROGRESS`、`SPEC.md` 为 `APPROVED`，[REVIEW-01.md](REVIEW-01.md) 原文未改，[FIXES.md](FIXES.md) 与 [PROGRESS.md](PROGRESS.md) 状态与真实进展一致；Git 初始提交按“未获提交授权”合理暂缓 | **文档子项已关闭；Git 提交仍暂缓待授权** |
| `R1-003` | P2 | [生成网页.py](../../../网页源码/生成网页.py) 第 116–128 行、[test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 29–38、101 行 | `<div class="search-wrap">\s*<svg\b[^>]*\baria-hidden="true"` 精确断言已生效且通过；`write_index()` 已抽出；**但新增的 `tempfile.TemporaryDirectory()` 测试在本沙箱实测报错失败（见 `R2-001`）** | **部分关闭（转列 `R2-001`）** |
| `R1-004` | P3 | [AGENTS.md](../../../AGENTS.md) 第 20、34 行、[网页部署说明.md](../../../网页部署说明.md) 第 20 行 | 两处均已明确标注 `Python 3.10+` 标准库，与 `生成网页.py` 语法要求一致 | **已关闭** |

---

## 2. 本轮独立复跑验证记录

| 验证项 | 执行命令 / 方法 | 环境 | 退出状态 | 实测结果 |
| --- | --- | --- | --- | --- |
| Node.js 前端全量验证 | `node tests/verify_web.mjs` | Node.js v24.18.0 / Windows | `0`（PASS） | `verify_web.mjs: PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)` |
| Python 离线基线全量测试 | `python -B -m unittest discover -s tests -v` | Python 3.12.10 / Windows DSH 沙箱 | **`1`（FAILED: errors=1）** | 11 个测试中 10 个 `ok`；`test_generator_script_uses_lf_and_clean_regex` 报 `PermissionError: [Errno 13] Permission denied`（见 `R2-001`） |
| 沙箱临时目录失败根因复现 | `os.mkdir(p)` vs `os.mkdir(p, 0o700)`（模拟 `tempfile.mkdtemp()`） | Python 3.12.10 / Windows DSH 沙箱 | `0`（复现根因） | 默认 `os.mkdir(p)` 写入成功；`os.mkdir(p, 0o700)` 在本沙箱创建后写入报 `PermissionError(13, 'Permission denied')` |
| 真实浏览器手动验收核对 | 全库检索 `浏览器.*验收`、`手动验收`、`AC-008` 并核对 [FIXES.md](FIXES.md)、[PROGRESS.md](PROGRESS.md) | 只读检索 | `0` | **未找到维护者补充的真实浏览器手动验收记录**；所有任务文档仍明确标注“真实浏览器手动验收待用户/维护者确认” |

---

## 3. 验收矩阵与准予归档核对

| AC / 归档门禁项 | 当前证据状态 | 结论 |
| --- | --- | --- |
| `AC-001`（附录 D 编号） | [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md) 与全库非历史 `.md` 扫描通过（`test_appendix_d_and_non_historical_template_references` `ok`） | **通过** |
| `AC-002`（34 份通用约束一致） | `test_prompts_format_placeholders_and_common_constraints` `ok` | **通过** |
| `AC-003`（LF 构建输出与正则清理） | `test_index_html_matches_in_memory_build_bytes` `ok`（[index.html](../../../index.html) 无 `\r\n` 且与内存构建字节一致）；**但新增的写盘单测 `test_generator_script_uses_lf_and_clean_regex` 在本沙箱因 `R2-001` 失败** | **待处理 `R2-001`** |
| `AC-004`（单一角色源与动态指标） | `test_web_template_single_source_and_a11y` `ok`；`verify_web.mjs` 验证 `42`/`34`/`7` 及 34 条 `role` 有效 | **通过** |
| `AC-005`（草稿/补充说明同步） | `verify_web.mjs` DOM 状态模拟通过；**缺少维护者真实浏览器手动验收记录** | **未满足（待真实浏览器验收）** |
| `AC-006`（格式契约与 `assembled()` 边界） | `test_prompt_validation_negative_cases` `ok`；`verify_web.mjs` 168 组用例及全部边界用例（含 `R1-001` 修复）通过 | **通过** |
| `AC-007`（变更日志时序与链接） | `REVIEW-01` 人工复核与 `test_markdown_relative_links` 全库 0 断链 `ok` | **通过** |
| `AC-008`（可访问性与界面体验） | `verify_web.mjs` 与 `test_web_template_single_source_and_a11y` 属性/事件模拟通过；**缺少桌面与移动视口真实浏览器手动验收记录** | **未满足（待真实浏览器验收）** |
| 文档与台账一致性 | [AGENTS.md](../../../AGENTS.md)、[SPEC.md](SPEC.md)、[FIXES.md](FIXES.md)、[PROGRESS.md](PROGRESS.md) 状态完全自洽 | **通过** |

---

## 4. 新发现项

### R2-001 · `test_generator_script_uses_lf_and_clean_regex` 使用 `tempfile.TemporaryDirectory()` 在 DSH Windows 沙箱环境报错失败

- **严重级别**：**P2**（测试环境兼容性缺陷：不影响最终网页产品，但导致官方基线测试命令在 Windows 沙箱下退出码为 `1`）
- **位置**：[tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 33–38 行（`RepoBaselineTests.test_generator_script_uses_lf_and_clean_regex`）
- **触发条件**：在 Windows DSH `workspace-write` 沙箱下运行仓库标准测试命令 `python -B -m unittest discover -s tests -v`（Python 3.12.10）。
- **实际结果**：测试在执行 `write_index(ROOT, out_path)` 与上下文管理器退出清理时抛出 `PermissionError: [Errno 13] Permission denied`（`FAILED (errors=1)`，退出码 `1`）。
- **预期行为**：官方基线命令 `python -m unittest discover -s tests -v` 在标准环境与目标 Coding Agent 的 Windows 沙箱下均应稳定运行并通过（退出码 `0`）。
- **影响范围**：依赖 Windows 沙箱运行测试的本地开发者与 Coding Agent 会话（本仓库核心用户群之一）；Linux CI（`ubuntu-latest`）与非沙箱 Windows 环境不受影响。
- **证据与根因线索**：Python 3.12 在 Windows 下执行 `tempfile.TemporaryDirectory()` / `tempfile.mkdtemp()` 时会调用 `os.mkdir(path, 0o700)`，将模式 `0o700` 转换为不继承父目录 `TEMP` ACL 的显式安全描述符，导致受限沙箱令牌失去对该新建子目录的写入与遍历权限（独立实测 `os.mkdir(p)` 默认权限可正常写入，而 `os.mkdir(p, 0o700)` 稳定复现 `PermissionError(13)`）。
- **最小修复建议**：在 `test_generator_script_uses_lf_and_clean_regex` 中改用 `Path(tempfile.gettempdir()) / f"vibe_sop_write_test_{os.getpid()}_{uuid.uuid4().hex[:8]}"` 以默认权限 `mkdir()`（配合 `try ... finally: shutil.rmtree(..., ignore_errors=True)` 清理），既保留真实的跨平台写盘 LF 验证，又继承 `TEMP` 的沙箱访问权限（或在仓库外非沙箱环境复跑记录作为受控环境说明，但修复测试兼容性成本极低、收益更高）。
- **复验方法**：在当前 Windows 沙箱与常规环境分别执行 `python -B -m unittest discover -s tests -v`，确认 `Ran 11 tests` 全部 `OK`（退出码 `0`）。

---

## 5. 未验证事项与剩余风险

1. **真实浏览器手动体验验收尚未完成（归档阻断项）**：截至本轮复审，仓库内未见维护者补充的真实浏览器手动验收记录；`AC-005`（真实 `<dialog>` 弹窗关闭/重开同步 `#taskContext`）与 `AC-008`（桌面端与移动端视口布局、键盘 `ArrowLeft`/`ArrowRight` 切换 Tab 与焦点同步、空筛选一键清除、搜索图标可访问性及 `file://` 下剪贴板与 `.md` 下载）仍属于**未验证**。
2. **Git 基线提交未建立**：当前 `main` 分支仍为 `No commits yet`，所有文件处于未跟踪状态，待维护者明确授权后再整理初始/分步提交。
3. **远程 CI 与 34 套提示词实战验证**：`.github/workflows/ci.yml` 尚未推送至 GitHub 实际运行；34 套模板仍待真实项目实战检验。

---

## 6. 复审结论与下一步建议

### 结论：**未通过（原 `R1-001`、`R1-004` 与文档状态整改有效关闭，但当前不准予归档）**

**明确理由**：
1. 维护者尚未补充 `AC-005` 与 `AC-008` 的**真实浏览器手动验收记录**，不满足 [SPEC.md](SPEC.md) 明确规定的验收方式与 [持久化任务文档模板.md](../../../配套文档/持久化任务文档模板.md)“没有验收证据不能标 DONE / 归档”的要求。
2. 本轮在当前环境独立复跑官方检查命令 `python -B -m unittest discover -s tests -v` 实际结果为 `FAILED (errors=1)`（`R2-001`），按“关键验证失败不得判通过”的审查准则不能判定通过。

### 下一步建议（进入最终归档前置条件）

1. **修复 `R2-001`（建议）**：将 [tests/test_repo_baseline.py](../../../tests/test_repo_baseline.py) 第 33–38 行的临时目录创建改为默认权限 `mkdir()` + `finally` 清理，确保测试在 Windows 沙箱与 CI 均可稳定通过。
2. **补充真实浏览器手动验收（必需）**：由维护者在真实桌面与移动视口浏览器（含本地双击打开 `index.html`）按 `AC-005`、`AC-008` 及剪贴板/下载路径完成实测，并将实际结论与环境记录补入 [PROGRESS.md](PROGRESS.md) 或验收记录。
3. **最终验收与归档（模板 21）**：待上述两项闭环并经维护者确认 Git 提交授权后，补建 `docs/tasks/audit-remediation/REPORT.md`、更新 [AGENTS.md](../../../AGENTS.md) 与 [SPEC.md](SPEC.md) 为 `COMPLETED` 并创建本地 Git 提交。
