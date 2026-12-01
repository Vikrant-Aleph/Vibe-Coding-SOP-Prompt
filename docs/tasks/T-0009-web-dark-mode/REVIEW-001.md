# T-0009 网页深色模式独立审查报告（REVIEW-001）

| 项目 | 内容 |
| --- | --- |
| 任务 ID | T-0009-web-dark-mode |
| 审查轮次 | 第 1 轮 |
| 审查日期 | 2026-12-02 |
| 审查角色 | 独立审查 Agent（非实施者） |
| 有效规格 | SPEC-001（APPROVED） |
| 有效计划 | PLAN-001（APPROVED） |
| 有效实施报告 | IMPLEMENTATION-001.md |
| 审查基线 | `b0c32e761c74a99e0ffeac584b936febaf6e8590`（HEAD） |
| 候选状态 | 基线 + 工作区未提交变更；无暂存、无提交 |
| 审查结论 | **通过** |

> 本报告只记录独立审查结论，不构成合并、发布或最终验收授权。合并与发布仍需用户明确授权。

## 1. 审查范围与方法

按 `AGENTS.md` 的恢复顺序读取：`AGENTS.md` → `docs/tasks/INDEX.md` → `T-0009/TASK.md` → `SPEC-001.md` → `PLAN-001.md` → `PROGRESS.md` → `IMPLEMENTATION-001.md`；以 `T-0008/REVIEW-003.md` 作为报告格式参考。

独立执行的动作：

1. 核对真实 HEAD、工作区、暂存区与未提交差异范围；
2. 对 `IMPLEMENTATION-001.md` 指纹表中的 11 个文件逐个复算 SHA-256；
3. 重跑 Python、Node 双门禁与 `git diff --check`；
4. 抽取基线/候选内联业务脚本，逐字节比较；
5. 检查 `index.html` 的外部引用、暗色样式与主题脚本结构；
6. 用真实 Chrome 158 headless + CDP 渲染本地 `index.html`，验证首帧、切换、持久化、响应式、焦点、对话框与状态保持；
7. 用独立静态矩阵复算两套主题的文本/边界对比度，并与报告声明的 4.67:1 / 3.53:1 对照。

审查期间未修改业务源码、未改写实施报告、未提交。临时 CDP 脚本与浏览器 profile 已删除。

## 2. 基线与候选状态

### 2.1 仓库状态

- `git rev-parse HEAD` → `b0c32e761c74a99e0ffeac584b936febaf6e8590`，与 `TASK.md` 记录的基线一致。
- `git status --porcelain=v1`：10 个已跟踪文件修改，1 个未跟踪任务目录；`git diff --cached --stat` 为空（无暂存）。
- 未跟踪目录 `docs/tasks/T-0009-web-dark-mode/` 含 `TASK.md`、`SPEC-001.md`、`PLAN-001.md`、`PROGRESS.md`、`IMPLEMENTATION-001.md` 五个文件；本报告写入后增加 `REVIEW-001.md`（审查产物，不属于实施候选）。

修改的已跟踪文件：

| 文件 | 变更规模 |
| --- | --- |
| `README.md` | 4 行 |
| `docs/assets/vibe-coding-sop-banner.webp` | 二进制，147694 → 141956 字节 |
| `docs/engineering.md` | 3 行 |
| `docs/tasks/INDEX.md` | 5 行 |
| `index.html` | 311 行 |
| `tests/test_repo_baseline.py` | 11 行 |
| `tests/verify_web.mjs` | 190 行 |
| `变更日志.md` | 1 行 |
| `网页源码/页面模板.html` | 311 行 |
| `网页部署说明.md` | 2 行 |

合计：10 个文件，+671 / −167（`git diff --stat`）。

### 2.2 候选指纹（复算）

| 文件 | SHA-256 | 与 IMPLEMENTATION-001 一致 |
| --- | --- | --- |
| `网页源码/页面模板.html` | `b73b87925b81766722a00a27995db210a2bca94c91e60bbeda939120302deaaf` | 是 |
| `index.html` | `71e86428cd33326a1109b38fad828b11caae261d94e37fcaa1ae95592fc6643a` | 是 |
| `README.md` | `777ad4c9a3f32bc7d63770ff02c790cb52f5500bdbd3963618e2be3481b0cc0f` | 是 |
| `docs/assets/vibe-coding-sop-banner.webp` | `127e4831a412dca4f937d45dd87ad9b58982ad67a66af9aad05571d0022b90d3` | 是 |
| `docs/engineering.md` | `43428b8852b04dd73a2aba67205c7c2fc3c8c785412083cb0851a300ee2518ba` | 是 |
| `网页部署说明.md` | `9fe317c216ba162bb0ca70531c6cceb299087e19506d3d870cb12b9abb7cb5ec` | 是 |
| `变更日志.md` | `f1cefbc70ae1c4a3eb06d8c6eaedfb360b3a3cab8afb1228187a6cf20a72392e` | 是 |
| `tests/verify_web.mjs` | `5a1e591f65581a881427e3de63bc6323546d4f369927c12fc1a4df3d1cc26329` | 是 |
| `tests/test_repo_baseline.py` | `ddc8b560699769273f4ca5f15c18099338bcf78856c377fbb700a0d47920f6da` | 是 |
| `SPEC-001.md` | `aeed3537247791c68cf6b708d7b457518cb378ba25fe0c63fc21e4676b91b067` | 是 |
| `PLAN-001.md` | `b31da79e113c172f1b1d5fa93a8dab37745d053f9793e86676d4cd8a8fcdf3bd` | 是 |

## 3. 实际验证记录

### 3.1 门禁与仓库检查

| 命令 | 结果 |
| --- | --- |
| `git diff --check` | 退出码 0，无输出 |
| `python -B -m unittest discover -s tests -v` | `Ran 34 tests`，`OK`，退出码 0 |
| `node tests/verify_web.mjs` | `PASS`（202 个组装用例 + 边界 + 主题切换/存储 + DOM 状态/可访问性 + 预览/复制/下载一致性） |

Python 套件包含 `test_index_html_matches_in_memory_build_bytes`，因此 34 项通过同时证明磁盘上的 `index.html` 与模板/数据的内存构建结果一致，不存在手改产物。

### 3.2 构建与离线一致性

- `index.html` 共 475949 字节；`darkPalette` 位于字节 17832、`themeScript` 位于 18602、`<body>` 位于 20081，两个新增块均在 `<body>` 之前。
- 基线/候选内联业务脚本均为 447193 字节，SHA-256 均为 `349a2cca4e02e2f8e3256ce3c22fa11be7c814e6d29f029f6b5f7fc06f020eaf`，逐字节一致；本轮主题改动只落在头部样式/脚本、CSS 变量与主题按钮标记。
- 全文未发现 `http://` / `https://` 外部资源引用；未新增依赖、CDN、字体或图片请求；横幅为本地 `docs/assets/vibe-coding-sop-banner.webp`。
- 横幅复验：141956 字节，RIFF/WEBP 容器，VP8X 画布 2172×724；SHA-256 与 SPEC-001 要求的 `127e4831…90d3` 一致；图像内容与 README 首行 alt 文本相符。

### 3.3 真实浏览器验证

环境：Chrome Headless 158.0.8127.89，Node 24.18.0，通过 CDP 直接加载本地 `index.html`（`file://`），用 `Emulation.setEmulatedMedia` 模拟 `prefers-color-scheme`，用 `Page.addScriptToEvaluateOnNewDocument` 在首个 `requestAnimationFrame` 采样。

| 场景 | 实测结果 |
| --- | --- |
| 首次加载 / 系统浅色 | body 背景 `rgb(245,246,244)`；DOMContentLoaded 后主题组可见；系统按钮 `aria-pressed=true`；存储为空；暗色样式 media 保持系统查询 |
| 首个 rAF 采样（浅色） | 背景为浅色；主题组 `hidden=false`；三按钮 pressed 为 `[true,false,false]` |
| 点击“深色” | body 背景 `rgb(18,25,22)`；存储 `dark`；深色按钮 pressed |
| 重载（已保存深色） | 首个 rAF 即为深色背景，深色按钮 pressed；未观察到浅色首帧闪烁 |
| 点击“跟随系统” | 存储键被删除；背景回到浅色；系统按钮 pressed |
| 系统深色 / 无存储 | body 深色；系统按钮 pressed；`color-scheme: dark` |
| 系统浅色 + 已保存深色 | 首个 rAF 即为深色，证明保存值在首次绘制前生效 |
| 320 / 375 / 1366 宽 | `scrollWidth` 分别为 320 / 375 / 1351，均无水平溢出；移动端头部高 113px；主题组 228×52 |
| Tab 焦点 | 焦点落在“跟随系统”按钮；outline `3px rgb(45,118,93)`，offset `3px` |
| 主题切换后的页面状态 | 搜索词、选中场景、步骤数（17）、草稿与预览内容在切换前后保持一致，未重建页面 |
| 深色对话框 | `open=true`；对话框背景 `rgb(32,45,38)`；文字 `rgb(232,240,235)`；backdrop `rgba(7,14,11,0.8)` |
| Enter 激活主题按钮 | CDP 发送 Enter 未触发 click（无头焦点限制的可能原因）；代码核实为原生 `<button>` + `click` 监听，页面唯一的全局 `keydown` 处理器限定在 `mainTabs`，不拦截主题组 |
| 禁用脚本 | 未在浏览器中执行；静态确认主题组保持 `hidden`，暗色样式仍由系统媒体查询生效 |

### 3.4 对比度静态复核

从模板的两套 `:root` 变量独立计算 WCAG 相对亮度比（文本 4.5:1、非文本边界 3:1 为验收线）：

| 主题 | 文本最低 | 非文本边界最低 | 动作按钮文字 | 焦点环 |
| --- | --- | --- | --- | --- |
| 浅色 | 4.67（muted / accent-bg） | 3.53（opt-border / opt-bg） | 7.16 | 5.02（bg）/ 5.44（panel） |
| 深色 | 5.51（muted / accent-bg） | 3.81（warn-border / warn-bg） | 8.98 | 12.6（bg）/ 11.01（panel） |

浅色其余边界：control-line/bg 3.56、control-line/panel 3.86、accent-border/accent-bg 3.77、warn-border/warn-bg 3.61；深色其余边界：control-line/bg 4.43、control-line/panel 3.87、accent-border/accent-bg 4.45、opt-border/opt-bg 4.19。最低值与 IMPLEMENTATION-001 声明的 4.67:1 / 3.53:1 完全一致。`--line` 为 1.26/1.62，仅用于装饰性分隔线，不属于 AC-004 所列输入框、按钮、选中态边界。

## 4. 验收矩阵

| AC | 结论 | 独立证据 |
| --- | --- | --- |
| AC-001 主题按钮可访问、可键盘操作 | 通过 | 真实浏览器 Tab 焦点与 3px 焦点环；Node 测试校验 `role="group"`、`aria-label`、三个 `button[data-theme]` 与 `aria-pressed`；原生 button + click，无全局 keydown 拦截 |
| AC-002 首次绘制即应用已保存主题，无闪烁 | 通过 | 已保存深色、系统深色两种路径的首个 rAF 采样均为目标背景；`themeScript` 在 `<body>` 前同步执行 |
| AC-003 跟随系统 / 浅色 / 深色持久化 | 通过 | 浏览器实测存储值、删除键与重载；Node fixture 覆盖非法值、getItem/setItem/removeItem 抛错、同选项重试、不跨标签同步 |
| AC-004 文本与非文本对比度达标 | 通过 | 独立静态矩阵最低 4.67:1 / 3.53:1，与报告一致；浏览器全量审计未独立复现（见 §6） |
| AC-005 离线一致性与无新增依赖 | 通过 | 无外部 URL；业务脚本与基线逐字节一致；Python 构建同步测试通过；横幅本地引用 |
| AC-006 横幅替换与 alt 文本 | 通过 | 文件哈希、RIFF/WEBP、2172×724、README 首行 alt 与图像内容一致 |

## 5. 发现清单

本轮未发现 P0–P3 缺陷，无需要修复的 `R` 项。

未发现“实现与报告不一致”“门禁绕过”“业务脚本被主题改动污染”“外部资源引入”“存储异常导致页面崩溃”等问题。实施报告对未测试范围的声明（其他浏览器、真实移动设备、屏幕阅读器、真实剪贴板、GitHub Pages 线上渲染）与代码实际边界一致，未发现夸大。

## 6. 未验证事项与剩余风险

1. **Enter/Space 键盘激活未在无头 CDP 中复现**：CDP 发送的 Enter 未触发按钮 click（无头焦点限制的可能原因）。已核实主题按钮是原生 `<button>`、绑定 `click`，且没有全局 keydown `preventDefault`；按浏览器原生语义 Enter/Space 应可激活。建议在有人工交互的真实浏览器中补一次确认，不影响本轮结论。
2. **禁用脚本的浏览器渲染未执行**：静态确认主题组因 `hidden` 保持不可见，暗色样式仍由系统媒体查询生效；与渐进增强设计一致。
3. **浏览器全量 82 组对比度审计未独立复现**：采集脚本在解析计算色时出现异常，改用独立静态矩阵；矩阵覆盖 5 个文本 token × 7–8 个背景与 5 类边界，最低值与报告一致，但未逐元素枚举所有实际文本节点。
4. **跨浏览器与辅助技术未复测**：Firefox/Safari、真实 iOS/Android、NVDA/VoiceOver、系统剪贴板权限、GitHub Pages 线上渲染均未在本轮执行；这些是实施报告已列明的限制。
5. **跨标签页不同步**：PLAN-001 明确不做跨标签同步，属于已声明范围，不是缺陷。

## 7. 结论

**通过。** 候选与 `SPEC-001` / `PLAN-001` 一致，双门禁、指纹、构建一致性、真实浏览器关键路径与对比度静态复核均支持 AC-001–AC-006；未发现阻断项或需修复项。§6 的未验证事项属于环境与工具限制，已在本轮证据边界内说明，不改变结论。

本报告不构成合并、发布或最终验收授权；候选仍未提交，合并/发布需用户另行明确授权。

## 8. 下一步建议

请维护者将 `TASK.md` 的“最新审查”指针更新为 `REVIEW-001.md`（候选与基线保持不变），并在获得明确授权后再进行合并/发布。
