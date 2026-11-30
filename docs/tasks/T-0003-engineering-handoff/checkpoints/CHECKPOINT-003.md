# T-0003 · CHECKPOINT-003 · R-003 定向复审

2026-11-26（Asia/Shanghai） · Phase 6 / `W-004` · [上轮检查点][prior] · [第二轮报告][review2]。

- 同一工作区 `main` 无 HEAD；有效 `SPEC-001`、`PLAN-001` 与隔离演练不变，沿用上轮指纹，无 Git 写入、外部副作用或新授权。
- [当前 79 文件清单][list] SHA-256 `588BE3AF80E6EFCCE4BADB18D7EBD538724E3535FDB741EC465994CC8B215F03`，覆盖范围和格式同第二轮。以 [第二轮清单][previous] 对照，仅结构门禁测试一处变化，文件 SHA-256 `5216CE24EEAE10F5D4179C0B1F04BB6A06F9FCFBBE6E0CDE807260D214536B5D`。网页产物、生成器、其它测试和规范不变。
- 定向修复 R-003：识别合法缩进围栏及较长的关闭标记；忽略被注释或示例隐藏的权威字段；状态仅允许单值及明确括注。新增正常示例与拒绝并列状态、假批准的反例。`python -B -m unittest discover -s tests -v`（19 项）及 `node tests/verify_web.mjs`（168 组及边界）均退出 0。
- 下一步：独立复验 R-003，其余项维持第二轮已验证结论；不重新打开与本次变化无关的结果。

[prior]: <CHECKPOINT-002.md>
[review2]: <../REVIEW-002.md>
[list]: <CHECKPOINT-003-candidate.sha256>
[previous]: <CHECKPOINT-002-candidate.sha256>
