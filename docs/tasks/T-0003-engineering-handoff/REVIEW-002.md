# T-0003 · REVIEW-002 · 独立复审

2026-11-26（Asia/Shanghai）· 未参与修复的独立审查 Agent · 复审 [REVIEW-001][first-review] 的 R-001～R-005。

**第二候选复审未通过。** R-001、R-002、R-004、R-005 的原反例已解除。R-003 的进度指针和 HTML 注释用例已修，但合法缩进围栏中的假批准、互斥状态后缀仍被放行。两套离线门禁均通过，现有门禁未覆盖这些反例；保持 `IN_REVIEW`，不据此归档。

## 接手与候选

按[根规则][agents]、[交接协议][handoff]、真实 Git、[任务索引][index]和[任务入口][task]接手；复核 [SPEC-001][spec]，再读[进度][progress]、[PLAN-001][plan]，按入口找到[第二检查点][check2]、[问题台账][fixes]与[首轮报告][first-review]。有效需求和计划仍获批准，计划与需求对应，内容哈希与首轮相同，[隔离演练][drill]及首轮报告原样保留。进度与任务入口中的必要引用已重读并确认可访问。本轮仅获准写本复审，不改源文件、问题台账或生命周期记录。

- `<workspace-root>` / `main`，唯一 worktree，`git rev-parse --verify --quiet HEAD` 退出 `1`，`git ls-files --stage` 退出 `0` 且输出为空；只使用关闭 optional locks 的 Git 查询。当前 `IN_REVIEW` / `NOT_MERGED` / `NOT_RELEASED`。
- 以[初始清单][base]核对 77 个原文件：62 字节不变、15 修改、0 删除。该清单在工作区的 LF SHA-256 为 `BB2CE9F4CF75A77F4AA5DD9814B8F13438CEA7D1A5A25A5F113D4A5132466917`，内存还原 CRLF 后为 `97F363916A905B9EB29CC5B7F7617A65A82BCF132491DC3704CC58D06B1C6500`。同法核对[第一轮清单][manifest1]的 79 文件及首轮 CRLF 指纹 `F8294A8C4AF46AA377CEE3B26AF608567699407A4D79CDDFCD68FC23F5E6F0ED`，均不依赖原临时目录。
- 从实际磁盘独立重算 [第二轮 79 文件清单][manifest2]：按 Git 列出非忽略未跟踪文件，排除索引和本任务目录，用 PowerShell `Sort-Object -CaseSensitive` 排序，逐行 `大写 SHA-256 + 两空格 + Git 相对路径`，UTF-8 无 BOM / LF（含末行）。摘要 `06B4DCA35043E0F2669A54EEC1D2F7D97DC8EF6060D86F07FC24F16612E5B2CD`，与检查点相符。相比首轮，无文件新增或删除，仅五个文件变动：[根规则][agents]、[交接协议][handoff]、[生成器][generator]、[Python 基线测试][pygate]、[任务结构测试][structgate]。本任务的实时记录、检查点和审查文档不计入 79 文件范围。
- [网页产物][artifact]仍为 376,266 字节，SHA-256 `DEE0203252DE278D0B940E2F96AA234AF50A8324CF96AFB26A4502DE47C338EE`。Python 检查实测该轮生成器内存构建与磁盘字节一致，另向临时文件测试构建写盘；未覆盖网页产物，保持此前同字节产物即可。

## 独立验证

| 检查 | 环境与结果 |
| --- | --- |
| `python -B -m unittest discover -s tests -v` | Windows / Python 3.12.10；退出 `0`，19 项通过。 |
| `node tests/verify_web.mjs` | Windows / Node v24.18.0；退出 `0`，168 组和边界检查、42 场景、47 DOM ID 通过。 |
| `python -B -` 运行独立正反例 | 通过 `runpy` 调用实际检查，文件变体只在内存。驱动退出 `0`，结果详见下表。 |

Git 2.51.1.windows.1 / PowerShell 5.1.26100.9818。未重跑已记录的合成 Git 演练，也未执行真实 Git 写入、远程 CI、部署、浏览器或系统权限体验验收。以上结论只适用于本候选的本地验证，不代替维护者验收和发布授权。

## 按原编号复审

| ID | 结论 | 独立证据 |
| --- | --- | --- |
| R-001 · P1 | VERIFIED | 从[进度][progress]和[检查点][check2]能够找到基线、两轮清单及算法。独立重算三份清单及原始 CRLF 指纹，核对范围，未读取原临时文件。 |
| R-002 · P1 | VERIFIED | 同一 [任务检查][structgate]接受裸 `SPEC-001.md` / `PLAN-001.md` 与通用标签链接；仍拒绝明示版本名与目标冲突、指向任务目录之外、未批准的规格，以及计划关联不匹配。 |
| R-003 · P2 | **未通过（部分修复）** | 删除 `当前进度`、将其错指向规格，或将唯一 `APPROVED` 放到 HTML 注释/无缩进围栏内，均已拒绝。但是合法的两空格围栏和矛盾状态尾缀仍误判，见下文。 |
| R-004 · P2 | VERIFIED | [根规则][agents]与[交接协议][handoff]第 8 步区分三种路径：纯只读只回复，获准写审查才写指定报告，获准更新进度才写进度。不再以持久化为无授权写入的理由。文档推演覆盖三种情形，本轮实际沿第二种路径接手。 |
| R-005 · P2 | VERIFIED（原发现范围） | [生成器][generator]内存复现：真实任务块通过；反引号围栏伪块、两空格缩进的波浪线围栏伪块、普通块外字段、尾空格等价重名全部拒绝。34 模板与已有产物字节一致。此结论不声称字段门禁是完整的 Markdown 解析器。 |

### R-003 剩余反例与复验方向

在 [结构检查][structgate] 的 `check_task()` 上，使用内存复制的真实任务入口、规格和索引行，每次单点变更：

1. 以合法的两空格缩进 Markdown 围栏（开闭各三个反引号，开启行指定 `md`）包住规格中唯一的 `- 状态：APPROVED`，未留下正文批准字段，门禁仍接受。反过来，入口保留真实状态，另在同样的围栏中写一条 `- 生命周期状态：PLANNING` 示例，门禁却报检测到两个字段。
2. 将真实任务入口的生命周期写成 `` `IN_REVIEW` DONE ``，索引仍为 `IN_REVIEW`，门禁放行。状态取值检查丢弃了第一个标记后的内容。

下一候选保留 R-003 原号；让结构门禁排除合法围栏示例并要求状态字段只有一个确定值，保留已记录的括注等合法写法。至少复跑上述三个反例、正常文档的正例以及原先已修正的进度错指与 HTML 注释反例。结构检查仍不承担审批身份验证。

[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[index]: <../INDEX.md>
[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
[drill]: <TEST-001.md>
[fixes]: <FIXES.md>
[first-review]: <REVIEW-001.md>
[check2]: <checkpoints/CHECKPOINT-002.md>
[base]: <checkpoints/BASELINE-001.sha256>
[manifest1]: <checkpoints/CHECKPOINT-001-candidate.sha256>
[manifest2]: <checkpoints/CHECKPOINT-002-candidate.sha256>
[generator]: <../../../网页源码/生成网页.py>
[pygate]: <../../../tests/test_repo_baseline.py>
[structgate]: <../../../tests/test_task_records.py>
[artifact]: <../../../index.html>
