# T-0004 · REPORT-001 · 开源许可、公开脱敏与 GitHub Pages 准备

2026-11-26（Asia/Shanghai） · [SPEC-001.md][spec] / [PLAN-001.md][plan] · [CHECKPOINT-003.md][checkpoint]。

**结论：本地公开准备工作已达成全部可本地验证的 `REQ-001`～`REQ-003` 与 `AC-001`～`AC-003`，经第 3 轮独立复审（[REVIEW-003.md][review3]）通过并原地归档（`DONE`）。** 集成状态 `NOT_MERGED`，发布状态 `NOT_RELEASED`。本任务未执行 `git commit`、远程 `push`、GitHub 远端 Pages 启用或上线后的真实浏览器人工验收（按维护者指示，真实浏览器体验验收等待 GitHub 上线后进行）。

## 交付内容

1. **确定开源协议为 GNU GPL v3.0（`W-001` → `AC-001`）**：
   - 在根目录新增 verbatim FSF GNU GPL v3.0 [LICENSE][license]（35,147 字节，674 行，UTF-8 无 BOM / LF，SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`）。
   - 同步更新 [授权说明.md][notice]、[README.md][readme]、[AGENTS.md][agents]、[贡献指南.md][contrib]、[变更日志.md][changelog] 与 [页面模板.html][page] 页脚（`GPL-3.0 开源`），消除“尚未指定正式开源许可证”冲突表述。
2. **明确全库公开与 GitHub Pages `main / (root)` 部署指引，并记录线上浏览器验收时机（`W-002` → `AC-002`）**：
   - 更新 [网页部署说明.md][deploy]、[docs/engineering.md][eng] 与 [AGENTS.md][agents]：记录全库文档在 GPL-3.0 下公开，GitHub Pages 采用 `main` 分支 `/ (root)` + [.nojekyll][nojekyll]（0 字节）；同时说明向已启用分支推送或合并会自动更新站点的副作用，保留人工确认边界。
   - 在 [audit-remediation 进度][legacy-progress] 与 [INDEX.md][index] 中更新 `AC-005`/`AC-008` 真实浏览器人工体验验收时机：等待维护者推送并开启 GitHub Pages 后在线上及本地验证，不擅自关闭 `audit-remediation`。
3. **公开前本机路径脱敏、网页重建与回归门禁强化（`W-003` → `AC-003`）**：
   - 脱敏 [AUDIT.md][audit]、[engineering-baseline 报告][eb-report]、`T-0001` 五份记录（`TASK` / `PROGRESS` / `REVIEW-001` / `REVIEW-002` / `REPORT-001`）、[T-0002/AUDIT-001.md][t2-audit] 与 `T-0003` 四份记录（`PROGRESS` / `REVIEW-001` / `REVIEW-002` / `CHECKPOINT-001`）中的本机用户名、Windows 盘符绝对路径及 ACL 备份文件名。
   - 强化 [tests/test_repo_baseline.py][pytests]：将 `test_markdown_relative_links` 升级为 `strip_markdown_code()` + `check_markdown_links()`（对齐缩进与长闭合围栏、行内反引号、换行引用定义、`<...>` 与标题、`?` 查询参数及 `.is_relative_to(ROOT)` 越界校验，附正反例测试）；新增 `test_license_pages_and_no_local_user_paths` 与 `test_license_pages_and_paths_negative_cases`（无自豁免、无硬编码用户名、扫描全库文本与 dotfiles，并验证 `变更日志.md` 未发布章节与 `docs/engineering.md`）。
   - 重新生成 [index.html][web]（376,284 字节，SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`），并在隔离临时副本重建确认逐字节一致。

## 验收与三轮独立审查证据

- **独立审查闭环**：
  - [REVIEW-001.md][review1] 发现 `R-001`（P2，测试自豁免/拆分用户名/路径与配置漏检）、`R-002`（P2，变更日志未发布章节残留冲突声明）与 `R-003`（P3，Markdown 链接围栏与越界校验不全）。
  - [REVIEW-002.md][review2] 核实关闭 `R-001`～`R-003` 为 `VERIFIED`（并附隔离副本 10+ 组对抗探针），新发现 `R-004`（P2，`CHECKPOINT-002.md` 相对路径少写一级 `../` 导致 `unittest` 失败）。
  - [REVIEW-003.md][review3] 在修复 [CHECKPOINT-002.md][cp2] 并定稿 [CHECKPOINT-003.md][checkpoint] 后独立重算 97 候选文件清单（SHA-256 `B1523BE99465E0FFAAA2C28D0DCEFD16FBFEDA3F204CE46648C3399C566FC449`）全部一致，确认 `R-004` 为 **`VERIFIED`**，台账 [FIXES.md][fixes] 全部 4 项问题均已复审关闭。
- **门禁实测结果**（收尾落盘后复跑）：
  - `python -B -m unittest discover -s tests -v`（Windows / Python 3.12.10）：`22` 项全部 `OK`，退出码 `0`。
  - `node tests/verify_web.mjs`（Windows / Node.js v24.18.0）：`PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)`，退出码 `0`。
  - 隔离临时副本重建 `python -B 网页源码/生成网页.py` + `unittest` + `verify_web.mjs`：产物与磁盘 `index.html` 逐字节相等。
  - 现场边界说明：首次在受限沙箱直接覆盖根目录 `index.html` 曾因文件权限返回 `PermissionError`，经维护者单次授权原命令重跑成功；未修改权限配置。

## 未验证事项与维护者后续操作

- **当前未执行（需维护者操作）**：
  1. 在本地初始化/创建期望的 Git 提交（`git add` / `git commit`），配置目标 GitHub 远程仓库并执行 `git push`。
  2. 在 GitHub 仓库 Settings → Pages 中选择 `Deploy from a branch` → `main` / `/ (root)` 并保存以启用线上站点。
  3. 站点上线后，在真实桌面与移动端浏览器访问线上 Pages URL 完成 `audit-remediation` 遗留的 `AC-005` / `AC-008` 手动体验验收（交互、焦点、剪贴板回退、`.md` 下载），并回写 `audit-remediation` 收尾状态。
- **环境未覆盖**：Python 3.10 最低版本、Linux 环境及远程 GitHub Actions 尚未实跑；34 套提示词在真实项目中的实战效果仍待验证。

[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[checkpoint]: <checkpoints/CHECKPOINT-003.md>
[cp2]: <checkpoints/CHECKPOINT-002.md>
[review1]: <REVIEW-001.md>
[review2]: <REVIEW-002.md>
[review3]: <REVIEW-003.md>
[fixes]: <FIXES.md>
[license]: <../../../LICENSE>
[notice]: <../../../授权说明.md>
[readme]: <../../../README.md>
[agents]: <../../../AGENTS.md>
[contrib]: <../../../贡献指南.md>
[changelog]: <../../../变更日志.md>
[page]: <../../../网页源码/页面模板.html>
[web]: <../../../index.html>
[deploy]: <../../../网页部署说明.md>
[eng]: <../../engineering.md>
[nojekyll]: <../../../.nojekyll>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
[index]: <../INDEX.md>
[audit]: <../../archive/AUDIT.md>
[eb-report]: <../engineering-baseline/REPORT.md>
[t2-audit]: <../T-0002-repository-audit/AUDIT-001.md>
[pytests]: <../../../tests/test_repo_baseline.py>
