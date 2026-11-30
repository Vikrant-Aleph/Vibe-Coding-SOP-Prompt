# T-0004 · 独立审查问题台账

首次发现与原证据见 [REVIEW-001.md][round1]；复审须沿用原编号。

| ID | 严重度 | 核实与修复 | 当前状态 |
| --- | --- | --- | --- |
| R-001 | P2 | 已在 [test_repo_baseline.py][pytests] 移除拆分硬编码用户名与整文件自豁免，覆盖全库 109 个文本文件（含 dotfiles）通用敏感路径模式并补充正反例测试。 | VERIFIED（[REVIEW-002.md][round2]） |
| R-002 | P2 | 已修订 [变更日志.md][changelog-l21]「未发布（直接复制版）」条目括号说明并纳入自动化断言。 | VERIFIED（[REVIEW-002.md][round2]） |
| R-003 | P3 | 已抽出 `strip_markdown_code()` 与 `check_markdown_links()` 并新增边界正反例测试。 | VERIFIED（[REVIEW-002.md][round2]） |
| R-004 | P2 | 核实成立（[REVIEW-002.md][round2]）。已补齐 [CHECKPOINT-002.md][cp2] 第 19–23 行 5 处引用定义的 `../` 层级，新建定稿 [CHECKPOINT-003.md][cp3]，并在全部文件落盘后重跑 22 项 Python 门禁与 Node 验证均退出 0。 | VERIFIED（[REVIEW-003.md][round3]） |

[round1]: <REVIEW-001.md>
[round2]: <REVIEW-002.md>
[round3]: <REVIEW-003.md>
[cp2]: <checkpoints/CHECKPOINT-002.md>
[cp3]: <checkpoints/CHECKPOINT-003.md>
[pytests]: <../../../tests/test_repo_baseline.py>
[changelog-l21]: <../../../变更日志.md#L21>
