# T-0005 · PLAN-001 · 全库协议同步与审查问题修复方案

- 任务 ID：T-0005
- 文档版本：PLAN-001
- 关联需求：SPEC-001.md
- 状态：APPROVED（依据用户 2026-11-27 明确授权全面修复 `REVIEW-04.md` 中 `R-001` 与 `R-002` 全部项并按现有协议落盘 `T-0005`）
- 生成日期：2026-11-27

## 实施方案与边界

沿用零第三方依赖、Python 3.10+ 标准库构建与原生静态 HTML/CSS/JS 运行架构；仅补充本地工作区文件与离线自动化测试，严格保持历史归档任务与过往审查原件只读不变。

| 子任务 ID | 目标与关联需求 | 依赖 | 修改范围 | 验收与回滚方式 |
| --- | --- | --- | --- | --- |
| W-001 | 完成全部 34 篇提示词正文专项优化与一致性校准（REQ-001 / AC-001） | 无 | `提示词/**/*.md`（34 篇） | 逐篇审读、内存构建与格式检查通过（第 1 轮已通过 [REVIEW-04.md][review4] 内容检查）。回滚：恢复对应提示词文本。 |
| W-002 | 建档 `T-0005` 任务目录并登记 `INDEX.md`、`FIXES.md`（REQ-002 / AC-002、AC-003） | W-001 | `docs/tasks/INDEX.md`、`docs/tasks/T-0005-implementation-delivery-sync/*` | `test_task_records.py` 校验通过，所有相对链接有效。回滚：删除 `T-0005` 目录并恢复 `INDEX.md`。 |
| W-003 | 同步配套文档、使用指南、手册、首页、贡献指南及网页场景数据（REQ-002 / AC-002） | W-002 | `配套文档/持久化任务文档模板.md`、`提示词逐项使用手册.md`、`使用指南.md`、`README.md`、`贡献指南.md`、`网页源码/场景数据.py` | 三处 34 标题一致、场景步骤与无跨模板编号规则完整、链接有效。回滚：还原对应文档。 |
| W-004 | 同步本库规范、交接协议、工程文档、变更日志并扩展双门禁测试（REQ-002 / AC-002） | W-003 | `AGENTS.md`、`docs/task-handoff.md`、`docs/engineering.md`、`变更日志.md`、`tests/test_repo_baseline.py`、`tests/test_task_records.py` | 兼容历史任务 `T-0001`–`T-0004`，新增 `T-0005+` 实施指针正反例测试及跨文档契约断言通过。回滚：还原对应文件与测试。 |
| W-005 | 重建 `index.html`、执行全套离线双门禁验证并生成 `IMPLEMENTATION-001.md` 与 `FIXED_PENDING_REVIEW` 台账交付独立复审（REQ-003 / AC-003） | W-003、W-004 | `index.html`、`IMPLEMENTATION-001.md`、`FIXES.md`、`PROGRESS.md`、`TASK.md`、`docs/tasks/INDEX.md` | `python -B -m unittest discover -s tests -v`（全部 `ok`，含新增强化用例）与 `node tests/verify_web.mjs` 均退出码 `0`。 |

[review4]: <REVIEW-001.md>
