# T-0005 · 审查问题处理台账（FIXES.md）

- 关联任务：T-0005
- 关联审查报告：[REVIEW-04.md][review4]（第 1 轮独立审查原件保留不动）；复审闭环报告：[REVIEW-002.md][review2]

| 问题 ID | 首次发现 | 严重程度 | 核实结论 / 根因 | 修复修改与验证证据 | 当前状态 | 复审依据 |
| --- | --- | --- | --- | --- | --- | --- |
| R-001 | [REVIEW-04.md][review4] | P1 | 核实成立。此前阶段限定不修改非提示词文件及后续沙箱写入权限受阻，致使 [index.html][web]（旧 SHA-256 `7ab5f04fa427b971808522dcb776271569e29a27ca2d563446ae51a5993f9c79`）与源码不同步。 | 在获授权及开启完全权限后运行 `python -B -X utf8 网页源码/生成网页.py` 重建 [index.html][web]（`432,810` bytes，新 SHA-256 `a816698c5f388725b4a963dc1df219b785244efff669a7c43dfa97ba559c801f`）；已运行 `python -B -m unittest discover -s tests -v`（24 项全 `OK`）与 `node tests/verify_web.mjs`（`PASS`），详见 [IMPLEMENTATION-001.md][impl]。 | VERIFIED | [REVIEW-002.md][review2] |
| R-002 | [REVIEW-04.md][review4] | P2 | 核实成立。[持久化任务文档模板.md][tpl]、[提示词逐项使用手册.md][manual]（含第 283 行旧表述）、[使用指南.md][guide]、[README.md][readme]、[贡献指南.md][contrib]、[场景数据.py][scenes]、[AGENTS.md][agents]、[docs/task-handoff.md][handoff]、[tests/test_task_records.py][t_rec]、[tests/test_repo_baseline.py][t_base]、[变更日志.md][changelog] 与 [INDEX.md][index] 原先均未同步 `IMPLEMENTATION-00N.md` 机制与任务登记。 | 已在本地完成全部上述文件及 [docs/engineering.md][eng] 的同步改造：纳入 `IMPLEMENTATION-00N.md` 示例、候选/实施报告指针、`T-0005` 建档（同时兼容保留 `T-0001`–`T-0004` 与旧制记录）及跨文档/任务结构双测试扩展；全量 Python 24 项测试（含新增强化用例 `test_implementation_report_protocol_consistency` 与 `test_t0005_implementation_pointer_and_non_latest_valid_report`）及 Node 校验全通过，交付物见 [IMPLEMENTATION-001.md][impl]。 | VERIFIED | [REVIEW-002.md][review2] |

[review4]: <REVIEW-001.md>
[review2]: <REVIEW-002.md>
[impl]: <IMPLEMENTATION-001.md>
[index]: <../INDEX.md>
[web]: <../../../index.html>
[tpl]: <../../../配套文档/持久化任务文档模板.md>
[manual]: <../../../提示词逐项使用手册.md>
[guide]: <../../../使用指南.md>
[readme]: <../../../README.md>
[contrib]: <../../../贡献指南.md>
[scenes]: <../../../网页源码/场景数据.py>
[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[eng]: <../../engineering.md>
[t_rec]: <../../../tests/test_task_records.py>
[t_base]: <../../../tests/test_repo_baseline.py>
[changelog]: <../../../变更日志.md>
