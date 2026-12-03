# FIXES · T-0010

- 任务 ID：T-0010
- 关联审查：[REVIEW-001.md](REVIEW-001.md)（第 1 轮，独立审查；结论通过，唯一发现 `R-001` 为 P3）
- 独立复审：[REVIEW-002.md](REVIEW-002.md)（第 2 轮，独立复审；`R-001` 结论 `VERIFIED`）
- 审查报告原文 SHA-256：`E18EFBD9FBE1875DEE7437B6B87186850F676F9F8BA88C04EA0091E3051C5A7A`（`REVIEW-001`，未修改）
- 复审报告 SHA-256：`454FEF999F39B653A484F7763FE788376D9FC3EBD6986B44F7CB09E65CF0D2B4`（`REVIEW-002`，未修改）
- 有效需求：[SPEC-001.md](SPEC-001.md)（`APPROVED`）
- 有效计划：[PLAN-001.md](PLAN-001.md)（`APPROVED`）
- 当前有效实施报告：[IMPLEMENTATION-001.md](IMPLEMENTATION-001.md)
- 本轮性质：独立复审后的台账状态同步；不修改业务源码、测试、产物或历史审查/实施报告，不生成新版 `IMPLEMENTATION`。

## 状态总表

| ID | 问题摘要 | 首次发现 | 原严重度 | 核实结论 | 实际优先级 | 状态 |
| --- | --- | --- | --- | --- | --- | --- |
| `R-001` | 实施报告记载的“修复前失败点”与最终测试文件不一致 | `REVIEW-001` 第 1 轮 | P3 | CONFIRMED（已复现；`REVIEW-002` 复审通过） | P3 | `VERIFIED` |

`R-001` 的 `VERIFIED` 结论由独立审查 Agent 在 [REVIEW-002.md](REVIEW-002.md) §3.4 作出；主开发 Agent 仅同步台账状态，不自行判定。原始审查未发现 P0、P1、P2；本轮没有驳回、暂缓或新增缺陷项。

## R-001 · 修复前失败点记载与最终测试不一致

- **首次发现轮次**：`REVIEW-001`（第 1 轮，2026-12-03）。
- **原严重程度**：P3（记录精度，不阻断验收）。
- **核实结论**：`CONFIRMED`。审查指出的位置与真实行为一致。
- **问题证据**：
  - 更正前 [IMPLEMENTATION-001.md](IMPLEMENTATION-001.md) 第 34 行写作：新增回归用例在未修复产物上失败于 `cleared step falls back to scene context: priority notice count 0 !== 1`。
  - 用 `ee5d046:index.html` 与最终 [tests/verify_web.mjs](../../../tests/verify_web.mjs) 在隔离目录复跑：退出码 `1`，首个失败为纯 `assembled()` 回落断言（最终测试文件第 294 行，`assert.ok(inherited.includes('## 本次任务信息\n\n- 补充说明：场景补充\n\n'))`）。
  - 报告所引消息位于 DOM 段第 685 行；由于第 294 行先失败，该 DOM 断言在最终套件中不会被执行。所引消息来自加入纯函数用例之前的中间测试版本（对应 `PROGRESS.md` 的 `W3`）。
- **实际优先级**：P3。只影响审查/审计追溯的可复现性；两个原缺陷的检测能力、候选行为和最终验收证据不受影响。
- **根因**：`W3` 阶段先加入 DOM 回归断言，后来补充纯 `assembled()` 用例时，首个失败点前移；实施报告沿用了旧失败消息，未同步更新。
- **修改位置**：
  - [IMPLEMENTATION-001.md](IMPLEMENTATION-001.md) 第 34 行“问题 1 → 证据”：改为最终可复现的纯 `assembled()` 第 294 行失败点，并注明 DOM 第 685 行为中间版本首失败点。
  - [PROGRESS.md](PROGRESS.md) `W3`：区分“仅含 DOM 用例的中间版本”和“最终回归套件”的失败点。
  - [TASK.md](TASK.md)、[INDEX.md](../INDEX.md)：同步最新独立审查（`REVIEW-002`）与 `R-001` 的 `VERIFIED` 状态。
- **验证证据**：
  - 旧产物（`ee5d046:index.html`）+ 最终测试：退出码 `1`，失败行 `tests/verify_web.mjs:294`，与更正后的报告一致。
  - 当前候选 + 最终测试：`node tests/verify_web.mjs` 通过 207 组真实 `assembled()` 用例及边界/DOM/复制下载一致性，退出码 `0`。
  - 当前候选 + Python 门禁：`python -B -m unittest discover -s tests -v` 通过 34 项，退出码 `0`；`git diff --check` 退出码 `0`。
  - 本轮记录修改前后，业务源码、测试文件与 `index.html` 指纹不变；见复验命令与候选指纹。
- **当前状态**：`VERIFIED`。复审依据 [REVIEW-002.md](REVIEW-002.md) §3.4；由独立审查 Agent 判定，主开发 Agent 仅同步台账，未自行标记。
- **复审结果**：
  - 独立复审确认更正后的报告与最终测试文件一致，旧产物首失败点复现于第 294 行；`REVIEW-001` 的 SHA-256 未变。
  - 复审重跑 Node 207 组、Python 34 项与 `git diff --check` 均通过；7 个业务/测试/产物/用户文档指纹与第 1 轮候选逐字节一致。
  - 复审未发现新的 P0、P1、P2 或 P3；`R-001` 关闭，技术审查循环可结束。用户验收、提交、合并与发布仍未发生。
- **复审依据**：`REVIEW-002` 第 3.4 节“`R-001` 复审结论：`VERIFIED`”；第 4 节确认无业务代码变化、无新测试缺口、记录自洽；第 5 节确认可进入最终验收准备。

## 本轮状态同步

| 文件 | 实际变更 |
| --- | --- |
| `FIXES.md` | 新增 `REVIEW-002` 与报告指纹；`R-001` 状态由 `FIXED_PENDING_REVIEW` 同步为 `VERIFIED`，记录独立复审依据、结果与剩余边界。 |
| [PROGRESS.md](PROGRESS.md) | 新增 `W10` 复审与台账同步记录；`W8` 保持待维护者最终验收。 |
| [TASK.md](TASK.md) | 当前阶段改为技术审查循环结束、待最终验收；最新独立审查指向 `REVIEW-002`；待复审问题标为无；候选状态注明仅记录变化。 |
| [INDEX.md](../INDEX.md) | 默认活动任务摘要与 `T-0010` 行同步为 `REVIEW-002` 通过、`R-001` `VERIFIED`、技术审查循环结束、待最终验收。 |

本轮未修改 `REVIEW-001.md`、`REVIEW-002.md`、`IMPLEMENTATION-001.md`、业务源码、测试、`index.html` 或用户文档。

## 复验命令

```powershell
# 候选全量门禁（工作区根目录）
node tests/verify_web.mjs
python -B -m unittest discover -s tests -v
git diff --check
```

旧产物定向复现（隔离目录，不写工作区）：

```powershell
$tmp = Join-Path $env:TEMP ("t0010-r001-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path (Join-Path $tmp 'tests') -Force | Out-Null
cmd /c "git show ee5d046:index.html > `"$tmp\index.html`""
Copy-Item -LiteralPath 'tests/verify_web.mjs' -Destination (Join-Path $tmp 'tests/verify_web.mjs')
node (Join-Path $tmp 'tests/verify_web.mjs')  # 预期退出码 1，失败行 294
```

## 本轮未验证与边界

- `R-001` 已由 [REVIEW-002.md](REVIEW-002.md) 独立复审关闭为 `VERIFIED`；本轮不再保留待复审项。
- 未改动业务源码、测试、产物、用户文档或历史审查/实施报告；因此不重新生成 `IMPLEMENTATION`，也不重跑与记录无关的浏览器验证（业务/测试/产物指纹与 `REVIEW-001` 候选一致，原 41 项浏览器证据仍对应同一候选）。
- `W3` 所述“仅含 DOM 用例的中间测试版本”未被保存，无法独立重跑该中间版本；最终测试文件的首失败点已独立复现，`REVIEW-002` 已将这一历史细节列为未验证但不阻断。
- 候选仍未提交、未推送、未发布；不同分支/worktree 不自动共享本记录。