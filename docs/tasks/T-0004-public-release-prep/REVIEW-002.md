# T-0004 · REVIEW-002 · 独立复审

审查轮次：002（承接 [REVIEW-001.md][r1]；原报告完整保留未改写） · 审查者：未参与修复的独立审查 Agent（`public-review`） · 2026-11-26（Asia/Shanghai）。

**结论：第二轮独立复审未通过（`R-001`～`R-003` 原问题均已验证关闭为 `VERIFIED`，但新发现阻断门禁的问题 `R-004`）。** 97 份第二候选文件清单核算无误（较第一候选仅改 [docs/engineering.md][eng]、[tests/test_repo_baseline.py][pytests] 与 [变更日志.md][changelog]），[REVIEW-001.md][r1]、[index.html][artifact] 与 [LICENSE][license] 均逐字节未变；`node tests/verify_web.mjs` 退出 `0`；但在当前工作区直接运行 `python -B -m unittest discover -s tests -v`（22 项）实际退出 `1`（`test_markdown_relative_links` 检出 [CHECKPOINT-002.md][cp2] 第 19–23 行存在 5 处相对链接断链）。请继续保持 `IN_REVIEW`，待修复 [CHECKPOINT-002.md][cp2]（并同步补充检查点/进度实测记录、确保修改后复跑 `unittest` 退出 `0`）后再行定向复审（`REVIEW-003.md`），不得据此标记 `ACCEPTED` 或 `DONE`。

## 1. 接手核查、Git 真实状态与候选差异

按 [AGENTS.md][agents] 与 [任务与交接协议][handoff] 的 8 步恢复顺序从磁盘只读核查：

1. **Git 真实状态与台账**：工作区 `<workspace-root>` 为单一 worktree（`git symbolic-ref HEAD` 为 `refs/heads/main`）；`git rev-parse --verify HEAD` 退出 `128`（无 `HEAD` / 无提交），`git remote -v` 与 `git diff --cached --stat` 为空。[INDEX.md][index]、[TASK.md][task]、[SPEC-001.md][spec]、[PLAN-001.md][plan]、[PROGRESS.md][progress] 与 [FIXES.md][fixes] 一致为 `IN_REVIEW` / `NOT_MERGED` / `NOT_RELEASED`；有效需求与计划保持 `APPROVED`；[FIXES.md][fixes] 将 `R-001`～`R-003` 均标为 `FIXED_PENDING_REVIEW`。
2. **第二候选 97 文件独立重算**：
   - 按 `git -c core.quotepath=false ls-files --others --exclude-standard` 排除 [INDEX.md][index] 与 `docs/tasks/T-0004-public-release-prep/*`，经 PowerShell `Sort-Object -CaseSensitive` 排序后核对 [CHECKPOINT-002-candidate.sha256][candidate2]：共 97 项，排序完全一致，清单 SHA-256 为 `B1523BE99465E0FFAAA2C28D0DCEFD16FBFEDA3F204CE46648C3399C566FC449`，逐文件重算与磁盘 **97/97 完全一致**（0 差异）。
   - **相对 [第一候选清单][candidate1]（`EC4623FC...DEC6`）的差异**：新增 `0`、删除 `0`、仅修改 3 个文件：
     - [docs/engineering.md][eng]（SHA-256 `1C8F4502664919FC9D2C2B2B0893EDA4E0388F6CA2E27D4058CFF2B4FD4C1B89`）
     - [tests/test_repo_baseline.py][pytests]（SHA-256 `17D61F463EB43139B15CD41911B92FB11DF474A202029AEDC757905CE96411E1`）
     - [变更日志.md][changelog]（SHA-256 `D182B002B8F422898E7592FA44BEC485235A419ACB99C3304BF7A369C5A43ED9`）
   - **关键保护对象未变确认**：[REVIEW-001.md][r1] 原文（SHA-256 `1E96D07852FFDEB4F4F5D4E7BEC9090EAACF3E9B98C29E5F7CD118AEA9CDF093`）、[index.html][artifact]（376,284 字节，SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`）、[LICENSE][license]（35,147 字节，SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`）及其余 91 份候选文件均逐字节未变；全库所有文件均为 UTF-8 无 BOM / LF 换行。

## 2. 独立门禁与对抗探针验证结果

| 验证项 | 命令 / 方法 | 退出状态 | 实测结果 |
| --- | --- | --- | --- |
| Python 离线门禁全量测试 | `python -B -m unittest discover -s tests -v` | **`1`（FAILED: failures=1）** | `Ran 22 tests in 0.683s`：21 项 `ok`，`test_markdown_relative_links` **FAIL**（检出 [CHECKPOINT-002.md][cp2] 第 19–23 行 5 处断链，详见 `R-004`） |
| Node.js 前端全量验证 | `node tests/verify_web.mjs` | `0`（PASS） | `PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)` |
| `R-001` / `R-002` 隔离副本对抗探针 | 复制全库至系统临时目录，调用 `check_license_pages_and_paths()` 并逐项注入反例 | 驱动 `0` | 全库 109 个文件扫描无漏；注入测试文件自身、无斜杠/其他盘符路径、Unix `/Users` 与 `/home`、行中/行首后 UNC、大写 `acl-backup`、dotfiles（`.editorconfig`/`.gitattributes`/`.nojekyll`）及文档缺失/冲突均准确抛出 `AssertionError` |
| `R-003` 隔离副本边界探针 | 在临时全库副本仅修正副本内的 `CHECKPOINT-002.md` 断链后，调用 `check_markdown_links()` 测试正反例 | 驱动 `0` | 2 空格缩进反引号/波浪线长闭围栏、行内反引号正则示例、行内 `<target?v=1#L1>` 含标题、换行引用定义全返回 `([], [])`；缺引用、断链引用、折叠缺定义与仓库根外相对链接均准确检出 |

## 3. 按原编号复审结论（`R-001`～`R-003`）

| 问题 ID | 原严重度 | 核实与独立复审证据 | 复审结论 |
| --- | --- | --- | --- |
| `R-001` | P2 | [tests/test_repo_baseline.py][pytests-sec] 已完全移除拆分硬编码的本机用户名与整文件自豁免；改为扫描全库 109 个非 `.git`/`__pycache__` 文本文件（含 `.gitignore`、`.editorconfig`、`.gitattributes`、`.nojekyll` 与测试文件自身），覆盖任意 Windows 盘符绝对路径、Unix `/Users/` 与 `/home/` 路径、UNC 路径及大小写不敏感 `acl-backup-<hex>`；同步将 [docs/engineering.md][eng] 与 [变更日志.md][changelog]（未发布章节）纳入 GPL-3.0 与无冲突校验，并新增 `test_license_pages_and_paths_negative_cases`（[第 429–474 行][pytests-neg]）。隔离副本 10+ 组对抗探针全部按预期拦截（仅极低概率“文件第 0 字节无前导空白的裸 UNC 路径”及当前仓库不存在的 `.txt` 扩展名未覆盖，不构成原发现阻塞）。 | **`VERIFIED`（已关闭）** |
| `R-002` | P2 | [变更日志.md:21][changelog-l21] 已修订为「`桌面/移动真机手动视觉体验与 34 套模板真实项目实战仍待确认；开源协议随后已由维护者正式指定为 GNU GPL v3.0`」，与同节 [第 5–7 行][changelog-top]及 `SPEC-001` `AC-001` 一致；`check_license_pages_and_paths()` 的 `unreleased` 区块校验及对抗探针确认对残留冲突描述可拦截失败。 | **`VERIFIED`（已关闭）** |
| `R-003` | P3 | [tests/test_repo_baseline.py][pytests-links] 已抽出 `strip_markdown_code()` 与 `check_markdown_links()`，对齐 [test_task_records.py][recordgate-re] 的 0–3 空格缩进与更长闭合围栏处理，忽略行内反引号代码段，支持换行引用定义、`<...>` 与标题、剥离 `?` 查询参数并校验 `.resolve().is_relative_to(root_resolved)`；新增 `test_markdown_relative_links_edge_cases`（[第 355–384 行][pytests-edge]）并在独立探针中验证正反例全部符合预期。 | **`VERIFIED`（已关闭）** |

## 4. 新发现项（连续编号）

### R-004 · P2 · `CHECKPOINT-002.md` 存在 5 处相对路径断链，导致仓库 Python 门禁实际运行失败（`exit 1`）

- **位置**：[CHECKPOINT-002.md:19–23][cp2-links]（及 [CHECKPOINT-002.md:12][cp2-claim] / [PROGRESS.md:13][progress-claim] 中的通过声明）
- **复现证据**：
  1. [CHECKPOINT-002.md][cp2] 位于仓库根下 4 级目录（`docs/tasks/T-0004-public-release-prep/checkpoints/`），但第 19–23 行引用定义少写了一级 `../`，实际解析指向不存在路径：
     - `[license]: <../../../LICENSE>`（解析到 `docs/LICENSE`，实际应为 `../../../../LICENSE`）
     - `[web]: <../../../index.html>`（解析到 `docs/index.html`，实际应为 `../../../../index.html`）
     - `[eng]: <../../engineering.md>`（解析到 `docs/tasks/engineering.md`，实际应为 `../../../engineering.md`）
     - `[pytests]: <../../../tests/test_repo_baseline.py>`（解析到 `docs/tests/test_repo_baseline.py`，实际应为 `../../../../tests/test_repo_baseline.py`）
     - `[changelog]: <../../../变更日志.md>`（解析到 `docs/变更日志.md`，实际应为 `../../../../变更日志.md`）
  2. 在当前工作区直接执行官方门禁 `python -B -m unittest discover -s tests -v`，实际返回 **`FAILED (failures=1)`**，退出码 **`1`**（`test_markdown_relative_links` 报错上述 5 处断链）。
  3. [CHECKPOINT-002.md:12][cp2-claim] 与 [PROGRESS.md:13][progress-claim] 均记为已完成并「复跑 22 项 Python 门禁通过」，说明定稿 [CHECKPOINT-002.md][cp2] 之后未再次运行完整 `unittest`。
- **影响**：违反质量门禁「在最终落盘候选与检查点后重新运行全部相关门禁并退出 `0`」原则，阻断任务 `ACCEPTED` / `DONE`。
- **修复建议与下轮复验方向**：
  - 修正 [CHECKPOINT-002.md:19–23][cp2-links] 的 5 处相对链接层级（各补一级 `../`），或按任务协议保留 [CHECKPOINT-002.md][cp2] 历史并在新 `CHECKPOINT-003.md` / 修正后的检查点定稿；保持 `CHECKPOINT-002-candidate.sha256`（97 候选文件）无误且全部落盘修改结束后再运行 `python -B -m unittest discover -s tests -v`（22 项 `OK`，退出码 `0`）与 `node tests/verify_web.mjs`（退出码 `0`），由独立审查在下一轮（`REVIEW-003.md`）定向复验 `R-004` 与全套门禁。

## 5. 范围守恒与未验证边界

- 本轮仅新增本报告 `REVIEW-002.md`，未修改任何源码、测试、[FIXES.md][fixes]、[REVIEW-001.md][r1]、[index.html][artifact] 或任务状态，未执行 `git commit`、`push` 或远端操作。
- 真实桌面/移动浏览器人工视觉与交互验收、GitHub Pages 线上访问与远程 GitHub Actions 运行仍按 [SPEC-001.md][spec] 保留至维护者推送上线后执行。

[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[index]: <../INDEX.md>
[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[progress-claim]: <PROGRESS.md#L13>
[fixes]: <FIXES.md>
[r1]: <REVIEW-001.md>
[cp2]: <checkpoints/CHECKPOINT-002.md>
[cp2-claim]: <checkpoints/CHECKPOINT-002.md#L12>
[cp2-links]: <checkpoints/CHECKPOINT-002.md#L19-L23>
[candidate1]: <checkpoints/CHECKPOINT-001-candidate.sha256>
[candidate2]: <checkpoints/CHECKPOINT-002-candidate.sha256>
[license]: <../../../LICENSE>
[artifact]: <../../../index.html>
[eng]: <../../engineering.md>
[changelog]: <../../../变更日志.md>
[changelog-top]: <../../../变更日志.md#L5-L7>
[changelog-l21]: <../../../变更日志.md#L21>
[pytests]: <../../../tests/test_repo_baseline.py>
[pytests-links]: <../../../tests/test_repo_baseline.py#L19-L84>
[pytests-sec]: <../../../tests/test_repo_baseline.py#L86-L138>
[pytests-edge]: <../../../tests/test_repo_baseline.py#L355-L384>
[pytests-neg]: <../../../tests/test_repo_baseline.py#L429-L474>
[recordgate-re]: <../../../tests/test_task_records.py#L20-L25>
