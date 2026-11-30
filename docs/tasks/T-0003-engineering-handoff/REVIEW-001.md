# T-0003 · REVIEW-001 · 独立审查

审查轮次：001 · 审查者：未参与实施的 Agent · 2026-11-26（Asia/Shanghai）。

**结论：首轮本地独立审查未通过。** 候选与检查点一致，Python、Node 离线门禁均通过；但结构门禁对正常版本写法误拦，对缺失或出错的恢复指针误放。初始文件范围在接手时不能仅凭工作区恢复，后来补入清单，已核对范围。请保留 `IN_REVIEW`，用新候选复审，不据本报告标记 `ACCEPTED` 或 `DONE`。

## 接手与候选

先读[项目规则][agents]和[交接协议][handoff]，核对真实 Git 和[索引][index]，再按顺序读[任务入口][task]、[有效需求][spec]、[实时进度][progress]、[有效计划][plan]、[检查点][checkpoint]与[隔离演练][drill]，最后核对实际文件、范围与验证结果。索引和入口均为 `IN_REVIEW` / `NOT_MERGED` / `NOT_RELEASED`；未录入待确认版本。[SPEC-001.md][spec]、[PLAN-001.md][plan] 都标为 `APPROVED`，计划关联该需求。这是落盘的批准记录，不是对批准人身份的独立鉴定，也不扩大本轮权限。本轮只读源码、复跑适用离线检查，唯一写入是本报告；用本报告记录恢复现场和下一步，不改实时台账。

- 实际工作区 `<workspace-root>`，`main`，唯一 worktree。`git rev-parse --verify --quiet HEAD` 退出 `1`；`git ls-files --stage` 退出 `0`、输出为空。开始时有 86 个未跟踪、非忽略文件，另有 1 个忽略的 Python 字节码缓存。真实 Git 只查询，关闭 optional locks；无 HEAD，不能以空 `git diff` 判断变更归属。
- [网页产物][artifact] 376,266 字节，SHA-256 `DEE0203252DE278D0B940E2F96AA234AF50A8324CF96AFB26A4502DE47C338EE`。按 `git -c core.quotepath=false ls-files --others --exclude-standard` 枚举，排除任务索引与本任务目录后有 79 个文件。用 PowerShell `Sort-Object -CaseSensitive` 本地排序，在内存编码为 UTF-8 无 BOM，每行 `大写 SHA-256 + 两个空格 + Git 相对路径`，CRLF（含末行）。摘要 `F8294A8C4AF46AA377CEE3B26AF608567699407A4D79CDDFCD68FC23F5E6F0ED`，与检查点相符，未依赖检查点引用的会话临时文件。Git 自带路径顺序不产生同一摘要；该序列化与排序规则应写入检查点。
- 79 文件摘要不涵盖索引和任务记录。独立绑定本轮作为依据的文件：

  | 文件 | 审查入口读盘时的 SHA-256 |
  | --- | --- |
  | [索引][index] | `5AF4D5C00C256D7B82F485714769C26AC11CF4D6DB2336204DFFC7CAC37FE124` |
  | [任务入口][task] | `1617D0969ABE3EC1280E4FC25D023F49EBEDFB8E00E0A8DB1DAA1B722516F243` |
  | [有效需求][spec] | `62F30448A5CF3AC20CA123E001E2678C14A592EC5681B666BFCFBF89E2BA42B2` |
  | [有效计划][plan] | `7A53CE02CCF9CD05847DC05627B885DB97ABC64CEFD892E90D3ECCA61A12983C` |
  | [进度][progress] | `CBFBBF6CFAAC5ABF68BF207C47516B8F33334D0F587A1A00A42D92883CB4CE0F` |
  | [演练][drill] | `FBFB20779BF50D3C8EB17760DDBD17E9A2FEB112318C2275E02A988197B5A201` |
  | [检查点][checkpoint] | `CEE16B78DD4DEE2E4CF1993703381397515E094534040CA1F39B0B0379AA8584` |

### 相对起初未提交文件

开始审查时工作区无初始逐文件清单，[进度][progress]仅记临时清单名和摘要。不能据此确认原文件是否另有修改。发现问题后，实施方在本任务中补入[初始清单][baseline]，没有改动上述 79 文件候选。审查者从工作区读取该清单，核对 77 条无重复路径；LF 文件 SHA-256 `BB2CE9F4CF75A77F4AA5DD9814B8F13438CEA7D1A5A25A5F113D4A5132466917`。仅在内存改为原始 CRLF 表达，SHA-256 `97F363916A905B9EB29CC5B7F7617A65A82BCF132491DC3704CC58D06B1C6500`，与审查开始前的进度记录完全匹配。

- 初始 77 → 接手时 86：**62 字节不变、15 修改、9 新增、0 删除**。随后增加本报告和补充清单，共 88 个文件；后两者都不计入最初候选。初始网页产物 SHA-256 为 `BA415B1E0F19C3DD609AA83559AD19E2C056CF2C2939CCC29CED8CA6DA32EA87`。
- 15 处修改： [CI][ci]、[项目规则][agents]、[旧制实时修复台账][legacy-fixes]、[旧制实时进度][legacy-progress]、[任务索引][index]、[网页产物][artifact]、[首页][readme]、[Python 基线测试][pygate]、[变更日志][changelog]、[贡献指南][contrib]、[配套模板][templates]、[提示词 07][p07]、[部署说明][deploy]、[场景数据][scenes]、[生成器][generator]。
- 最初 9 处新增：[工程文档][engineering]、[交接协议][handoff]、[任务结构测试][recordgate]，以及本任务的[入口][task]、[需求][spec]、[方案][plan]、[进度][progress]、[演练][drill]、[检查点][checkpoint]。未见历史目录迁移；已归档任务、旧历史审查、[页面模板][page]、[手册][manual]、[Node 测试][nodegate]、[发布准备模板][p23]、[正式发布模板][p24]及[授权说明][license]字节未变。哈希证明字节差异，不证明每次编辑的执行者或授权来源；初始文件旧字节未作为差异包保留，不能逐行重放历史修改。

## 独立验证与验收边界

| 命令 | 环境 | 实际结果 |
| --- | --- | --- |
| `python -B -m unittest discover -s tests -v` | Windows / Python 3.12.10 | 退出 `0`，19 项通过；包括内存构建与磁盘产物比对、临时目标写盘、模板与任务结构。 |
| `node tests/verify_web.mjs` | Windows / Node.js v24.18.0 | 退出 `0`；168 组实际组装用例、边界与模拟 DOM/无障碍检查；42 场景、47 个 DOM ID。 |
| `python -B -`（`runpy` 调用检查函数，变体仅在内存） | Windows / Python 3.12.10 | 驱动退出 `0`；捕获各反例的通过或失败，见下文。 |

真实 Git 为 2.51.1.windows.1，PowerShell 为 5.1.26100.9818。未执行覆盖产物的构建命令、真实 Git 写入、远端检查或发布、真实浏览器与系统权限验收；未代替维护者验收。[隔离演练][drill]说明了合成授权、角色模拟、首次清理失败及补清理，记录不冒充真实批准、用户或远端验收。本轮核实了记录的范围与现有实现，并另做只读磁盘接手与内存反例；未重跑那个已清理的合成 Git 驱动，不能独立确认其中每条历史输出。

| 验收项 | 独立判断 |
| --- | --- |
| `AC-001` / `W-001` | 当前产物与标准库构建逐字节相符，双门禁通过；[CI][ci]仅配置只读权限、非持久 checkout 凭据和相同验证命令，不是线上验证成功。以补充清单限定修改范围。 |
| `AC-002` / `W-002` | 稳定路径与旧制兼容有实证：[旧制进度][legacy-progress]与[修复台账][legacy-fixes]不再把确认关闭项当待办，仍等待真实浏览器和提交授权。[07][p07]及[场景源][scenes]中的七条 07 路线都限定先有本地记录写入授权；无授权只盘点规划。仓库恢复第 8 步尚需补齐只读情形（R-004）。 |
| `AC-003` / `W-003`–`W-004` | 当前候选、有效版本和演练记录可读；自动化并未声称可认证批准人或实际验收，但连部分可判定的结构也有误判（R-002、R-003、R-005）。当前 34 模板均通过，不能用该正例代替负例。初始证据缺口见 R-001。 |

**发布边界：** [工程文档][engineering]、[部署说明][deploy]已区分本地网页、公开仓库及 Pages 内容暴露，要求按允许清单隔离站点，核对产物 SHA-256，并将可能触发部署的分支操作纳入单独授权。[T-0002 发布风险记录][prior-audit]作为历史证据，非当前授权。模板 [23][p23]、[24][p24]的通用最终产物批准绑定问题未纳入本轮，不凭本地门禁认定对外发布就绪。

## 首轮发现与验证方向

### R-001 · P1 · 起始范围在只读接手时不可恢复（已补证，待复审记录）

**证据：** [初轮进度][progress]和[检查点][checkpoint]只给会话临时清单名及摘要；同工作区接手者可重算当前 79 文件指纹，但当时无法核对初始 77 个文件的逐路径差异。补入[清单][baseline]后，两种行尾表示的摘要及逐文件范围已核对；这不是初轮已可读的证据。

**验证方向：** 让工作区内的权威入口能找到初始清单，并写明算法、排序、行尾、排除范围与记录绑定方式。另起只读接手，在不访问任何原会话临时目录的条件下，从同一工作区重算两个摘要并追溯增、改、删。清单不含环境秘密、真实数据或批准信息；不要求提交或复制到别的 worktree。

### R-002 · P1 · 有效版本指针误拦文档允许的写法

**证据：** [交接协议最小格式][handoff-format]只要求本任务真实版本文件名；[07 的入口示例][p07-pointer]直接使用裸文件名。[结构检查][record-version]对有效 `SPEC`/`PLAN` 却要求 Markdown link 或 `无`；在其他文件、审批状态和关联不变时，将本任务 `当前有效需求` 的链接改为 `SPEC-001.md`，`check_task()` 失败 `needs a version link or 无`。目标不变、仅将显示标签改为「已批准需求」也被拒。使用正常裸指针会使离线门禁失败；把门禁当作接手前提也会误停。

**验证方向：** 对文档支持的裸文件名、精确本地目标及无有效版本建立正例；如支持可读链接标签，明确明示版本名却与目标不符仍为错误。保留未批准版本、跨任务路径、重指高版本及计划关联错配的负例；不把链接表现与真实批准混为一谈。

### R-003 · P2 · 门禁误放断开的进度关联及隐藏的结构状态

**证据：** [交接协议最小格式][handoff-format]要求入口关联进度；[检查实现][record-task]只查同目录进度文件存在。内存中删除 `当前进度` 字段，或把其引用改到规格文件，仍 `PASS`。另将规格中的唯一 `APPROVED` 行移入 HTML 注释，仍 `PASS`；[Markdown 预处理][record-body]只剥离少数围栏形式，把示例/注释里的字段当正文。将任务状态后缀写成两个互斥值 `` `IN_REVIEW` DONE `` 也通过。上述是可判定的结构错误，不是要求脚本鉴定审批真伪。

**验证方向：** 校验唯一进度关联与固定本地目标一致；把注释、正常围栏示例排除在权威字段外，防止隐藏 `APPROVED` 登记生效；状态接受明确的注释写法，但拒绝并列冲突状态。正反例覆盖已有历史格式与真实仓库；不扩张成通用 Markdown 或权限验证器。

### R-004 · P2 · 恢复第 8 步未明确处理只读授权

**证据：** [项目规则授权条款][agents-auth]与[建档规则][handoff-auth]禁止无授权写任务记录，这一点正确；[项目恢复入口][agents-recovery]仍要求「落盘恢复结果后才继续」，[第 8 步][handoff-step]直接指定进度记录。对只允许回复或唯一允许新增独立报告的接手任务，这两处没说明用哪个渠道记录恢复结果；照字面可能错误更新进度，或阻断可安全继续的只读检查。未观察到这类未授权写入。

**验证方向：** 分别演练纯只读盘点、只可写独立审查、可更新常规进度三种路径。没有记录写入授权时只在回复中说明候选、阻塞及申请；有明确报告授权时仅写指定报告；只有已授权进度写入才更新进度。三者都不得用恢复记录扩张实施或发布权限。

### R-005 · P2 · 提示词字段门禁把 Markdown 示例当真字段

**证据：** [生成器][generator-validator]用全文件行正则计数。真实顶层任务信息块外再追加字段会被正确拦截，但将唯一 `## 本次任务信息` 及字段放进 `` ```markdown `` 围栏，内存调用 `validate_prompt_text(2, ...)` 仍生成输入项；`项目` 与 `项目 `（尾部空格）也以两个标签通过。[前端组装][page-assemble]会按原始文本回填，结果可能仍在示例代码内或显示两个难以区分的标签。这不符合[项目字段契约][agents-fields]，当前 34 模板并未出现该反例。

**验证方向：** 只把 Markdown 正文中不在代码块内的指定二级标题承认为任务信息块；检查字段名的首尾空白和等价重名。正反例覆盖真实块、仅围栏里的伪块、正常块外字段和重复标签；保持现有 34 模板与网页装配用例通过。若调整构建输入或逻辑，由实施方按授权验证新产物，不能把本轮旧证据复用于新候选。

[agents]: <../../../AGENTS.md>
[agents-auth]: <../../../AGENTS.md#L14>
[agents-recovery]: <../../../AGENTS.md#L16>
[agents-fields]: <../../../AGENTS.md#L8>
[handoff]: <../../task-handoff.md>
[handoff-auth]: <../../task-handoff.md#L5-L9>
[handoff-format]: <../../task-handoff.md#L21-L25>
[handoff-step]: <../../task-handoff.md#L27-L36>
[index]: <../INDEX.md>
[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[drill]: <TEST-001.md>
[checkpoint]: <checkpoints/CHECKPOINT-001.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[engineering]: <../../engineering.md>
[legacy-fixes]: <../audit-remediation/FIXES.md>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
[prior-audit]: <../T-0002-repository-audit/AUDIT-001.md#L77-L97>
[ci]: <../../../.github/workflows/ci.yml>
[artifact]: <../../../index.html>
[readme]: <../../../README.md>
[pygate]: <../../../tests/test_repo_baseline.py>
[nodegate]: <../../../tests/verify_web.mjs>
[recordgate]: <../../../tests/test_task_records.py>
[record-task]: <../../../tests/test_task_records.py#L98-L123>
[record-version]: <../../../tests/test_task_records.py#L81-L96>
[record-body]: <../../../tests/test_task_records.py#L26-L28>
[changelog]: <../../../变更日志.md>
[contrib]: <../../../贡献指南.md>
[templates]: <../../../配套文档/持久化任务文档模板.md>
[p07]: <../../../提示词/01-立项与规划/07-建立项目长期规范与工程基础.md>
[p07-pointer]: <../../../提示词/01-立项与规划/07-建立项目长期规范与工程基础.md#L173-L197>
[p23]: <../../../提示词/04-代码集成与发布/23-发布前检查与发布计划.md>
[p24]: <../../../提示词/04-代码集成与发布/24-正式发布与授权执行.md>
[deploy]: <../../../网页部署说明.md>
[license]: <../../../授权说明.md>
[scenes]: <../../../网页源码/场景数据.py>
[generator]: <../../../网页源码/生成网页.py>
[generator-validator]: <../../../网页源码/生成网页.py#L52-L70>
[page]: <../../../网页源码/页面模板.html>
[page-assemble]: <../../../网页源码/页面模板.html#L1472-L1508>
[manual]: <../../../提示词逐项使用手册.md>
