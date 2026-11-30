# T-0008 · 提示词库使用中的引导优化

- 任务类型：feature
- 生命周期状态：DONE（原地归档）
- 当前阶段：最终验收通过，报告与台账已同步；不再作为活动指令加载。
- 执行角色：主开发 Agent 实施与修复，独立审查 Agent 三轮审查与复审，项目负责人完成人工与场景验收并授权归档。
- 关联工作区：当前本地仓库根目录的单一 `main` worktree；未提交文件不会自动共享。详细边界见[进度][progress]。
- 基准提交：无 HEAD；设计前内容见[基线清单][baseline]。
- 当前候选代码状态：[候选 004][candidate]固定 48 项，基于[候选 003][prior]，见[增量差异][diff]；REVIEW-002 的两项 P3 已处理——`R-001` 经第 3 轮复审 `VERIFIED`，`R-002` 经复审确认误报，证据见[修复台账][fixes]。
- 当前有效需求：[SPEC-002.md][spec]（`APPROVED`）
- 当前有效计划：[PLAN-002.md][plan]（关联 `SPEC-002.md`，`APPROVED`）
- 待确认版本：无
- 当前进度：[PROGRESS.md][progress]
- 当前有效实施报告：[IMPLEMENTATION-003.md][implementation]（候选 003 全库同步与条件标识；候选 004 的局部修复证据见[修复台账][fixes]，未生成新版实施报告）。
- 最新独立审查：[REVIEW-003.md][review]（第 3 轮复审：通过；`R-001` `VERIFIED`、`R-002` 误报确认、`R-003` 记录修正）。
- 正式验收报告：[REPORT-001.md][report]（结论：通过，原地归档）。
- 集成状态：MERGED
- 发布状态：RELEASED
- 集成与发布依据：2026-12-01 首次提交 `bc5f3fc` 推送至 `main` 并经 GitHub Pages 发布；本任务自身未执行提交或推送。
- 实施授权：2026-11-30（Asia/Shanghai），项目负责人确认试改通过，批准按上列版本同步全库并在无实际任务输入时省略标识，见[决策记录](<DECISIONS.md>)；2026-12-01 确认复审通过、P/H 系列通过并授权最终验收归档。
- 禁止或待授权：不含暂存、提交、切换或清理工作区、远程操作、发布、接入付费服务、真实账号和数据或修改用户工具设置。
- 下一步：已随首次提交合并并发布；如需改版，须另行授权并重新核对候选与产物。

[spec]: <SPEC-002.md>
[plan]: <PLAN-002.md>
[progress]: <PROGRESS.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[prior]: <checkpoints/CANDIDATE-003.sha256>
[candidate]: <checkpoints/CANDIDATE-004.sha256>
[diff]: <checkpoints/SOURCE-DIFF-004.patch>
[implementation]: <IMPLEMENTATION-003.md>
[review]: <REVIEW-003.md>
[fixes]: <FIXES.md>
[report]: <REPORT-001.md>
