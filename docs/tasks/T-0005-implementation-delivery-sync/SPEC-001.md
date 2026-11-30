# T-0005 · SPEC-001 · 实施成果持久化、多 Agent 协作优化与全库同步

- 任务 ID：T-0005
- 文档版本：SPEC-001
- 状态：APPROVED（第 1 阶段由用户直接授权仅优化 34 篇提示词正文；经 [REVIEW-04.md][review4] 发现 `R-001`/`R-002` 后，用户通过确认问答明确全面授权修复 `R-001` 与 `R-002` 全部项并按现有协议分配 `T-0005` 落盘，不含 Git 提交、推送、发布或改动历史任务文档）
- 生成日期：2026-11-27
- 背景：针对提示词库在实际使用中主开发 Agent 仅在对话或 `CHANGELOG` 汇报成果、缺少正式落盘实施报告与候选状态指针等问题，首先完成全部 34 篇提示词的专项优化；随后按第 1 轮独立审查 [REVIEW-04.md][review4] 提出的两项发现，获准将新机制全面同步至配套文档、使用指南、本库长期规范与交接协议、自动化校验及静态网页产物。

## 需求与验收标准

| ID | 需求描述 | 关联验收标准 |
| --- | --- | --- |
| REQ-001 | 对全部 34 篇提示词正文实施专项优化：引入独立编号 `IMPLEMENTATION-00N.md` 实施报告机制，明确任务分级最低持久化要求（轻量四要素且不擅自提交）、单一事实来源、多 Agent 协作闭环、失效重评与恢复一致性纠偏。 | AC-001：全部 34 篇提示词格式合法、末尾通用约束一致、无跨模板编号引用与占位符泄漏，涵盖 `IMPLEMENTATION` 与轻量最低记录要求且保持各模板独立职责与授权边界（已获 [REVIEW-04.md][review4] 正文专项审查确认通过）。 |
| REQ-002 | 修复 [REVIEW-04.md][review4] `R-002`：同步配套模板、使用手册、指南、首页、贡献指南、场景数据、本库 `AGENTS.md` / `task-handoff.md` / `engineering.md` / `变更日志.md` 及自动化回归测试。 | AC-002：配套模板（含 `IMPLEMENTATION-00N.md` 示例与 `TASK.md` 新指针）、手册/指南/首页/贡献指南/场景数据与 34 篇提示词保持一致；本库 `AGENTS.md` 与 `task-handoff.md` 接入新协议且向后兼容 `T-0001`–`T-0004` 与旧制任务；`test_repo_baseline.py` 与 `test_task_records.py` 扩展回归检查并全通过；`变更日志.md` 准确记录本轮改动。 |
| REQ-003 | 修复 [REVIEW-04.md][review4] `R-001`：重建根目录静态网页 `index.html` 并打通仓库双门禁，建立 `T-0005` 实施与修复闭环交付独立复审。 | AC-003：运行 `python -B 网页源码/生成网页.py` 同步生成 `index.html`；执行 `python -B -m unittest discover -s tests -v` 与 `node tests/verify_web.mjs` 均退出码 `0`；落盘 `IMPLEMENTATION-001.md` 与 `FIXES.md`（标为 `FIXED_PENDING_REVIEW`）后交由独立审查 Agent 复审，不越权自标 `VERIFIED` 或执行 Git 提交/远端发布。 |

## 范围与非目标

- 允许范围：修改 `提示词/`、配套文档、用户入口文档、网页源码及生成 `index.html`、本库 `AGENTS.md` 与 `docs/engineering.md` / `docs/task-handoff.md`、`tests/` 及新建 `docs/tasks/T-0005-implementation-delivery-sync/`。
- 非目标与禁区：不迁移/重命名/篡改 `T-0001`–`T-0004` 或旧制 `audit-remediation`、`engineering-baseline`、`REVIEW.md`、`REVIEW-02.md`、`REVIEW-03.md`、`REVIEW-04.md`；不变更 GPL-3.0 许可证；不执行 `git commit`、`git add`、`push`、创建 Release 或线上部署。

[review4]: <REVIEW-001.md>
