# T-0004 · REVIEW-001 · 独立审查

审查轮次：001 · 审查者：未参与实施的独立审查 Agent（`public-review`） · 2026-11-26（Asia/Shanghai）。

**结论：首轮本地独立审查未通过。** Git 真实状态与任务台账一致，候选 97 文件清单与 `BASELINE-001` 差异（24 修改 + 1 新增 `LICENSE`）核对无误，根目录 `LICENSE` 为 verbatim GNU GPL v3.0，[index.html][artifact] 与标准库构建字节相等，现行 Python 20 项与 Node 168+ 组检查均退出 `0`；全库未检出遗留 Windows 盘符绝对路径、完整 ACL 备份文件名或工作区外路径。但存在两项 P2 问题与一项 P3 问题（`R-001`～`R-003`）：`test_license_pages_and_no_local_user_paths` 对测试文件自身整文件自豁免、在公开测试源码中仍以字符串拼接保留本机用户名，且路径/扩展名/冲突声明校验存在漏检；[变更日志.md][changelog-l21] 在「未发布（直接复制版）」内仍残留「正式开源许可证仍待维护者指定」；`test_markdown_relative_links` 对缩进围栏、行内反引号代码段、换行引用定义与仓库越界边界存在漏/误判风险且缺正反例测试。请保持 `IN_REVIEW`，由主开发 Agent 在本地修复并更新候选后再行独立复审（`REVIEW-002.md`），不得据此标记 `ACCEPTED` 或 `DONE`。

## 1. 接手核查、Git 真实状态与候选范围

严格按 [AGENTS.md][agents] 与 [任务与交接协议][handoff] 的 8 步恢复顺序从磁盘只读核查：

1. **Git 真实状态与台账一致性**：工作区 `<workspace-root>` 为单一 worktree（分支 `main`，`git symbolic-ref HEAD` 为 `refs/heads/main`）；`git rev-parse --verify HEAD` 退出 `128`（无 `HEAD` / 无提交），`git branch -a`、`git remote -v`、`git diff --cached --stat` 与 `git show-ref` 均无提交/远程配置；共 105 个未跟踪非忽略文件（含 97 候选 + [INDEX.md][index] + 7 份 `T-0004` 文档），另有 1 个被 `.gitignore` 忽略的 `tests/__pycache__/test_repo_baseline.cpython-312.pyc`。[INDEX.md][index]、[TASK.md][task]、[SPEC-001.md][spec]、[PLAN-001.md][plan]、[PROGRESS.md][progress] 与 [CHECKPOINT-001.md][checkpoint] 状态一致，均为 `IN_REVIEW`、`NOT_MERGED`、`NOT_RELEASED`，有效需求与计划均为 `APPROVED` 且相互关联，无未批准越界实施。
2. **基线与候选哈希重算**：
   - [BASELINE-001.sha256][baseline]（97 条）：SHA-256 `D060B3EECFC8BACF379E51491EA3ADD460F8E9EFD416DB4FE218DFB843AFFAAA`。
   - [CHECKPOINT-001-candidate.sha256][candidate]（97 条，按 `git ls-files --others --exclude-standard` 排除 [INDEX.md][index] 与本任务目录后以 PowerShell `Sort-Object -CaseSensitive` 排序）：清单 SHA-256 `EC4623FC9C9BF9430150B9076A96F034DFD53FC1FE2FE95ADE9FD7C441ABDEC6`，逐文件重算与磁盘 **97/97 完全一致**（0 差异）。
   - **实际差异范围（对比基线）**：
     - **新增 1 个**：[LICENSE][license]（35,147 字节，SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`）。
     - **修改 24 个**（候选内 23 个 + 排除在候选清单外的 [INDEX.md][index] 1 个）：[AGENTS.md][agents]、[AUDIT.md][audit]、[README.md][readme]、[docs/engineering.md][eng]、[docs/tasks/INDEX.md][index]、[docs/tasks/audit-remediation/PROGRESS.md][legacy-progress]、[docs/tasks/engineering-baseline/REPORT.md][eb-report]、`T-0001` 五份记录（[TASK][t1-task]、[PROGRESS][t1-prog]、[REVIEW-001][t1-r1]、[REVIEW-002][t1-r2]、[REPORT-001][t1-rep]）、[T-0002/AUDIT-001.md][t2-audit]、`T-0003` 四份记录（[PROGRESS][t3-prog]、[REVIEW-001][t3-r1]、[REVIEW-002][t3-r2]、[CHECKPOINT-001][t3-cp1]）、[index.html][artifact]、[tests/test_repo_baseline.py][pytests]、[变更日志.md][changelog]、[授权说明.md][notice]、[网页源码/页面模板.html][page]、[网页部署说明.md][deploy]、[贡献指南.md][contrib]。
     - **保持不变 73 个**：全部 34 份提示词、[提示词逐项使用手册.md][manual]、[使用指南.md][guide]、[场景数据.py][scenes]、[生成网页.py][generator]、[持久化任务文档模板.md][templates]、[test_task_records.py][recordgate]、[verify_web.mjs][nodegate]、[.github/workflows/ci.yml][ci] 等均与基线逐字节一致。
   - **构建确定性核对**：独立将 [生成网页.py][generator] 的 `write_index()` 输出至临时目录并与工作区 [index.html][artifact] 逐字节对比，完全相等（376,284 字节，LF，SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`）。

## 2. 许可证、公开声明与脱敏专项核查

1. **GNU GPL v3.0 原文核对**：[LICENSE][license] 为 674 行、UTF-8 无 BOM、LF 换行、35,147 字节，SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`，与 FSF GNU General Public License Version 3（29 June 2007）原文逐字节一致。
2. **文档与页脚一致性核对**：[授权说明.md][notice]、[README.md][readme]、[AGENTS.md][agents]、[贡献指南.md][contrib]、[网页部署说明.md][deploy]、[docs/engineering.md][eng] 与 [页面模板.html][page-footer] / [index.html][artifact-footer] 页脚均准确体现 GPL-3.0 开源、全库文档公开、`main / (root)` + [.nojekyll][nojekyll]（0 字节）部署以及真实浏览器验收等待 GitHub 上线后进行（[audit-remediation/PROGRESS.md][legacy-progress] 同步为等待上线后实测）。唯一残余冲突见 `R-002`（[变更日志.md][changelog-l21]「未发布（直接复制版）」条目末尾）。
3. **全库敏感信息独立扫描**：扫描磁盘全部 105 个非 `.git` / `__pycache__` 文件（含 dotfiles、`.sha256`、`index.html`、`LICENSE` 及全部历史任务记录）：
   - 全库 105 个文件均为 UTF-8 无 BOM、LF 换行。
   - 全库未发现遗留 Windows 盘符绝对路径（`C` 盘/`D` 盘等）、`/Users/`、`/home/`、`AppData`、完整 ACL 备份文件名（带长十六进制后缀）或测试源码之外的本机用户名。
   - **例外发现**：[tests/test_repo_baseline.py:323][pytests-user] 仍在公开源码中以两段字符串字面量拼接硬编码了脱敏前的本机操作系统用户名（详见 `R-001`）。

## 3. 独立运行门禁与检查有效性实测

| 检查项 | 命令 / 方式 | 退出状态 | 实测结果与边界 |
| --- | --- | --- | --- |
| Python 基线与任务记录全量测试 | `python -B -m unittest discover -s tests -v` | `0`（PASS） | `Ran 20 tests in 0.436s OK`（Windows / Python 3.12.10） |
| Node.js 前端全量验证 | `node tests/verify_web.mjs` | `0`（PASS） | `PASS (168 real assembled() cases + boundary cases + DOM state/a11y checks, 42 scenarios, 47 DOM IDs)`（Node.js v24.18.0） |
| 隔离临时目录重建产物比对 | `write_index(ROOT, tmp/index.html)` | `0`（PASS） | 376,284 字节逐字节一致，无 `\r\n` |
| 全库 Markdown 链接与行号锚点核查 | Python 遍历全部 `.md` 文件 | `0`（PASS） | 861 条本地相对链接及 `#L...` 行号锚点 0 断链、0 越界、0 重复或未使用引用定义 |
| `test_license_pages_and_no_local_user_paths` 有效性与豁免测试 | 复制全库至系统临时目录注入反例并调用实际测试 | 驱动 `0` | 检出整文件自豁免及多类路径/配置/冲突描述漏检（见 `R-001`、`R-002`） |
| `test_markdown_relative_links` 边界探针 | 复制全库至系统临时目录注入正反例 | 驱动 `0` | 常规断链与缺定义均可拦截；缩进围栏、行内代码、换行定义与越出仓库边界存在缺陷（见 `R-003`） |

## 4. 发现清单（稳定问题 ID）

### R-001 · P2 · `test_license_pages_and_no_local_user_paths` 存在整文件自豁免、公开源码保留拆分用户名及路径与配置漏检

- **位置**：[tests/test_repo_baseline.py:306–337][pytests-sec]
- **证据（实际测试复现）**：
  1. **整文件自豁免过多**：第 332–333 行 `if p.resolve() == Path(__file__).resolve(): continue` 直接跳过整个 [tests/test_repo_baseline.py][pytests]。在隔离临时副本中向 `tests/test_repo_baseline.py` 注入模拟 Windows 个人用户目录路径、工作区盘符路径与长十六进制 `acl-backup` 文件名后运行 `test_license_pages_and_no_local_user_paths`，测试仍返回 `PASS`。且第 323–325 行正则字面量本就不匹配其自身源码文本（第 323 行为拼接表达式），不需要整文件豁免。
  2. **公开源码仍硬编码拆分后的真实本机用户名**：第 323 行使用两段字面量拼接 `r"(?i)" + "<前段>" + "<后段>"` 作为黑名单规则。随仓库按 GPL-3.0 公开后，外部读者仍可直接从 [tests/test_repo_baseline.py:323][pytests-user] 还原出维护者本机操作系统用户名，不符合 [SPEC-001.md:11][spec] `AC-003`「全库源码与文档不再包含本机用户名……」的公开脱敏目标。
  3. **敏感路径与配置文件漏检**：
     - 第 324 行路径正则仅匹配盘符后紧跟 `Users` 或 `project` 加路径分隔符的格式。在隔离副本中向 [README.md][readme] 分别追加 Windows `Program Files` 盘符路径、`D` 盘其他工作目录路径、macOS `/Users/` 个人路径以及 Linux `/home/` 个人路径，测试均返回 `PASS`（漏检）；不带尾部斜杠的盘符用户/项目目录及 UNC 网络路径亦未覆盖。
     - 第 329–331 行仅扫描 `{".md", ".py", ".html", ".mjs", ".js", ".yml", ".yaml", ".sha256"}` 与 `LICENSE`，向 [.gitignore][gitignore] 注入模拟个人用户目录路径实测 `PASS`（漏检），且 [.editorconfig][editorconfig]、[.gitattributes][gitattributes]、[.nojekyll][nojekyll] 等仓库文本文件亦不在检查列表内。
  4. **许可证一致与冲突声明覆盖不全**：第 314–317 行只校验了 5 个文件，未覆盖同属 `AC-001`/`AC-002` 验收对象的 [变更日志.md][changelog] 与 [docs/engineering.md][eng]；第 317 行正则 `r"尚未指定正式(?:开源)?许可证|未指定正式(?:开源)?许可证"` 也漏检了「正式开源许可证仍待维护者指定」（向 [变更日志.md][changelog] 注入该句实测 `PASS`）。
- **修复建议与复验方法**：
  - 移除第 323 行硬编码拆分用户名与第 332–333 行整文件自豁免；改为不依赖具体个人用户名的通用路径/敏感特征模式（覆盖任意 Windows 盘符绝对路径、无尾部斜杠常见个人目录、Unix `/Users/` 与 `/home/` 路径、UNC 路径、大小写不敏感 `acl-backup` 十六进制后缀等），并覆盖仓库全部非 `.git`/`__pycache__` 文本文件。
  - 将 [变更日志.md][changelog]（非历史章节）与 [docs/engineering.md][eng] 纳入 GPL-3.0 与无冲突表述校验，并补充内存反例验证各新增规则及测试文件自身均可触发失败。

### R-002 · P2 · `变更日志.md`「未发布（直接复制版）」内仍残留「正式开源许可证仍待维护者指定」冲突表述

- **位置**：[变更日志.md:21][changelog-l21]（对比同节第 5–7 行 [变更日志.md:5-7][changelog-top]）
- **证据**：
  - [变更日志.md:5-7][changelog-top] 在 `## 未发布（直接复制版）` 首条已声明「确立项目开源协议为 GNU GPL v3.0」。
  - 然而同在 `## 未发布（直接复制版）` 节下的第 21 行（`T-0001` 子条末尾，不在下方的 `## 历史轮次：...` / `## 早期版本（历史记录）` 历史归档章节内）仍保留未标注时效边界的原文：`（桌面/移动真机手动视觉体验与 34 套模板真实项目实战仍待确认，正式开源许可证仍待维护者指定）。`
  - 与 [SPEC-001.md:9][spec] `AC-001`「[变更日志.md][changelog] ……准确体现 GPL-3.0，无“尚未指定许可证”残留冲突表述」存在直接文本冲突。
- **修复建议与复验方法**：
  - 修订 [变更日志.md:21][changelog-l21] 括号说明（例如删去「正式开源许可证仍待维护者指定」，或显式注记该许可证随后已在本轮确立为 GNU GPL v3.0），同时保留真机体验与 34 套模板实战仍待确认的客观限制；并与 `R-001` 联动加入自动化断言防止回归。

### R-003 · P3 · `test_markdown_relative_links` 围栏剥离与引用链接边界校验不完整且缺少正反例自测

- **位置**：[tests/test_repo_baseline.py:228–265][pytests-links]
- **证据（实际测试复现）**：
  - 当前全库 861 条本地相对链接经独立检查全部有效，`test_markdown_relative_links` 对常规断链（缺失引用定义、引用目标不存在及折叠引用缺失）均可正确拦截失败。
  - 但对比仓库内已加固的 [test_task_records.py:20-25][recordgate-re]，[test_repo_baseline.py:231-263][pytests-links] 存在边界不一致与自测缺失：
    1. 第 237 行仅剥离零缩进且闭合等长的代码块围栏，实测在 2 空格缩进围栏或行内反引号中出现示例引用（或形如正则字符组紧跟括号分组的文本）时会触发误报失败；
    2. 第 232 行 `ref_def_re` 不支持合法换行定义（即引用标签与目的地分两行书写），实测误报缺失定义；第 238 行行内链接未剥离尖括号目的地与链接标题，实测行内尖括号有效路径误报断链；第 242/256 行未剥离 `?` 查询参数，且未检查 `.resolve().is_relative_to(ROOT)`，无法拦截指向仓库根目录之外的宿主机已有文件链接；
    3. 当前测试集未包含针对 `test_markdown_relative_links` 的正反例回归测试。
- **修复建议与复验方法**：
  - 对齐 [test_task_records.py:20-25][recordgate-re] 的围栏/行内代码剥离及目标解析规则，增加 `is_relative_to(ROOT)` 校验，并补充正反例测试覆盖断链引用、缺失定义、缩进围栏、换行定义与越界相对路径。

## 5. 未验证事项与审查边界说明

1. 本轮仅只读审查工作区磁盘文件并运行离线双门禁与临时隔离副本探针，未修改任何源码、测试、[index.html][artifact] 或任务生命周期状态，未执行 `git commit`、`push` 或远程操作。
2. 真实桌面/移动端浏览器交互体验、线上 GitHub Pages 部署状态与远程 GitHub Actions 运行按 [SPEC-001.md][spec] 保留给维护者推送上线后执行，不在本轮本地审查范围内。

[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[index]: <../INDEX.md>
[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[checkpoint]: <checkpoints/CHECKPOINT-001.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[candidate]: <checkpoints/CHECKPOINT-001-candidate.sha256>
[license]: <../../../LICENSE>
[notice]: <../../../授权说明.md>
[readme]: <../../../README.md>
[contrib]: <../../../贡献指南.md>
[changelog]: <../../../变更日志.md>
[changelog-top]: <../../../变更日志.md#L5-L7>
[changelog-l21]: <../../../变更日志.md#L21>
[deploy]: <../../../网页部署说明.md>
[eng]: <../../engineering.md>
[audit]: <../../archive/AUDIT.md>
[manual]: <../../../提示词逐项使用手册.md>
[guide]: <../../../使用指南.md>
[templates]: <../../../配套文档/持久化任务文档模板.md>
[scenes]: <../../../网页源码/场景数据.py>
[generator]: <../../../网页源码/生成网页.py>
[page]: <../../../网页源码/页面模板.html>
[page-footer]: <../../../网页源码/页面模板.html#L1158>
[artifact]: <../../../index.html>
[artifact-footer]: <../../../index.html#L1158>
[pytests]: <../../../tests/test_repo_baseline.py>
[pytests-links]: <../../../tests/test_repo_baseline.py#L228-L265>
[pytests-sec]: <../../../tests/test_repo_baseline.py#L306-L337>
[pytests-user]: <../../../tests/test_repo_baseline.py#L323>
[recordgate]: <../../../tests/test_task_records.py>
[recordgate-re]: <../../../tests/test_task_records.py#L20-L25>
[nodegate]: <../../../tests/verify_web.mjs>
[ci]: <../../../.github/workflows/ci.yml>
[nojekyll]: <../../../.nojekyll>
[gitignore]: <../../../.gitignore>
[editorconfig]: <../../../.editorconfig>
[gitattributes]: <../../../.gitattributes>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
[eb-report]: <../engineering-baseline/REPORT.md>
[t1-task]: <../T-0001-persistence-protocol-upgrade/TASK.md>
[t1-prog]: <../T-0001-persistence-protocol-upgrade/PROGRESS.md>
[t1-r1]: <../T-0001-persistence-protocol-upgrade/REVIEW-001.md>
[t1-r2]: <../T-0001-persistence-protocol-upgrade/REVIEW-002.md>
[t1-rep]: <../T-0001-persistence-protocol-upgrade/REPORT-001.md>
[t2-audit]: <../T-0002-repository-audit/AUDIT-001.md>
[t3-prog]: <../T-0003-engineering-handoff/PROGRESS.md>
[t3-r1]: <../T-0003-engineering-handoff/REVIEW-001.md>
[t3-r2]: <../T-0003-engineering-handoff/REVIEW-002.md>
[t3-cp1]: <../T-0003-engineering-handoff/checkpoints/CHECKPOINT-001.md>
