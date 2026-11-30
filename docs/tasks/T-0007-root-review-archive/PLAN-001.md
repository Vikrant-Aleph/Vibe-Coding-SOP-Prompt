# T-0007 · PLAN-001 · 根目录历史审查与审计报告归档实施方案

- 任务 ID：T-0007
- 文档版本：PLAN-001
- 关联需求：SPEC-001.md
- 状态：APPROVED（依据项目负责人 2026-11-27 确认的归档范围、迁移路径与执行时机直接实施，不含 Git 提交或发布）
- 生成日期：2026-11-27

## 实施方案与边界

仅对历史审计/审查档案做路径归档并同步有效引用与测试断言，不改动业务源码、34 篇提示词、[index.html](../../../index.html) 网页内容与任何冻结 `.sha256` 清单；完成后输出 `IMPLEMENTATION-001.md` 交付独立审查。

| 子任务 ID | 目标与关联需求 | 依赖 | 修改范围 | 验收与回滚方式 |
| --- | --- | --- | --- | --- |
| `W-001` | 将 `AUDIT.md`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md` 迁入 `docs/archive/`，将 `REVIEW-04.md` 迁入 `docs/tasks/T-0005-implementation-delivery-sync/REVIEW-001.md`，并更新迁移文件自身相对链接（`REQ-001` / `AC-001`） | 无 | 根目录 5 个旧文件 → `docs/archive/*` 与 `T-0005/REVIEW-001.md` | 新路径文件完整、编码 UTF-8 无 BOM / LF，原根目录文件移除。回滚：将 5 个文件迁回根目录并还原相对链接。 |
| `W-002` | 同步全库既有文档、`INDEX.md` 与 `变更日志.md` 中指向这 5 个文件的相对链接，并补充 `T-0007` 变更说明（`REQ-002` / `AC-002`） | `W-001` | `docs/tasks/INDEX.md`、`变更日志.md`、`audit-remediation/*`、`engineering-baseline/REPORT.md`、`T-0002/AUDIT-001.md`、`T-0004/*`、`T-0005/*`、`T-0006/*` | `test_markdown_relative_links` 全通过；冻结 `.sha256` 保持原字节不变。回滚：还原各文件链接文本。 |
| `W-003` | 更新 `tests/test_repo_baseline.py` 路径引用并增加根目录防散落检查与归档存在断言（`REQ-003` / `AC-003`） | `W-001`、`W-002` | `tests/test_repo_baseline.py` | `python -B` 与 `python -O -B` 全量 `unittest` 通过。回滚：还原 `test_repo_baseline.py`。 |
| `W-004` | 复跑全量双门禁、落盘 `IMPLEMENTATION-001.md`、更新 `TASK.md` 与 `PROGRESS.md` 并同步 `INDEX.md` 至 `IN_REVIEW` 待独立审查（`REQ-004` / `AC-004`） | `W-003` | `T-0007/*`、`docs/tasks/INDEX.md` | 双模式 `unittest` 与 `verify_web.mjs` 退出码 `0` 且 `index.html` 哈希不变。 |
