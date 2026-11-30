# T-0004 · CHECKPOINT-001 · 交给独立审查

2026-11-26（Asia/Shanghai） · Phase 6 / `W-004` · [SPEC-001][spec] · [PLAN-001][plan]。

- 工作区 `<workspace-root>`，本地 `main`（无 `HEAD`、无暂存、无远端配置）。未跟踪文件仅在本工作区可访问，未执行 `git commit`、`push` 或远端 Pages 启用。
- [初始 97 文件清单][baseline]：SHA-256 `D060B3EECFC8BACF379E51491EA3ADD460F8E9EFD416DB4FE218DFB843AFFAAA`。
- [当前 97 文件候选清单][candidate]：SHA-256 `EC4623FC9C9BF9430150B9076A96F034DFD53FC1FE2FE95ADE9FD7C441ABDEC6`（PowerShell `Sort-Object -CaseSensitive` 排序，排除 `docs/tasks/INDEX.md` 与 `docs/tasks/T-0004-public-release-prep/*`，逐行 `大写 SHA-256 + 两空格 + Git 相对路径`，UTF-8 无 BOM / LF）。
- 关键产物指纹：`LICENSE`（GNU GPL v3.0 原文，35,147 字节，SHA-256 `8CEB4B9EE5ADEDDE47B31E975C1D90C73AD27B6B165A1DCD80C7C545EB65B903`）；`index.html`（376,284 字节，SHA-256 `8663A5FD7DB3BF3C388C5C60E724F5ED3DCEBE2BF12CC7982F12E270FC5082E5`）。
- 验证状态：当前候选下 `python -B -m unittest discover -s tests -v`（20 项）与 `node tests/verify_web.mjs`（168 组组装及边界/42 场景/47 DOM ID）退出 0；隔离临时副本重建 `index.html` 与工作区逐字节相等。
- 下一步：由未参与实施的独立 Agent 从工作区磁盘核对需求、候选范围、许可证原文、公开路径脱敏、引用式链接与测试门禁，只读源码并在 `REVIEW-001.md` 记录结果。

[spec]: <../SPEC-001.md>
[plan]: <../PLAN-001.md>
[baseline]: <BASELINE-001.sha256>
[candidate]: <CHECKPOINT-001-candidate.sha256>
