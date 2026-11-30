# T-0006 · PLAN-001 · 仓库健康度问题治理与基线收敛实施方案

- 任务 ID：T-0006
- 文档版本：PLAN-001
- 状态：APPROVED（依据项目负责人 2026-11-27 对 `SPEC-001` 全部 `REQ-001`～`REQ-005` 的明确授权与本轮本地实施许可）
- 关联需求：SPEC-001.md
- 生成日期：2026-11-27（Asia/Shanghai）
- 实施基准与权限边界：本地 `main` 分支无提交（`No commits yet`，单一 worktree），起始 [index.html](../../../index.html) SHA-256 `a816698c5f388725b4a963dc1df219b785244efff669a7c43dfa97ba559c801f`；前置 `T-0005` 已通过 [REVIEW-002.md](../T-0005-implementation-delivery-sync/REVIEW-002.md) 待收尾，本任务不改写 `T-0001`–`T-0005` 历史正文、不关闭 `audit-remediation`、不执行 `git commit`/`push`/Pages 部署或变更 GPL-3.0 许可证。

---

## 1. 目标方案与模块边界

延续仓库零第三方依赖、Python 3.10+ 标准库构建、原生 HTML/CSS/JS 单文件离线运行与单一事实来源边界，不引入新框架、构建链或外部服务：

1. **文档与变更时序收敛（`W-001` → `AC-001`）**：保持根目录 [REVIEW-03.md](../../archive/REVIEW-03.md) 原文主体与原结论不改写，仅在标题下补充覆盖边界说明；在 [INDEX.md](../INDEX.md) 登记根目录全部 `REVIEW*.md` 归属及 `01:29` 轻量变动追溯记录；调整 [变更日志.md](../../../变更日志.md)「未发布（直接复制版）」条目为严格时间倒序，并追加 `T-0006` 摘要。
2. **发布模板最终候选再绑定门禁（`W-002` → `AC-002`）**：强化 [24-正式发布与授权执行.md](../../../提示词/04-代码集成与发布/24-正式发布与授权执行.md) 与 [23-发布前检查与发布计划.md](../../../提示词/04-代码集成与发布/23-发布前检查与发布计划.md) 及 [提示词逐项使用手册.md](../../../提示词逐项使用手册.md) 第 24 条说明，明确本地版本更新或构建产生新提交/新产物 `B` 后，必须在打 Tag、push、Release 或部署前重新核验 `B` 的最终 SHA、产物哈希、门禁结果与授权匹配；保持 34 篇末尾 `## 通用执行约束（适用于本任务）` 逐字节一致。
3. **前端草稿清空、焦点保持、检索扩展与 01 按钮收敛（`W-003` & `W-005` → `AC-003` / `AC-005`）**：
   - 修改 [页面模板.html](../../../网页源码/页面模板.html)：`resetDraft()` 写入 `{ values: {}, context: '', contextTouched: true }` 保持单步清空后不静默回填 `#taskContext`，并明确 `#taskContext` 跨场景共享与单步清空边界说明；
   - `chips()` 复用既有分类/阶段 `<button>` DOM 节点，仅更新 `className` 与 `aria-pressed` 保持焦点；
   - `renderList()` 检索纳入步骤 `st.note`、`renderLibrary()` 检索纳入 `p.output` 与 `p.boundary`；`openPrompt()` 在 `01` 号模板隐藏 `#resetPrompt`。
4. **静态构建器输入防御与原子写盘（`W-004` → `AC-004`）**：
   - 修改 [生成网页.py](../../../网页源码/生成网页.py)：全部校验以显式 `if ...: raise` 替代可被 `python -O` 跳过的 `assert`；校验手册重复编号与 5 项展示字段非空、模板唯一 `/*__DATA__*/` 占位符；统一 `validate_prompt_text()` 对围栏代码块（含未闭合围栏、围栏内 `【...】`）与作用域的检验边界并给出清晰行号提示；`write_index()` 改用目标同目录临时文件写入 + `os.replace` 原子替换并在异常时清理临时文件。
5. **回归测试、重建产物与实施交付（`W-006` → `AC-004` / `AC-005` / `AC-006`）**：
   - 扩展 [test_repo_baseline.py](../../../tests/test_repo_baseline.py)（`.sha256` UTF-8/LF 检查、`python -O -B` 与手册/模板/围栏负向单测、原子写盘失败保护检查）与 [verify_web.mjs](../../../tests/verify_web.mjs)（`#resetPrompt` 重开保持空、芯片 DOM 节点与焦点保持、新增检索词与 `01` 隐藏 `#resetPrompt`）。
   - 重建 [index.html](../../../index.html)，运行全量 Python 与 Node 校验及隔离临时副本/优化模式验证，落盘 `IMPLEMENTATION-001.md` 并更新 `TASK.md`、`PROGRESS.md` 与 `INDEX.md` 至 `IN_REVIEW`。

---

## 2. 实施任务拆分

| 子任务 | 覆盖需求 | 依赖 | 涉及文件 | 验收 ID | 验证与回滚边界 |
| --- | --- | --- | --- | --- | --- |
| `W-001` | `REQ-001` | 无 | `REVIEW-03.md`、`docs/tasks/INDEX.md`、`变更日志.md` | `AC-001` | 人工核对恢复路径 + `unittest`；回退仅恢复顶部声明、索引说明与日志条目顺序，不改原结论。 |
| `W-002` | `REQ-002` | 无 | `提示词/04-代码集成与发布/24-*.md`、`23-*.md`、`提示词逐项使用手册.md` | `AC-002` | 走查双发布路径 + 模板通用约束/格式检查；回退恢复对应段落，不改其他模板。 |
| `W-003` | `REQ-003` | 无 | `网页源码/页面模板.html` | `AC-003` | `verify_web.mjs` `#resetPrompt` 重开回归测试；回退还原 `resetDraft()` 与说明文案。 |
| `W-004` | `REQ-004` | 无 | `网页源码/生成网页.py` | `AC-004` | `python -O -B` 与负向单测 + `write_index()` 失败保护；回退还原构建器，不影响既有产物。 |
| `W-005` | `REQ-005` | `W-003` | `网页源码/页面模板.html`、`tests/test_repo_baseline.py` | `AC-005` | `verify_web.mjs` 焦点/检索/01 按钮用例 + `.sha256` LF 检查。 |
| `W-006` | `REQ-001`～`REQ-005` | `W-001`～`W-005` | `tests/test_repo_baseline.py`、`tests/verify_web.mjs`、`index.html`、`T-0006/*`、`INDEX.md` | `AC-001`～`AC-006` | 重建 `index.html`，全量 `unittest`、`verify_web.mjs`、`python -O -B` 与哈希核对，输出 `IMPLEMENTATION-001.md`。 |
