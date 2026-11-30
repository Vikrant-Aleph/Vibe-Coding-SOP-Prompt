# T-0004 · SPEC-001 · 开源许可、公开脱敏与 GitHub Pages 准备

- 状态：APPROVED（维护者 2026-11-26 明确决定“GPL v3，启用 GitHub Pages，所有文档对外公开，真实浏览器人工体验验收等待github上线后进行”，并通过确认问答限定：只改工作区文件不执行 `git commit`、Pages 采用 `main + / (root)`、公开前先脱敏本机用户名与绝对路径）
- 背景：前序 `T-0003` 已交付工程与交接基线，维护者现已作出许可证、Pages 部署方式与文档公开边界决策，需在本地完成公开准备，留待维护者自行推送 GitHub 并开启 Pages 后再进行线上浏览器人工验收。
- 基准：`main` 无 `HEAD`，起始 97 文件清单见 [BASELINE-001.sha256][baseline]（SHA-256 `D060B3EECFC8BACF379E51491EA3ADD460F8E9EFD416DB4FE218DFB843AFFAAA`）。

| 需求 | 验收 |
| --- | --- |
| REQ-001：以 GNU GPL v3.0 确立项目正式开源许可证，并同步相关规范、指南、页脚与文档。 | AC-001：根目录存在 verbatim GNU GPL v3.0 [LICENSE][license]（SHA-256 与 FSF 原文一致、UTF-8 无 BOM / LF）；[授权说明.md][notice]、[README.md][readme]、[AGENTS.md][agents]、[贡献指南.md][contrib]、[变更日志.md][changelog] 与 [页面模板.html][page] / [index.html][index] 页脚准确体现 GPL-3.0，无“尚未指定许可证”残留冲突表述。 |
| REQ-002：更新公开与 GitHub Pages 部署文档（`main + / (root)` + `.nojekyll`），同步记录浏览器验收安排至 GitHub 上线后。 | AC-002：[网页部署说明.md][deploy]、[engineering.md][eng]、[AGENTS.md][agents] 明确全库文档在 GPL-3.0 下公开及 `main / (root)` 部署步骤，同时保留对自动触发部署操作及实机验收边界的提示；[audit-remediation 进度][legacy-progress] 同步记录真实浏览器手工验收等待 GitHub 上线后进行，不擅自关闭 `audit-remediation`。 |
| REQ-003：在公开前脱敏仓库中的本机用户名与本地绝对路径，并补充防回归与许可证校验。 | AC-003：全库源码与文档不再包含本机用户名、Windows 个人用户目录或工作区盘符绝对路径及完整 ACL 备份文件名/UUID；Python 基线测试覆盖 `LICENSE`、无本机敏感路径泄露及引用式相对链接检查；重新生成 `index.html` 且 Python/Node 全套离线门禁退出 0；不执行 `git commit` 或任何远端操作。 |

非目标：执行 `git commit` / `git push`、虚构远程仓库地址、代维护者开启远端 GitHub Pages、修改 34 套提示词业务语义或代替维护者完成上线后浏览器体验验收。

[baseline]: <checkpoints/BASELINE-001.sha256>
[license]: <../../../LICENSE>
[notice]: <../../../授权说明.md>
[readme]: <../../../README.md>
[agents]: <../../../AGENTS.md>
[contrib]: <../../../贡献指南.md>
[changelog]: <../../../变更日志.md>
[page]: <../../../网页源码/页面模板.html>
[index]: <../../../index.html>
[deploy]: <../../../网页部署说明.md>
[eng]: <../../engineering.md>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
