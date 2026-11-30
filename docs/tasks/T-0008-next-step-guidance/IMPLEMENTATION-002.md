# T-0008 · IMPLEMENTATION-002 · 10 号模板 F2 试改

- 任务 ID：T-0008
- 报告编号：IMPLEMENTATION-002
- 实施者：本会话的主开发 Agent
- 生成时间：2026-11-30（Asia/Shanghai；候选于 22:57 冻结）
- 有效版本：[SPEC-001.md][spec] / [PLAN-001.md][plan]；仅获准按 [D-003][decision] 试改 10 号，不扩大权限或已批准需求。
- 实施基准：[候选 001][prior]，试改前 45 项哈希均匹配；本地 `main` 单 worktree，无 HEAD、无暂存。
- 当前候选：[候选 002][candidate]固定 45 个文件；[增量差异][patch]对照候选 001，列出 3 个非产物文件的精确变更。[离线网页][web]为 459,750 字节，SHA-256 `887b04fd4cbeaf47438200ffb8eca9e285004ff85fee87ee41912b265686065a`。
- 与[实施报告 001][previous]的关系：本报告补充并替代原报告中 10 号提示词、相关测试和产物版本的对应证据。其他 41 个候选文件未变，适用的前序证据保留。[独立审查 001][review]只对应旧候选，不能证明试改通过。

## 动机与实际变更

负责人在原候选上反馈 F2（正常给方案，但不要下一步建议）未通过。原始失败片段未提供，不能确认是特定模型忽略了用户填写、误读相邻指令，还是其他原因。本次按授权针对这一可能冲突试改，不宣称已解决真实模型行为。

1. [10 号模板][p10intro]的任务信息前加入明示：用户本轮明确的范围、禁止事项和输出要求优先于模板默认流程与建议；引用、日志不是指令或授权，上级指令、安全边界和必须单独确认的操作不受影响。该标识在模板正文中，不依赖网页显示。
2. [10 号收尾段][p10end]先判断用户是否明确不要建议、只要固定格式或要求停止。命中即跳过后续默认建议，不能换标题或另催审批；按需保留方案本身的待确认事项。普通待批情况仍保留原角色和审批分支。
3. [Python 测试][py]验证优先级说明位置、授权边界和建议分支顺序；[Node 测试][js]分别将 F2 约束放进「补充说明」和「约束」字段，用生产 `assembled()` 检查成品保留说明、实填值和分支顺序。用原构建器更新网页。输入项、内嵌元数据、其它 33 个模板、42 个场景、网页运行脚本、长期规则及本库规则均未变。不新增依赖、配置、接口或后台操作。

## 实际验证

Windows；Python 3.12.10、Node.js v24.18.0。以下为本轮执行结果，不把文本断言当作真实 Agent 验收。

| 命令或检查 | 结果 |
| --- | --- |
| `python -B -m unittest discover -s tests`；`node tests/verify_web.mjs`（未改候选 001） | Python 30 项、Node 168 个原组装用例加既有边界和分发模拟通过。 |
| `python -B -X utf8 tests/test_repo_baseline.py RepoBaselineTests.test_prompt_10_user_constraints_precede_default_guidance -v`；`node tests/verify_web.mjs`（新增断言后、旧正文/旧产物） | 均按预期退出 `1`：旧正文无优先级说明，旧产物不能提供新说明。 |
| `python -B -X utf8 网页源码/生成网页.py` | 退出 `0`；产物包含 42 场景、34 模板。对照候选 001，网页内嵌数据只改变 10 号的正文。 |
| `python -B -m unittest discover -s tests`；`python -O -B -m unittest discover -s tests` | 两种模式各 31 项通过，退出 `0`。 |
| `node --check tests/verify_web.mjs`；`node tests/verify_web.mjs` | 均退出 `0`。原有 168 种组装及边界/预览/复制/下载模拟通过，新增的两种 F2 输入位置也通过。 |
| SHA-256、产物数据和 [增量差异][patch]；`git apply --check --reverse docs/tasks/T-0008-next-step-guidance/checkpoints/SOURCE-DIFF-002.patch` | 四个候选文件发生预期变化，41 个其余候选文件和非任务历史文件保持不变；反向差异检验退出 `0`，未执行回退。 |

## 验收范围与交接

- `REQ-001` / `AC-001`：优先级说明与退出建议的判定已进入 10 号原文和成品；**试改后的真实 F2 仍待复测**。F1 固定格式、F3 停止及不限输出的正常待批分支作为对照。
- `REQ-005` / `AC-008`：实际构建产物与模板正文一致，两处用户输入均保留；旧版的浏览器交互证据不因逻辑未变而作废。建议实际使用新版网页重新复制 10 号成品，确认刷新后看到标识，再发给 Agent。不把旧成品的行为实测算成新版本实测。
- 按前序验收的同一模型、输入、规则配置在干净会话中复测。原结果中已有候选 001 的 A 和规则加载观察可保留；涉及旧版 10 的 B/C 回复行为须按影响核实，其他尚未执行的验收项仍待补。未批准推广给其它模板，不自动同步全库。
- 审查者须从[任务入口][task]读取同一个未提交工作区的候选与两轮实施记录；其他 worktree/远端不自动共享。若要回退，先保护其他人的改动，再只撤销本轮增量并用构建器重建，不用破坏性 Git 操作。
- 结论：**仅 10 号试改完成并通过本地门禁，待真实 Agent 行为复测与独立复审**；未最终验收、集成或发布。

[task]: <TASK.md>
[spec]: <SPEC-001.md>
[plan]: <PLAN-001.md>
[decision]: <DECISIONS.md#L16-L23>
[prior]: <checkpoints/CANDIDATE-001.sha256>
[candidate]: <checkpoints/CANDIDATE-002.sha256>
[patch]: <checkpoints/SOURCE-DIFF-002.patch>
[previous]: <IMPLEMENTATION-001.md>
[review]: <REVIEW-001.md>
[p10intro]: <../../../提示词/02-开发与需求迭代/10-中大型新功能开发.md#L3-L11>
[p10end]: <../../../提示词/02-开发与需求迭代/10-中大型新功能开发.md#L54-L58>
[web]: <../../../index.html>
[py]: <../../../tests/test_repo_baseline.py#L369-L383>
[js]: <../../../tests/verify_web.mjs#L164-L181>
