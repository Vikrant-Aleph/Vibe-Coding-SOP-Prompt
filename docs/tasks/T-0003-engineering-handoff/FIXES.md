# T-0003 · 独立审查问题台账

首次发现与原证据见 [REVIEW-001][round1]；复审须沿用原编号。

| ID | 严重度 | 核实与修复 | 当前状态 |
| --- | --- | --- | --- |
| R-001 | P1 | 核实原基线清单仅在本机临时区。将 77 行路径与 SHA-256 转 LF 持久化为[初始清单][baseline]，还原 CRLF 后与起始指纹一致。补存逐文件候选标识，交接协议写明可访问性。 | VERIFIED（[第二轮][round2]） |
| R-002 | P1 | 核实正常裸版本名与通用链接名误拦；[任务结构门禁][task-tests]允许二者，仍核对版本名、链接目标、审批状态与关联需求。 | VERIFIED（[第二轮][round2]） |
| R-003 | P2 | [任务结构门禁][task-tests]校验实际进度指针、排除注释。第二轮仍检出缩进围栏与互斥状态尾缀；已补缩进及多字符关闭围栏、单一状态检查和正反例。 | VERIFIED（[第三轮][round3]） |
| R-004 | P2 | [根规则][agents]和[交接协议][handoff]明确仅在授权载体写入；只读且无获准载体时在回复报告、不写文件。 | VERIFIED（[第二轮][round2]） |
| R-005 | P2 | 核实围栏示例可伪装任务区、带首尾空白字段名通过；[生成器][gen]排除围栏并拒绝首尾空白/重名；[构建回归][build-tests]新增反例，正常 34 模板生成字节未变。 | VERIFIED（[第二轮][round2]，原发现范围） |

[round1]: <REVIEW-001.md>
[round2]: <REVIEW-002.md>
[round3]: <REVIEW-003.md>
[baseline]: <checkpoints/BASELINE-001.sha256>
[task-tests]: <../../../tests/test_task_records.py>
[agents]: <../../../AGENTS.md>
[handoff]: <../../task-handoff.md>
[gen]: <../../../网页源码/生成网页.py>
[build-tests]: <../../../tests/test_repo_baseline.py>
