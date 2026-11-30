# T-0004 · CHECKPOINT-003 · R-004 定向复审

2026-11-26（Asia/Shanghai） · Phase 6 / `W-004` · 延续 [CHECKPOINT-002.md][cp2] 与 [REVIEW-002.md][r2]。

- 工作区 `<workspace-root>`，`main`（无 `HEAD`、无暂存、无远端配置）。未执行 `git commit`、`push` 或线上部署。
- 97 份业务/规范/测试候选文件沿用 [CHECKPOINT-002-candidate.sha256][candidate2]（SHA-256 `B1523BE99465E0FFAAA2C28D0DCEFD16FBFEDA3F204CE46648C3399C566FC449`），相对第二轮候选 **0 字节改动**（[LICENSE][license] 与 [index.html][web] 等 97 文件全部保持原样）。
- 本轮仅更新任务目录下 [CHECKPOINT-002.md][cp2] 第 19–23 行的 5 处相对链接层级、同步 [FIXES.md][fixes] / [PROGRESS.md][progress] / [TASK.md][task] 与新增本检查点；[REVIEW-001.md][r1] 与 [REVIEW-002.md][r2] 原文完整保留未改动。
- 全部文档定稿落盘后已重新运行 `python -B -m unittest discover -s tests -v`（22 项全部 `OK`）与 `node tests/verify_web.mjs`（168 组及边界/42 场景/47 DOM ID `PASS`），均退出 `0`。
- 下一步：请独立审查 Agent 沿用 `R-004` 原编号复核本检查点与全套门禁并输出 `REVIEW-003.md`。

[cp2]: <CHECKPOINT-002.md>
[r1]: <../REVIEW-001.md>
[r2]: <../REVIEW-002.md>
[candidate2]: <CHECKPOINT-002-candidate.sha256>
[license]: <../../../../LICENSE>
[web]: <../../../../index.html>
[fixes]: <../FIXES.md>
[progress]: <../PROGRESS.md>
[task]: <../TASK.md>
