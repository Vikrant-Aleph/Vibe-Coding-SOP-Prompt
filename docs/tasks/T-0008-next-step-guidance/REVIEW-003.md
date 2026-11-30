# T-0008 · REVIEW-003 · 复审修复与审查循环终止判断（第 3 轮独立审查）

- 任务 ID：T-0008
- 审查轮次：第 3 轮（复审 `FIXES.md` 中的待复审项；只读，不修改业务实现）
- 复审对象：候选 004（未提交工作区 48 个文件，[CANDIDATE-004.sha256](<checkpoints/CANDIDATE-004.sha256>)，基于候选 003）；关联有效实施报告 [IMPLEMENTATION-003.md](<IMPLEMENTATION-003.md>) 与局部修复台账 [FIXES.md](<FIXES.md>)；有效需求/计划仍为 [SPEC-002.md](<SPEC-002.md>)/[PLAN-002.md](<PLAN-002.md>)
- 前轮审查：[REVIEW-002.md](<REVIEW-002.md>)（第 2 轮，候选 003，有条件通过）
- 审查时间：2026-12-01（Asia/Shanghai）
- 审查者：独立审查 Agent（本会话）；未修改业务源码、历史审查/实施报告；仅更新台账复审状态与本轮审查报告
- **结论：复审层面通过（`R-001` 已验证修复、`R-002` 确认误报、无新增阻断问题）；任务层面维持「有条件通过」**，因为 C-1/C-2 的必要人工与真实 Agent 验收仍未完成（见 §7）。审查问题循环可以结束，最终验收尚未达到。

## 1. 审查范围与方法

先读取 `AGENTS.md`、[任务索引](<../INDEX.md>)、[TASK.md](<TASK.md>)、`SPEC-002`/`PLAN-002`、[DECISIONS.md](<DECISIONS.md>)（新增 D-005）、`IMPLEMENTATION-003`、`REVIEW-001`/`REVIEW-002`、`FIXES.md` 与 `PROGRESS.md`，再核对真实 Git 状态与候选差异。确认：

- 有效版本链未变：`SPEC-002`/`PLAN-002`（APPROVED）+ `IMPLEMENTATION-003`（候选 003 全库同步）；候选 004 是同一任务内的局部修复，没有新 `SPEC`/`PLAN`/`IMPLEMENTATION` 编号，`TASK.md` 与 D-005 已说明原因。
- 候选 004 只改动 3 个文件：`提示词/03-体验测试与审查验收/17-实施者自检与交付报告.md`、`tests/test_repo_baseline.py`、`index.html`；与 `FIXES.md` 的“局部修复 + 重建产物”定位一致（台账措辞问题见 `R-003`）。
- 仓库无 HEAD（`git rev-parse --verify HEAD` 退出 `128`），工作区 161 个未跟踪文件；候选仍以路径 + SHA-256 清单 + 增量补丁识别。
- `REVIEW-002` 的 `R-002` 经本轮核对是审查者误读，本报告 §4 如实更正，不修改历史报告。

## 2. 候选与基线状态

| 项目 | 实际结果 |
| --- | --- |
| 候选 004 清单 | 48 项，逐项复核 **0 不符、0 缺失** |
| 基线对照 | 139 项起始路径中 **49 项变化**（48 候选 + 共享索引）、**90 项不变**、0 缺失 |
| 003 → 004 | 48 项中仅 **3 项**变化：`17-实施者自检与交付报告.md`、`tests/test_repo_baseline.py`、`index.html`；无新增/丢弃 |
| 增量差异 | `SOURCE-DIFF-004.patch` 3,429 字节，仅 2 个源文件头（17 与测试文件）；`git apply --check --reverse` 退出 `0`，未实际回退 |
| 产物 | `index.html` 470,680 字节，SHA-256 `2df32d08ee9c8f3da47eba889599959ff7cc5562f19d228c5c9f3100160fe43c` |
| 重建 | `python -B -X utf8 网页源码/生成网页.py` 退出 `0`；重建前后字节与哈希完全一致（470,680 / `2df32d08…43c`） |

## 3. R-001 复验：17 号判定段位置

**结论：`VERIFIED`。**

- **修复结构**：17 号现在为 `## 4. 文档与正式实施报告交付` → `## 5. 交付与移交要求`（L56–L60）→ `## 下一步建议`（L62 起，首段即判定段）→ `## 通用执行约束`。原两段强制交付要求（“必须在交给独立审查者之前完成 IMPLEMENTATION 落盘”“不得擅自发布、合并”）仍在，且已位于建议节之外。
- **内容未变**：补丁中两段要求以上下文行出现（无增删），只新增小节标题并移动位置；判定段与其余 32 份一致。
- **独立重现旧失败**：把当前工作区复制到隔离目录，仅反向应用候选 004 中 17 号的补丁块并重建产物，运行 Python 门禁，恰好 2 项失败：`test_delivery_requirements_stay_outside_suggestion_section` 与 `test_next_step_gate_leads_every_action_section`（prompt=17）；恢复修复后 33 项通过。证明新增断言能捕获原缺陷。
- **全库核对**：独立脚本逐个检查 33 份动作模板（02–34），`## 下一步建议` 的首段均含“先判断本轮是否需要建议”和“跳过本节其余建议”；`01` 使用 `## 6. 下一步建议`，按既有设计豁免。
- **门禁**：候选 004 下 Python 33 项（常规与 `-O`）均通过，Node 202 用例通过，产物重建一致。

## 4. R-002 复验：整串断言是否被改为子串包含

**结论：原判断不成立，`REJECTED`（误报）确认。** 这是审查者 `REVIEW-002` 的误读，特此更正。

- **补丁证据**：`SOURCE-DIFF-003.patch` 中四处被指改动的断言实际是 `- assert.equal(sandbox.assembled(), …)` → `+ assert.equal(sandbox.assembled(), …${priorityNotice}…)`，即保留整串相等、只把标识加入期望串；不存在删除 `assert.equal` 后改成 `assert.ok(…includes(…))` 的替换。
- **`includes` 断言的来源**：候选 003 循环中的 `assert.ok(suppOut.includes(…))`、`partialOut.includes(…)`、`fullOut.includes(…)`、`allWithSuppOut.includes(…)` 在补丁中均为上下文行（无 `+` 前缀），是候选 002 之前就存在的断言，不是本轮替换。
- **当前文件**：`tests/verify_web.mjs` 的 L209、L212、L215、L218–221、L229、L240–243、L251 仍是对整个 `assembled()` 输出的 `assert.equal`。
- **独立变异复现**：在隔离副本的 `index.html` 中给 `assembled()` 返回值追加 `EXTRA-TAIL`，运行 `node tests/verify_web.mjs` 以 `AssertionError`（`operator: strictEqual`，实际 `头部说明
EXTRA-TAIL
`，期望 `头部说明
`）退出 `1`，说明片段之外的多余尾部会被发现。
- **处理**：无需改测试；`REVIEW-002` 中 `R-002` 的修复建议作废。

## 5. 新增回归审查

- **17 号结构变更**：只新增小节标题并移动原两段，未改文案与判定段语义；`guidanceBlock` 提取仍从 `## 下一步建议` 到 `## 通用执行约束`，Node 202 用例通过；`index.html` 随之重建，42 场景、34 模板、47 个 DOM ID 未变。
- **新增测试**：`test_next_step_gate_leads_every_action_section` 与 `test_delivery_requirements_stay_outside_suggestion_section` 均为新增（补丁无删除行），未削弱既有断言；前者逐模板检查首段，后者检查交付要求位于建议节之外且首段为判定段。Python 由 31 项增至 33 项。
- 未发现新接口、权限、持久状态、依赖或性能影响；改动为文案结构与测试，符合 KISS/YAGNI。

### R-003（P3）台账对候选 004 差异范围的描述不准确

- 位置：`FIXES.md` 第 5 行“仅 17 号模板正文、两个门禁文件与重建产物变化”。
- 实际：候选 003→004 只改 1 个门禁文件（`tests/test_repo_baseline.py`）与 17 号正文，另有重建产物 `index.html`；`tests/verify_web.mjs` 未变，不存在“两个门禁文件”。
- 影响：仅记录准确性，可能让复审者误判改动范围；不影响代码、产物或门禁结果。
- 最小修复：把该句改为“17 号正文、一个门禁文件与重建产物”。
- 复验：读台账与 `SOURCE-DIFF-004.patch` 的文件头一致。
- 处理建议：不阻断，随下次记录同步修正。

## 6. 测试与门禁（候选 004 实测）

| 命令 | 结果 |
| --- | --- |
| `python -B -X utf8 网页源码/生成网页.py` | 退出 `0`；42 场景、34 模板；产物字节与哈希不变 |
| `python -B -m unittest discover -s tests` | 33 项 OK，退出 `0` |
| `python -O -B -m unittest discover -s tests` | 33 项 OK，退出 `0` |
| `node --check tests/verify_web.mjs` | 退出 `0` |
| `node tests/verify_web.mjs` | 202 用例 PASS，退出 `0` |
| `git apply --check --reverse …SOURCE-DIFF-004.patch` | 退出 `0` |
| 隔离副本旧 17 + 重建 | 恰好 2 项新用例失败，证明断言有效 |
| 隔离副本变异（追加尾部） | `node` 严格相等失败，退出 `1` |

## 7. 未验证事项与剩余风险

1. **C-1 新版网页人工抽验**：仍未在真实浏览器对候选 004 的 `index.html` 点测空白/仅字段/仅补充/清空、`01` 与原文复制、四出口一致；FIXES 与 PROGRESS 均标注待负责人完成。
2. **C-2 真实 Agent 复跑**：候选 003/004 的“不要建议/固定格式/停止”、正常分支与新版 `01` 新会话加载未复跑；旧通过结论绑定候选 002，未外推。
3. **C-4**：`REVIEW-001` 遗留的交接、复审、未授权发布、候选变化、状态不明场景仍未实测，需负责人决定补测或书面接受。
4. **旧候选测试计数**：候选 002 的 31/168 计数不可复现（产物未保留），本轮以补丁与隔离重建证明，不再作为独立证据。
5. 集成与发布未执行，符合 `NOT_MERGED` / `NOT_RELEASED`，不属本轮缺陷。

## 8. 结论

**复审结论：通过（修复有效、无未闭环代码问题）；任务结论：维持有条件通过。**

- `R-001`：`VERIFIED`。
- `R-002`：`REJECTED`（误报）确认，无需修复；`REVIEW-002` 的相关判断已在本报告更正。
- `R-003`：P3 记录问题，不阻断。
- 无新增 P0/P1/P2；Python/Node 门禁、重建与反向差异全部通过。
- **审查问题循环可以结束**：不再需要代码修复轮次；若 C-1/C-2 中发现新缺陷，再按新 `R` 编号重开。
- **但任务不能宣告通过或归档**：C-1、C-2 是必要人工验收，C-4 需负责人决定。满足后由最终验收收口；本报告不构成合并、发布或需求变更授权。

## 9. 下一步建议

请项目负责人带本报告、[候选 004 清单](<checkpoints/CANDIDATE-004.sha256>)与当前 `index.html` 完成 C-1、C-2 的现场抽验并记入 `PROGRESS.md`，再按 `REVIEW-002` C-4 决定遗留场景补测或书面接受，随后进入「最终验收、任务收尾与归档」；若抽验发现新问题，交主开发 Agent 按新 `R` 编号修复并复验。
