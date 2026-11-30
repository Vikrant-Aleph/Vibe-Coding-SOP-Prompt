# T-0007 · SPEC-001 · 根目录历史审查与审计报告归档保留

- 任务 ID：T-0007
- 文档版本：SPEC-001
- 状态：APPROVED（2026-11-27 由项目负责人确认全部三项决策：“连同 `AUDIT.md` 一并归档，`REVIEW-04.md` 单独迁回其所属的 `T-0005` 目录作为 `REVIEW-001.md`，现在 `T-0005` 与 `T-0006` 已完成验收”）
- 生成日期：2026-11-27
- 需求来源及批准记录：项目负责人 2026-11-27 明确要求归档保留根目录审查报告与 `AUDIT.md`、将 `REVIEW-04.md` 迁回 `T-0005` 作为 `REVIEW-001.md`，并确认前置 `T-0005` 与 `T-0006` 已完成验收（不含 Git 提交、推送或发布）。
- 前一版本及实质变化：无（初版需求基准；由 `PENDING_APPROVAL` 经用户确认三项细节后批准生效）

---

## 背景与目标

仓库根目录此前留有早期第 1 轮全面审计报告 `AUDIT.md` 与 4 份历史独立审查报告（`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md`、`REVIEW-04.md`），使根目录在面向 GitHub 公开展示时较为杂乱，也易与 `docs/tasks/T-000N-<slug>/` 目录体系混淆。

鉴于前置并行任务 `T-0005` 与 `T-0006` 均已完成最终验收归档（`DONE`），且项目负责人已明确确认归档目标与路径：
1. 将 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md` 统一迁入 `docs/archive/` 归档保留；
2. 将原根目录 `REVIEW-04.md`（`T-0005` 第 1 轮独立审查原件）迁回 [T-0005 目录](../T-0005-implementation-delivery-sync/TASK.md) 作为 `REVIEW-001.md`；
3. 同步更新全库有效相对链接、任务索引、变更日志与测试路径校验，同时完整保留历史结论与冻结 `.sha256` 清单原文不动。

---

## 用户场景

1. **仓库浏览者 / GitHub 访客**：打开仓库根目录时，仅看到清晰的项目入口、规范文档、网页产物与源码目录，不被多份历史审计和过程审查报告干扰视线。
2. **项目维护者 / Coding Agent**：在追溯历史审计与审查依据时，仍可通过 [INDEX.md](../INDEX.md) 与任务记录中的有效相对链接直接打开原始档案。

---

## 范围与非目标

### 本次范围

- 迁移根目录 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md` 至 `docs/archive/`（保留原文件名）。
- 迁移根目录 `REVIEW-04.md` 至 `docs/tasks/T-0005-implementation-delivery-sync/REVIEW-001.md`。
- 同步更新迁移文件自身的相对链接以及全库有效引用（[INDEX.md](../INDEX.md)、[变更日志.md](../../../变更日志.md) 与既有任务记录中指向旧根目录路径的链接）。
- 更新 [test_repo_baseline.py](../../../tests/test_repo_baseline.py) 中的路径引用并新增根目录防散落回归断言。

### 明确非目标

- **不改写或删除**任何原始审计/审查报告的实质结论（仅调整迁移后失效的相对路径链接目标）。
- **不修改**历史已完成任务的冻结文件指纹清单（`T-0003`/`T-0004` 的 `*.sha256` 及 `T-0006/CANDIDATE-001.sha256`）。
- **不修改**业务源码、34 套提示词模板、[index.html](../../../index.html) 或 GPL-3.0 许可证；**不执行** `git commit`、`push` 或远端发布。

---

## 功能需求

| ID | 需求描述 | 优先级 | 关联验收 ID |
| --- | --- | --- | --- |
| `REQ-001` | **迁移根目录历史档案并保持内容完整**：将 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md` 移入 `docs/archive/`，将 `REVIEW-04.md` 迁回 `docs/tasks/T-0005-implementation-delivery-sync/REVIEW-001.md` 并删除根目录原文件；保持 UTF-8 无 BOM 与 LF 行尾，保留全部原审查结论与时效声明，并更新迁移文件自身内部的相对链接目标使其解析正确。 | 必须（P1） | `AC-001` |
| `REQ-002` | **同步全库有效引用、任务索引与变更日志**：更新 [INDEX.md](../INDEX.md)、[变更日志.md](../../../变更日志.md) 与既有任务目录（`audit-remediation`、`engineering-baseline`、`T-0002`、`T-0004`、`T-0005`、`T-0006`）中指向原根目录 5 份文件的全部 Markdown 相对链接；保留所有冻结 `.sha256` 校验清单原字节不变。 | 必须（P1） | `AC-002` |
| `REQ-003` | **更新测试路径与新增根目录防散落断言**：更新 [test_repo_baseline.py](../../../tests/test_repo_baseline.py) 对 `REVIEW-03.md` 与历史审计排除范围的路径引用，同步扩展验证 `变更日志.md`、`T-0007` 时序、根目录不存在 `REVIEW*.md`/`AUDIT*.md` 散落文件，以及 `docs/archive/` 与 `T-0005/REVIEW-001.md` 目标文件存在。 | 必须（P1） | `AC-003` |
| `REQ-004` | **保持产物不变与双门禁全通过**：确认 [index.html](../../../index.html) 仍与 `build_page(ROOT)` 逐字节一致（`24d34ab0...`）；在 `python -B`、`python -O -B` 与 Node.js 下全部测试退出码 `0`，并按 `T-0005+` 协议落盘 `IMPLEMENTATION-001.md` 交付独立审查。 | 必须（P1） | `AC-004` |

---

## 非功能约束、安全及兼容性

1. **历史可追溯与只读档案原则**：归档文件仍作为公开文档保留在仓库内（遵循 GPL-3.0），不删减历史证据，不引入本机用户名或绝对路径。
2. **冻结快照保护**：`T-0003`、`T-0004`、`T-0006` 目录下的 `.sha256` 文件原封不动。
3. **链接与编码契约**：全库所有 `.md` 文件必须 100% 通过 `test_markdown_relative_links` 与 `test_text_files_utf8_no_bom_and_lf`。

---

## 验收标准

| ID | 可观察标准（Given / When / Then） | 验证方式 | 状态 |
| --- | --- | --- | --- |
| `AC-001` | Given 检查根目录、`docs/archive/` 与 `docs/tasks/T-0005-implementation-delivery-sync/`；When 核对文件存在性与迁移文件内部链接；Then 根目录不再有 `AUDIT.md` 与 `REVIEW*.md`，`docs/archive/` 含 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md`，`T-0005/REVIEW-001.md` 完整保留原 `REVIEW-04.md` 结论且所有内部链接有效 | 目录核对 + `test_markdown_relative_links` 通过 | 待验证 |
| `AC-002` | Given 全库扫描旧路径与冻结清单；When 检查 [INDEX.md](../INDEX.md)、[变更日志.md](../../../变更日志.md) 与各任务记录；Then 除冻结 `.sha256` 清单外无任何指向根目录旧路径的失效链接，所有历史 `.sha256` 字节与归档前一致 | 全库链接与文本扫描 + `.sha256` 哈希核对 | 待验证 |
| `AC-003` | Given 检查 [test_repo_baseline.py](../../../tests/test_repo_baseline.py)；When 运行 `python -B -m unittest discover -s tests -v` 与 `python -O -B -m unittest discover -s tests -v`；Then 全部测试（含根目录防散落检查、`REVIEW-03.md` 边界校验及 `test_task_records.py`）均返回 `OK`（退出码 `0`） | Python 双模式全量单测 | 待验证 |
| `AC-004` | Given 检查 [index.html](../../../index.html) 与 `T-0007` 交付记录；When 运行 `node tests/verify_web.mjs` 与构建一致性对比；Then `index.html` 逐字节一致、`verify_web.mjs` `PASS`，且已落盘 `IMPLEMENTATION-001.md` 与更新 `TASK.md` 待独立审查 | `verify_web.mjs` + `IMPLEMENTATION-001.md` 核查 | 待验证 |
