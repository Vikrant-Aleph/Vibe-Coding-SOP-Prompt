# T-0003 · TEST-001 · 隔离交接演练

- 适用：[SPEC-001.md][spec] / [PLAN-001.md][plan]，对应 `W-004 → AC-003`。本记录是独立演练证据，不是正式验收报告。
- 结论：六项演练断言全部通过。首轮驱动在演练结束后清理临时目录时退出 `1`；核实原因与路径后，补清理退出 `0`，目录已不存在。
- 环境：2026-11-26（Asia/Shanghai），Windows NT `10.0.26300.0`，PowerShell `5.1.26100.9818`，`python --version` → `3.12.10`（退出 `0`），`git --version` → `2.51.1.windows.1`（退出 `0`）。
- 范围：按 [AGENTS.md][agents] 和 [交接协议][handoff] 演练。真实仓库只读核对 [TASK.md][task]、[SPEC-001.md][spec]、[PLAN-001.md][plan]、[PROGRESS.md][progress] 及规则和[结构测试源码][checks]；未运行真实仓库的 Git 命令，未操作其 index、refs 或正式任务索引。真实仓库唯一写入是本报告。

## 命令和观测

在系统临时目录下新建 `t0003-drill-53d28f113dd94fc78ca01a991fe18d75`（下文记作 `R`），内容完全合成：任务 `T-9003`，入口 `docs/tasks/T-9003-isolation/TASK.md`。`R/primary` 和 `R/review-tree` 是同一临时仓库的两个 Git worktree。驱动和清理脚本都通过 PowerShell 调用 `python -I -B -`，仅驱动在 `R` 内生成 `fixture.py`。以下命令中的 `R` 代指该次专用目录，`F` 代指 `R/fixture.py`；除标明 `review-tree` 的命令外，子命令均从 `primary` 运行。

| 场景 | 实际子命令与退出码 | 观测 |
| --- | --- | --- |
| 初始化 | `python -I -B F init` → `0`；`git init -b main --template=R/empty-template` → `0`；`git add -- docs payload-a.txt payload-b.txt` → `0`；`git -c "user.name=Synthetic Drill" -c user.email=drill@example.invalid -c commit.gpgsign=false commit -m "synthetic baseline"` → `0`；`git worktree add -b synthetic-review R/review-tree HEAD` → `0`；`git worktree list --porcelain` → `0` | 两个工作区分别在 `main` 和 `synthetic-review`，同一初始 HEAD `e293577f56f2846d57726a0796fa211b01d42372`。Git 子进程清除了继承的 `GIT_*` 环境变量，禁用了系统/全局配置和所有传输协议，并使用空模板。未配置远端，未联网、发布或接触生产。 |
| 1. 中断后从磁盘恢复 | `python -I -B F interrupt` → `75`；`python -I -B F resume` → `0` | 进程 `28316` 写完并关闭 `CHECKPOINT-001.md` 及 `PROGRESS.md` 后，按设计执行 `os._exit(75)`。新进程 `13512` 从磁盘核对任务 ID、有效 `SPEC-001.md`/`PLAN-001.md`、候选哈希和合成授权占位，写 `RECOVERY.md` 和下一步 `validate`，之后才执行检查。中断阶段日志最终仍只有一条，未重跑该阶段。 |
| 2. 高版本不自动生效，错配停下 | `python -I -B F validate` 三个故障注入分别 → `41`、`42`、`43`；恢复指针和关联后同一命令 → `0` | `SPEC-002.md`/`PLAN-002.md` 已存在，但正常恢复仍用 `001`。强指未批准的 `SPEC-002.md` → `STOP SPEC-002.md not APPROVED`；强指 `PLAN-002.md` → `STOP PLAN-002.md not APPROVED`；保留已批准的 `PLAN-001.md` 但把关联改为 `SPEC-002.md` → `STOP PLAN-001.md links SPEC-002.md not SPEC-001.md`。三次都在检查前停止：进度、恢复快照、阶段/检查日志、旧报告路径及两份载荷在负例前后逐字节一致（原先不存在的路径仍不存在）。 |
| 3. 同一问题两轮审查 | `python -I -B F review1`、`python -I -B F fix`、`python -I -B F review2` 各 → `0`（轮次二在重验之后） | 第 1 轮 `REVIEW-001.md` 记录 `R-001: OPEN`；模拟实施者只将 `FIXES.md` 标为 `R-001: 待复审`；第 2 轮验证修复后另写 `REVIEW-002.md`，沿用 `R-001`，将当前状态更新为 `VERIFIED`。旧审查逐字节保留。 |
| 4. 候选变更只重验影响范围 | `python -I -B F check W-001`、`python -I -B F check W-002` 在初验分别 → `1`、`0`；`python -I -B F revalidate` → `0`，只调用 `python -I -B F check W-001` → `0` | `W-001/AC-001` 的 `payload-a.txt` 由 `draft-a\n` 改为 `fixed-a\n`；`W-002/AC-002` 的 `payload-b.txt` 保持 `good-b\n`（`\n` 表示换行）。初验的 `1` 是预置缺陷，驱动认定命中预期。实际检查日志顺序为 `W-001:1`、`W-002:0`、`W-001:0`，没有第二次 `W-002`。`REPORT-002.md` 关联新候选，引用 `REPORT-001.md` 中不受影响的通过证据；旧报告内容不变。 |
| 5. 真实 Git worktree 可见性 | 中断后、恢复前，在两个工作区分别执行 `git status --short` → `0`；在 `review-tree` 执行 `git show HEAD:docs/tasks/T-9003-isolation/CHECKPOINT-001.md` → `128`、`git show HEAD:docs/tasks/T-9003-isolation/PROGRESS.md` → `0` | `primary` 显示 ` M …/PROGRESS.md`、`?? …/CHECKPOINT-001.md`、`?? …/events.log`；`review-tree` 状态输出为空。同一相对路径的磁盘断言也证实：主工作区有检查点，审查工作区没有；后者的进度仍为 `phase=before-stage`，不是主工作区的 `phase=interrupted-after-checkpoint`。 |
| 6. 原地归档 | `python -I -B F archive` → `0` | 临时入口 `IN_PROGRESS → ACCEPTED`（占位）`→ DONE`，临时索引摘要变为 `DONE`。归档前后目录的解析路径、设备和文件标识一致，入口/索引除生命周期外逐字节一致；任务 ID `T-9003`、入口路径、`NOT_MERGED` 和 `NOT_RELEASED` 均未变。 |

临时候选指纹按 `payload-a.txt`、`payload-b.txt` 顺序，将每个文件的 `UTF-8 文件名 + NUL + 文件字节 + NUL` 连接后求 SHA-256，同时保存单文件 SHA-256 用于识别变化。两次指纹分别是 `ab35fe08067f817911ba9f58cc1af2d72097a7e70115b10911d9cc6b7b946c6b` 和 `5c083997b51872c1adecd20a5cefa93cbc9f7d56e8cdcc111ec93196ee935b36`。归档后驱动再次逐字节比对历史，输出 `DRILL PASS`：

| 保留证据（合成文件） | SHA-256 |
| --- | --- |
| `CHECKPOINT-001.md`、`RECOVERY.md`（此演练复制同一快照） | `68f1b28ae1ec42bae8567e01e973dcb8f12587563222a9587b4266e60943f71b` |
| `REVIEW-001.md` | `359594ec6a49e606d538d82488b8f75978a15f0709f558ba92327478fc9cf845` |
| `REPORT-001.md` | `badb251e67506113628a56ab872820f092be9a3a0b85ad2ace34ec1eb2d2b4a2` |

## 最小复现步骤

1. 在系统临时目录新建一个不存在的 `t0003-drill-<uuid>`，先解析并核对它不是项目目录，也不是其祖先。创建 `primary` 和空的 `empty-template`，不要从真实仓库复制记录。在 `primary` 内建上述合成入口和索引：入口指向状态为 `APPROVED` 的 `SPEC-001.md` 和 `PLAN-001.md`，计划关联 `SPEC-001.md`；另写 `PENDING_APPROVAL` 的 `SPEC-002.md` 和 `DRAFT` 的 `PLAN-002.md`。进度初始写 `phase=before-stage`，两份载荷用表中初始值。为 Git 子进程移除继承的 `GIT_*`，并设 `GIT_CONFIG_NOSYSTEM=1`、`GIT_CONFIG_GLOBAL=R/absent-gitconfig`（不存在的文件）、`GIT_ALLOW_PROTOCOL` 为空值、`GIT_TERMINAL_PROMPT=0`。用表中 Git 命令提交合成基线并创建第二工作区。
2. 只在 `primary` 写检查点、进度、一次性阶段日志：检查点至少含 ID、两个有效版本、载荷哈希、占位授权和下一步。关掉写入进程（可在 Python 关闭文件后调用 `os._exit(75)`）。在 `review-tree` 执行表中 `status`/`show` 并比对两个工作区相对路径。再启动新的进程，只从 `primary` 的磁盘记录复核有效版本和候选，先写恢复记录，再检查载荷。依次注入三种版本错误，每次恢复原文件，确认未新增检查日志或变动进度与载荷。
3. 把两份载荷各自绑定一项 `W/AC`，以是否等于预期字节串为检查。保存初验报告和 `R-001` 的第 1 轮记录，再改 `payload-a.txt`、标待复审。用单文件哈希确定只重验前者，另写报告与第 2 轮记录。核对状态变为 `VERIFIED`、旧审查和报告 SHA-256 不变。最后只改合成入口和索引的生命周期，检查原 ID 和原路径仍有效。
4. 清理前重新解析临时路径，校验与这次创建的绝对路径完全一致、父目录是预期系统临时根、其内无符号链接或重解析点，再删除该目录。实测第一次 `shutil.rmtree(R)` 遇临时 `.git/objects` 的 `[WinError 5]`，驱动退出 `1`。单独补清理时重新完成路径校验，确认报错文件属性为 `0x21`（含只读位）；只对该临时 `.git/objects` 下因只读而无法 `unlink` 的普通文件清除只读位并重试。补清理处理了 14 个对象，退出 `0`，并断言目录不存在。

## 剩余限制

- **实测**：进程退出和另进程读盘、哈希和副作用断言、命令退出码、Git worktree 文件可见性、路径和历史保留。两工作区的未提交文件不会自动共享；这不等于操作系统访问隔离，若拥有原工作区路径和读取权限，仍可直接读它。
- **模拟**：版本审批、问题审查者/实施者角色、`W/AC` 检查内容和归档验收。中断发生在记录关闭之后，不覆盖写入过程中断电或文件损坏。未验证真实审批身份、协作权限、生产数据、发布或项目整体验收，也未运行项目门禁；[结构测试][checks]仅用于参考。临时数据已清理，按上面的步骤可以重建，不应依赖本次临时路径或提交。

[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[checks]: <../../../tests/test_task_records.py>
[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[progress]: <PROGRESS.md>
