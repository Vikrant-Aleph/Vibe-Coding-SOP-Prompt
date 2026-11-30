# 轻量任务记录：README 改写（引导网站使用与项目推进说明）

- 任务类型：轻量文档与测试适配任务（未分配 `T-000N` 目录，不改动 `T-0001`～`T-0007` 或 `audit-remediation`）
- 日期：2026-11-27（Asia/Shanghai）
- 基准与可访问边界：本地 `main` 分支无 `HEAD`（`No commits yet`，单一 worktree）；所有未提交改动仅存在当前工作区，不同分支或 worktree 间不自动共享，未执行 `git commit`、`git push` 或线上发布。

## 1. 修改目标

1. 精简 [README.md](../../README.md)，移除冗余的「按场景选择」与 34 套模板静态表格，改为重点引导访问者直接在线访问（Pages 启用后）或下载 [index.html](../../index.html) 本地离线打开使用。
2. 基于仓库现有 34 套提示词内容，站在项目使用者的角度补充说明：这套提示词构建出来的项目形态、推荐配置的 Agent 数量与职责分工（你作为项目负责人 + 主开发 Agent + 独立审查 Agent），以及日常从立项、定方案、授权实施、自检体验、独立评审闭环、验收归档到集成发布与维护的推进流程。
3. 同步更新 [test_repo_baseline.py](../../tests/test_repo_baseline.py) 中原强绑定 `README.md` 静态 34 行表格的校验逻辑，并在 [变更日志.md](../../变更日志.md) 登记用户可见改动。

## 2. 实际修改内容及影响范围

- [README.md](../../README.md)：重写首页内容，重点保留网站使用入口（在线与本地下载离线使用方式）、项目特征、最小三角色配置表、7 步日常推进流程与配套文档索引；保留 `GPL-3.0` 与 `IMPLEMENTATION-00N` 等必要说明，不编造尚未发布的 GitHub Pages URL。
- [tests/test_repo_baseline.py](../../tests/test_repo_baseline.py)：调整 `test_doc_titles_match_manual`，保留 [提示词逐项使用手册.md](../../提示词逐项使用手册.md) 与 [使用指南.md](../../使用指南.md) 的 34 项标题一致校验，同时验证 `README.md` 已去掉静态场景/模板大表并包含网页入口、角色与验收归档引导。
- [变更日志.md](../../变更日志.md)：在「未发布（直接复制版）」顶部补充本次 `README.md` 改写记录。
- 未改动范围：`提示词/`（34 篇）、`网页源码/`、[index.html](../../index.html)、`T-0001`～`T-0007` 与 `audit-remediation` 记录、以及 `LICENSE` 均保持不变。

## 3. 验证结果

- `python -B -m unittest discover -s tests -v`：退出码 `0`（26 项全部 `OK`）。
- `python -O -B -m unittest discover -s tests -q`：退出码 `0`（26 项全部 `OK`）。
- `node tests/verify_web.mjs`：退出码 `0`（`PASS`，168 组装用例 + 边界 + DOM 状态检查、42 场景、47 DOM ID）。

## 4. 未解决问题及风险说明

- **在线站点地址待公布**：仓库当前尚未绑定远程仓库与推送，因此 `README.md` 中仍提示 GitHub Pages 在启用后访问，未写死具体在线链接；后续启用 Pages 后可补充正式站点地址。
- **外部实战与真机浏览器验收**：真实桌面/移动浏览器体验与外部项目长期实战效果仍按仓库既有边界留待上线与实战阶段验证。
