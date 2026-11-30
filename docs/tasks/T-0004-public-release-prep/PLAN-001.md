# T-0004 · PLAN-001 · 本地公开准备实施方案

- 状态：APPROVED（依据维护者本轮直接决策与问答确认；仅修改工作区文件，不创建 Git 提交或触发远端操作）
- 关联需求：SPEC-001.md
- 日期：2026-11-26（Asia/Shanghai）

保留零第三方依赖、Python 3.10+ 标准库构建、原生 HTML/CSS/JS 与既有目录归档策略。所有变更均在本地工作区完成，并经未参与实施的独立 Agent 复核后交付。

| 子任务 | 范围、依赖与验证 | 回退边界 |
| --- | --- | --- |
| W-001 → AC-001 | 核对并写入 verbatim GNU GPL v3.0 `LICENSE`；同步 `授权说明.md`、`README.md`、`AGENTS.md`、`贡献指南.md`、`变更日志.md` 及 `网页源码/页面模板.html` 页脚。 | 仅删除新增 `LICENSE` 与回退本轮文档/页脚改动。 |
| W-002 → AC-002 | 更新 `网页部署说明.md`、`docs/engineering.md`、`AGENTS.md` 为 `main / (root)` + `.nojekyll` 公开部署指引；同步 `audit-remediation/PROGRESS.md` 与 `INDEX.md` 中浏览器验收时机说明。依赖 W-001。 | 回退对应文档表述；不动 `audit-remediation` 已闭环代码与历史审查。 |
| W-003 → AC-003 | 脱敏 `AUDIT.md` 及 `docs/tasks/`（含旧任务与 `T-0001`–`T-0003`）中的本机用户名、绝对路径及 ACL 备份文件名；在 `tests/test_repo_baseline.py` 增加 `LICENSE`、无本机路径泄露与 Markdown 引用式链接校验；重新生成 `index.html` 并运行 Python/Node 全套验证。依赖 W-001/W-002。 | 保留历史结论与相对链接；通过基线清单可对比具体改动。 |
| W-004 → AC-001/002/003 | 固定本任务候选清单，由独立审查 Agent 只读复核变更、验证离线门禁并输出 `REVIEW-001.md`；关闭发现问题（如有）后写入 `REPORT-001.md` 并原地归档为 `DONE`。依赖 W-003。 | 不执行 `git commit`、`push` 或线上部署。 |
