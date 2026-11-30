# T-0007 · 根目录历史审查与审计报告归档保留

- 任务类型：governance
- 生命周期状态：DONE（已通过第 1 轮独立审查并完成原地归档）
- 当前阶段：已完成最终验收与原地归档（`REPORT-001.md` 已落盘，不再作为活动指令自动加载）
- 执行角色：主开发 Agent（已完成实施、第 1 轮独立审查与最终验收归档）
- 关联分支或 worktree：本地 `main`（无 `HEAD`，单一 worktree，未提交改动仅当前工作区可访问）
- 基准提交：无提交（起始 [index.html][web] SHA-256 `24d34ab01a6de10040212782583fd692f011f296848da3d2e4bb8985f73a470b`；前置 `T-0005` 与 `T-0006` 已归档 `DONE`）
- 当前候选代码状态：已完成 `T-0007` 交付与归档（[docs/archive/][arch] 含 `AUDIT.md`/`REVIEW.md`/`REVIEW-02.md`/`REVIEW-03.md`，[T-0005/REVIEW-001.md][t5_rev1] 已归位，22 份文档引用及 [test_repo_baseline.py][t_base] 已同步，[index.html][web] 保持不变）
- 当前有效需求：[SPEC-001.md][spec]（状态：APPROVED；批准依据：项目负责人 2026-11-27 明确确认 `AUDIT.md` 一并归档、`REVIEW-04.md` 迁回 `T-0005` 作为 `REVIEW-001.md` 及当前执行时机）
- 当前有效计划：[PLAN-001.md][plan]（关联 SPEC-001.md；状态：APPROVED；批准依据：同上授权范围）
- 待确认版本：无
- 当前进度：[PROGRESS.md][progress]
- 当前有效实施报告：[IMPLEMENTATION-001.md][impl]（适用范围：完整覆盖 `T-0007` `REQ-001`～`REQ-004`；状态：已验收归档）
- 最新审查：[REVIEW-001.md][rev1]（第 1 轮独立审查：通过，无新增缺陷）
- 问题处理：无
- 正式报告：[REPORT-001.md][report]（最终验收结论：通过，原地归档）
- 集成状态：MERGED
- 发布状态：RELEASED
- 集成与发布依据：2026-12-01 首次提交 `bc5f3fc` 推送至 `main` 并经 GitHub Pages 发布；本任务自身未执行提交或推送。
- 实施授权：已完成已批准范围内的归档迁移、引用同步、回归测试更新、独立审查与最终验收归档。
- 禁止或待授权：严禁改写历史审计/审查实质结论或冻结 `.sha256` 清单、严禁变更 `提示词/`/`网页源码/`/`index.html`/GPL-3.0 许可证、严禁执行 `git commit` / `push` / 发布。
- 下一步：已原地归档；见 [REPORT-001.md][report] 与 [PROGRESS.md][progress]

[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[impl]: <IMPLEMENTATION-001.md>
[rev1]: <REVIEW-001.md>
[report]: <REPORT-001.md>
[arch]: <../../archive/>
[t5_rev1]: <../T-0005-implementation-delivery-sync/REVIEW-001.md>
[t_base]: <../../../tests/test_repo_baseline.py>
[web]: <../../../index.html>
