# FIXES：审查问题处理台账（T-0001）

- 关联任务：`T-0001`
- 关联审查报告：[REVIEW-001.md](REVIEW-001.md)、[REVIEW-002.md](REVIEW-002.md)

| 问题 ID | 首次发现 | 严重程度 | 核实结论 / 根因 | 修复修改与验证证据 | 当前状态 | 复审依据 |
| --- | --- | --- | --- | --- | --- | --- |
| `R-001` | REVIEW-001.md | P1 | 确认存在：实施期间先完成全部文件改造并启动只读核查，未及时回写进度/入口文件指针。 | 已更新 [SPEC-001.md](SPEC-001.md) 关联计划、同步 [TASK.md](TASK.md) 及完整更新 [PROGRESS.md](PROGRESS.md)（含全部实测与哈希）。 | `VERIFIED` | [REVIEW-002.md](REVIEW-002.md) 独立复审关闭 |
| `R-002` | REVIEW-001.md | P2 | 确认存在：隔离临时 Git worktree 演练与无头 Chrome 测试已完成但尚未正式落盘，且变更日志未区分无头测试与桌面真机验证。 | 已将隔离多 worktree 演练结果、改前改后 diff 对比与无头 Chrome 实测结果完整记入 [PROGRESS.md](PROGRESS.md)，并修正 [变更日志.md](../../../变更日志.md) 表述；[REPORT-001.md](REPORT-001.md) 已生成闭环。 | `VERIFIED` | [REVIEW-002.md](REVIEW-002.md) 独立复审关闭 |
| `R-003` | REVIEW-001.md | P3 | 确认存在：索引表缺 `集成 / 发布` 列及历史 `REVIEW*.md` 说明；`场景数据.py` 存在角色简写；`贡献指南.md` 留存早轮次措辞。 | 已更新 [INDEX.md](../INDEX.md) 补全 `集成 / 发布` 列与根目录历史档案说明；更新 [场景数据.py](../../../网页源码/场景数据.py) 第 23/44 行；更新 [贡献指南.md](../../../贡献指南.md) 第 14 行；重新生成 [index.html](../../../index.html) 并复跑全套测试通过。 | `VERIFIED` | [REVIEW-002.md](REVIEW-002.md) 独立复审关闭 |
