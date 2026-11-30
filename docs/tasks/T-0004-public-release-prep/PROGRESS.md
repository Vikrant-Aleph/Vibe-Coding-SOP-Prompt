# T-0004 · 执行进度

- 当前阶段：Phase 6 已完成，`DONE`（原地归档）。经三轮独立审查闭环（[REVIEW-001.md][review1] → [REVIEW-002.md][review2] → [REVIEW-003.md][review3]），[FIXES.md][fixes] 中 `R-001`～`R-004` 全部 `VERIFIED`，正式报告见 [REPORT-001.md][report]。
- 当前分支 / worktree：`<workspace-root>`，`main`（`No commits yet`），单一 worktree，无暂存与远端配置。
- 基线与候选清单：[BASELINE-001.sha256][baseline]（97 文件）→ [CHECKPOINT-003][checkpoint] / [第二轮候选清单][candidate]（97 文件，SHA-256 `B1523BE99465E0FFAAA2C28D0DCEFD16FBFEDA3F204CE46648C3399C566FC449`）。
- 授权范围见 [TASK.md][task]；仅修改工作区文件，未创建 Git 提交、未执行远端推送或开启线上 Pages。

| 子任务 | 状态 | 实施及验证证据 |
| --- | --- | --- |
| W-001 | DONE | 写入 GNU GPL v3.0 原文 [LICENSE][license]（SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`）；更新 [授权说明.md][notice]、[README.md][readme]、[AGENTS.md][agents]、[贡献指南.md][contrib]、[变更日志.md][changelog] 与 [页面模板.html][page] 页脚。 |
| W-002 | DONE | 更新 [网页部署说明.md][deploy]、[docs/engineering.md][eng]、[AGENTS.md][agents] 为全库 GPL-3.0 公开与 `main / (root)` + `.nojekyll` GitHub Pages 流程；同步 [audit-remediation 进度][legacy-progress] 与 [INDEX.md][index] 注明真实浏览器人工验收等待 GitHub 上线后进行。 |
| W-003 | DONE | 脱敏 `AUDIT.md`、`engineering-baseline`、`T-0001`–`T-0003` 中的本机用户名、绝对路径及 ACL 备份文件名；强化 [test_repo_baseline.py][pytests] 引用式链接校验与 `test_license_pages_and_no_local_user_paths`（含负向回归）；重新生成 [index.html][web]（376,284 B，SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`）并经隔离副本重建一致。 |
| W-004 | DONE | 三轮独立审查完成，`R-001`～`R-004` 全部 `VERIFIED`；[REPORT-001.md][report] 与 [INDEX.md][index] 已同步并原地归档。 |

环境：Windows、Python 3.12.10、Node.js 24.18.0、Git 2.51.1.windows.1。收尾后实跑 `python -B -m unittest discover -s tests -v`（22 项 `OK`）与 `node tests/verify_web.mjs`（168 组组装及边界/42 场景/47 DOM ID `PASS`）均退出 0。

下一步：本任务无继续实施事项。由维护者自行创建本地 Git 提交、推送至 GitHub 并在仓库 Settings 开启 `main / (root)` GitHub Pages，上线后完成 `audit-remediation` 的真实浏览器体验验收（`AC-005`/`AC-008`）。

[task]: <TASK.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[checkpoint]: <checkpoints/CHECKPOINT-003.md>
[candidate]: <checkpoints/CHECKPOINT-002-candidate.sha256>
[review1]: <REVIEW-001.md>
[review2]: <REVIEW-002.md>
[review3]: <REVIEW-003.md>
[fixes]: <FIXES.md>
[report]: <REPORT-001.md>
[license]: <../../../LICENSE>
[notice]: <../../../授权说明.md>
[readme]: <../../../README.md>
[agents]: <../../../AGENTS.md>
[contrib]: <../../../贡献指南.md>
[changelog]: <../../../变更日志.md>
[page]: <../../../网页源码/页面模板.html>
[deploy]: <../../../网页部署说明.md>
[eng]: <../../engineering.md>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
[index]: <../INDEX.md>
[pytests]: <../../../tests/test_repo_baseline.py>
[web]: <../../../index.html>
