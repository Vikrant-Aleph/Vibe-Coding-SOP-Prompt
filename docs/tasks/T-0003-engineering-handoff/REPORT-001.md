# T-0003 · REPORT-001 · 工程基础与可恢复交接

2026-11-26（Asia/Shanghai） · [SPEC-001][spec] / [PLAN-001][plan] · [交付候选][candidate]。

**结论：本地建设达到验收项，第三轮独立复审通过，原地归档。** 集成 `NOT_MERGED`，发布 `NOT_RELEASED`；不表示维护者已完成旧任务的浏览器人工验收，也不授权提交或发布。

## 交付内容

- [AGENTS.md][rules] 成为简明接手入口；[工程文档][eng]集中维护架构、环境、开发门禁、安全、协作和分发边界。[任务协议][handoff]规定编号协调、权威记录、版本生效、八步恢复、跨工作区可读性及验收失效处理。用户入口和贡献文档改为链接权威版本，不重复维护活动任务。
- 只纠正旧制 [PROGRESS][legacy-progress] 与 [FIXES][legacy-fixes] 的实时状态：`R2-001` 已由既有独立复审关闭；`audit-remediation` 仍未归档。保留原路径、历史审查与 T-0001/T-0002 的正式记录。
- [07 模板][prompt]、[配套示例][templates]及 [7 条场景备注][routes]明确区分只读、获准写最低记录、工程实施，不把待批规格写成生效。网页产物已依生成器更新；只有模板 07 正文和该编号的 7 个步骤备注改变，路线顺序、类别、编号、其它模板和网页执行逻辑不变。
- [结构门禁][task-checks]在现有 Python discovery 内运行，从 T-0003 起检查索引与 TASK、当前进度、已标批准的 SPEC/PLAN 及其对应关系；更高未批准版本可存在但不能被选为有效。仅检查结构，不认证批准人或验收行为。[构建器][generator]拒绝任务信息块之外、围栏示例中的虚假块及首尾空白字段等格式错误。[CI][ci]与本地共用命令，checkout 不留存凭据，无发布任务。未增加依赖。
- [部署说明][deployment]不再把整个工作仓库当作默认 Pages 发布源；明确本地候选只准备两件站点文件、部署前另行确定公开权和最终候选，分支推送/合并可能触发部署。未改公开模板 23/24、远程配置或许可证。

## 验收证据

| 需求 / 验收 | 已执行的证据 |
| --- | --- |
| REQ-001 / AC-001 | Windows，Python 3.12.10、Node.js 24.18.0，变更前 13 项 Python 和 Node 基线通过。变更后 `python -B -m unittest discover -s tests -v` 19 项通过、`node tests/verify_web.mjs` 168 组组装及边界/模拟 DOM 通过（42 场景、47 个 DOM ID），分别退出 0。清洁临时副本无 `.git`、无第三方安装，运行 `python -B 网页源码/生成网页.py` 后复跑同一双门禁，全部退出 0；产物字节相等。隔离站点清单只有 `index.html` 与空 `.nojekyll`。本地静态核对 CI 权限、超时、命令、无发布 Job。 |
| REQ-002 / AC-002 | 已登记本任务、有效指针、授权、进度、检查点及候选；检查结构正/反例、引用式相对链接和现有 Markdown 门禁。旧报告和目录未迁移；旧任务未被本任务关闭。第一轮独立审查指出的初始清单可读性与只读落盘边界已修复并纳入复审。 |
| REQ-003 / AC-003 | [TEST-001][drill]覆盖进程中断后恢复、未批准高版本停下、计划错配、保留旧审查的同一问题编号两轮、只重验受影响证据、真实临时 Git worktree 不共享未提交记录及原地归档。退出码和清理限制见演练。独立 Agent 在实际仓库从规则和任务记录接手并绑定候选，[首轮报告][review1]和[问题台账][fixes]保留原编号与处理历程。 |

[第二轮][review2]核实 R-001、R-002、R-004、R-005；[第三轮][review3]在仅结构测试变动的候选上，5 项专项和 10 个独立内存正反例通过，关闭 R-003。三个正式审查版本全部保留，台账五项均已复审验证。

**真实环境失败与边界。** 首次根目录生成因受限进程不能覆盖产物而退出 1；此前差异断言已通过。用户批准一次原命令重跑后，生成和双门禁退出 0，未改 Windows 权限。源改后第二轮产物用干净临时副本重建核验，不重复覆盖同样的根目录字节。模拟审批与归档只说明流程可演练，不是对真实审批人的验证。

## 可交接候选与待办

- 起始 `main` 无 HEAD、77 个未跟踪非忽略文件；[基线清单][baseline]逐文件比较，62 不变、15 修改、无删除。修改范围限根规则和维护文档、CI、旧任务实时台账、新任务索引、07/步骤说明、格式契约及静态产物。新增文件是工程/交接文档、结构测试和本任务记录。原有忽略缓存未改变，无暂存、当前仓库提交、推送、部署或发布。
- 产物 376,266 字节，SHA-256 `DEE0203252DE278D0B940E2F96AA234AF50A8324CF96AFB26A4502DE47C338EE`。无提交情况下以[第三轮逐文件清单][candidate-list]为实现证据，哈希 `588BE3AF80E6EFCCE4BADB18D7EBD538724E3535FDB741EC465994CC8B215F03`。相对第二轮只改变任务结构测试，不改变产物。任务索引和本任务报告等收尾记录不纳入清单。可从此工作区读取，不假定远端或其它 worktree 可见。
- **待维护者决定：**初始 Git 提交、浏览器人工验收（旧 `AC-005`/`AC-008`）、是否启用 Pages 及公开范围、正式许可。未验证 Python 3.10、Linux/远程 Actions、浏览器系统权限与真实项目的 Agent 表现；未升级工具链。T-0002 对通用发布模板候选绑定、网页草稿与可发现性的其余发现仍在[原审计][prior]，不因本任务结束而关闭。生成器按本库受限文本契约检查，不是通用 Markdown 解析器；HTML 注释中仿写完整模板任务块的边界未扩展处理，不影响现有 34 份模板，留待单独治理。

[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[candidate]: <checkpoints/CHECKPOINT-003.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[candidate-list]: <checkpoints/CHECKPOINT-003-candidate.sha256>
[drill]: <TEST-001.md>
[review1]: <REVIEW-001.md>
[review2]: <REVIEW-002.md>
[review3]: <REVIEW-003.md>
[fixes]: <FIXES.md>
[rules]: <../../../AGENTS.md>
[eng]: <../../engineering.md>
[handoff]: <../../task-handoff.md>
[legacy-progress]: <../audit-remediation/PROGRESS.md>
[legacy-fixes]: <../audit-remediation/FIXES.md>
[prompt]: <../../../提示词/01-立项与规划/07-建立项目长期规范与工程基础.md>
[templates]: <../../../配套文档/持久化任务文档模板.md>
[routes]: <../../../网页源码/场景数据.py>
[generator]: <../../../网页源码/生成网页.py>
[task-checks]: <../../../tests/test_task_records.py>
[ci]: <../../../.github/workflows/ci.yml>
[deployment]: <../../../网页部署说明.md>
[prior]: <../T-0002-repository-audit/AUDIT-001.md>
