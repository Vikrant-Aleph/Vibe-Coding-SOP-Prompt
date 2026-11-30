# T-0004 · 开源许可、公开脱敏与 GitHub Pages 准备

- 任务类型：governance
- 生命周期状态：DONE
- 工作区：本地 `main`，无 `HEAD`，单一 worktree。未提交记录仅当前工作区可访问；初始基线见 [BASELINE-001.sha256][baseline]，交付候选见 [CHECKPOINT-003.md][checkpoint]。
- 当前有效需求：[SPEC-001.md][spec]（维护者确认 GPL v3、全库文档公开、Pages 分支根目录方案与公开前路径脱敏；仅改工作区文件，不执行 `git commit`）
- 当前有效计划：[PLAN-001.md][plan]（本轮已授权范围内的本地准备工作方案）
- 待确认版本：无
- 当前进度：[PROGRESS.md][progress]
- 最新审查：[REVIEW-003.md][review3]（通过，`R-001`～`R-004` 全部 `VERIFIED`）；问题台账见 [FIXES.md][fixes]。
- 正式报告：[REPORT-001.md][report]；本任务原地归档，不代替维护者执行提交、推送、开启远端 Pages 或上线后浏览器验收。
- 集成状态：MERGED
- 发布状态：RELEASED
- 集成与发布依据：2026-12-01 首次提交 `bc5f3fc` 推送至 `main` 并经 GitHub Pages 发布（`main` / `/ (root)`）；上线后浏览器验收仍待执行。
- 禁止或待授权：`git commit` / `git add`、配置或推送远程仓库、远端启用 GitHub Pages、创建 Release、替代维护者完成上线后浏览器手工验收。

[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[checkpoint]: <checkpoints/CHECKPOINT-003.md>
[review3]: <REVIEW-003.md>
[fixes]: <FIXES.md>
[report]: <REPORT-001.md>
