from pathlib import Path
from urllib.parse import unquote
import hashlib
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
WEB_SRC = ROOT / "网页源码"
BUILD_MOD = runpy.run_path(str(WEB_SRC / "生成网页.py"))
GPL3_SHA256 = "8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903"


def strip_markdown_code(text: str) -> str:
    """Remove fenced code blocks (0-3 indent, equal/longer closing fence) and inline code spans."""
    lines = []
    fence_char = ""
    fence_len = 0
    for line in text.splitlines(keepends=True):
        m = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence_char:
            if m and m[1][0] == fence_char and len(m[1]) >= fence_len and not m[2].strip():
                fence_char = ""
                fence_len = 0
            lines.append("\n")
        elif m and not (m[1][0] == "`" and "`" in m[2]):
            fence_char = m[1][0]
            fence_len = len(m[1])
            lines.append("\n")
        else:
            lines.append(line)
    no_fences = "".join(lines)
    return re.sub(r"(`+)(?:(?!\1).)*?\1", lambda match: " " * len(match.group(0)), no_fences, flags=re.S)


def check_markdown_links(root: Path) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    root_resolved = root.resolve()
    broken = []
    missing_defs = []
    dest_pat = r'(?:<([^<>\n]+)>|([^\s()]+))'
    title_pat = r'''(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?'''
    inline_re = re.compile(r"\[([^\]]+)\]\([ \t]*" + dest_pat + title_pat + r"[ \t]*\)")
    ref_def_re = re.compile(
        r"^ {0,3}\[([^\]\n]+)\]:[ \t]*(?:\r?\n[ \t]*)?(?:<([^<>\n]+)>|([^\s<>]+))",
        re.M,
    )
    for md in sorted(root.rglob("*.md")):
        cleaned = strip_markdown_code(md.read_text(encoding="utf-8"))
        for m in inline_re.finditer(cleaned):
            target = (m[2] or m[3]).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_path = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not rel_path:
                continue
            resolved = (md.parent / rel_path).resolve()
            if not resolved.is_relative_to(root_resolved) or not resolved.exists():
                broken.append((md.relative_to(root).as_posix(), m[1], target))

        defs = {}
        for m in ref_def_re.finditer(cleaned):
            key = " ".join(m[1].casefold().split())
            target = (m[2] or m[3]).strip()
            defs[key] = target
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_path = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not rel_path:
                continue
            resolved = (md.parent / rel_path).resolve()
            if not resolved.is_relative_to(root_resolved) or not resolved.exists():
                broken.append((md.relative_to(root).as_posix(), m[1], target))

        for m in re.finditer(r"\[([^\]\n]+)\]\[([^\]\n]*)\]", cleaned):
            key = " ".join((m[2] or m[1]).casefold().split())
            if key not in defs:
                missing_defs.append((md.relative_to(root).as_posix(), m[0]))
    return broken, missing_defs


def check_license_pages_and_paths(root: Path) -> None:
    license_bytes = (root / "LICENSE").read_bytes()
    if hashlib.sha256(license_bytes).hexdigest() != GPL3_SHA256:
        raise AssertionError("LICENSE must contain verbatim GNU GPL v3.0 text")
    if (root / ".nojekyll").read_bytes() != b"":
        raise AssertionError(".nojekyll must be empty")

    stale_re = re.compile(r"尚未指定正式(?:开源)?许可证|未指定正式(?:开源)?许可证|正式开源许可证仍待维护者指定")
    for rel in (
        "授权说明.md",
        "README.md",
        "AGENTS.md",
        "贡献指南.md",
        "网页部署说明.md",
        "docs/engineering.md",
    ):
        content = (root / rel).read_text(encoding="utf-8")
        if "GPL-3.0" not in content:
            raise AssertionError(f"{rel} must document GPL-3.0 license")
        if stale_re.search(content):
            raise AssertionError(f"Stale pending-license text found in {rel}")

    changelog = (root / "变更日志.md").read_text(encoding="utf-8")
    unreleased = changelog.split("## 历史轮次：", 1)[0]
    if "GPL-3.0" not in unreleased and "GPL v3.0" not in unreleased:
        raise AssertionError("变更日志.md unreleased section must document GNU GPL v3.0")
    if stale_re.search(unreleased):
        raise AssertionError("Stale pending-license text found in 变更日志.md unreleased section")

    if "GPL-3.0" not in (root / "index.html").read_text(encoding="utf-8"):
        raise AssertionError("index.html footer must document GPL-3.0")

    forbidden = re.compile(
        "|".join(
            [
                r"(?<![A-Za-z0-9_])[A-Za-z]" + "\x3a" + r"[/\\]",
                r"(?<![A-Za-z0-9_])/(?:" + "Users" + "|" + "home" + r")/[A-Za-z0-9._-]+",
                r"(?<=[\s`'\"])\\\\[A-Za-z0-9._-]+\\[^\s`'\"]+",
                r"(?i:acl-backup-[0-9a-f]" + r"{8,})",
            ]
        )
    )
    text_exts = {".md", ".py", ".html", ".mjs", ".js", ".yml", ".yaml", ".sha256"}
    dot_text_names = {"LICENSE", ".gitignore", ".editorconfig", ".gitattributes", ".nojekyll"}
    for p in sorted(root.rglob("*")):
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.is_file() and (p.suffix in text_exts or p.name in dot_text_names):
            txt = p.read_text(encoding="utf-8")
            m = forbidden.search(txt)
            if m:
                raise AssertionError(f"Local machine path/secret pattern leaked in {p}: {m.group(0)}")


class RepoBaselineTests(unittest.TestCase):
    def test_index_html_matches_in_memory_build_bytes(self):
        generated_page, scenarios, prompts = BUILD_MOD["build_page"](ROOT)
        self.assertEqual(len(scenarios), 42)
        self.assertEqual([p["n"] for p in prompts], list(range(1, 35)))

        disk_bytes = (ROOT / "index.html").read_bytes()
        self.assertNotIn(b"\r\n", disk_bytes, "index.html must use LF line endings")
        self.assertEqual(
            hashlib.sha256(generated_page.encode("utf-8")).hexdigest(),
            hashlib.sha256(disk_bytes).hexdigest(),
            "index.html is out of sync with 提示词/ / 网页源码/ / 提示词逐项使用手册.md",
        )

    def test_generator_script_uses_lf_and_clean_regex(self):
        gen_src = (WEB_SRC / "生成网页.py").read_text(encoding="utf-8")
        self.assertIn("newline='\\n'", gen_src)
        self.assertNotIn(".replace('\\\\[ ', '\\\\[')", gen_src)
        self.assertNotRegex(gen_src, r"(?m)^\s*assert\s+")
        tmp_dir = Path(tempfile.gettempdir()) / f"vibe_sop_write_test_{os.getpid()}_{uuid.uuid4().hex[:8]}"
        tmp_dir.mkdir()
        try:
            out_path = tmp_dir / "index.html"
            generated_page, _, _ = BUILD_MOD["write_index"](ROOT, out_path)
            written_bytes = out_path.read_bytes()
            self.assertNotIn(b"\r\n", written_bytes, "write_index() must always write LF bytes")
            self.assertEqual(written_bytes, generated_page.encode("utf-8"))
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    def test_generator_defensive_validation_in_optimized_mode_and_atomic_write(self):
        tmp_dir = Path(tempfile.gettempdir()) / f"vibe_gen_neg_{os.getpid()}_{uuid.uuid4().hex[:8]}"
        tmp_dir.mkdir()
        try:
            shutil.copytree(ROOT / "提示词", tmp_dir / "提示词")
            shutil.copytree(ROOT / "网页源码", tmp_dir / "网页源码")
            shutil.copyfile(ROOT / "提示词逐项使用手册.md", tmp_dir / "提示词逐项使用手册.md")

            out_log = tmp_dir / "opt_check.log"
            # Verify python -O -B succeeds on valid isolated copy and fails on mutated manual/template.
            with out_log.open("w", encoding="utf-8") as logf:
                res_ok = subprocess.run(
                    [
                        sys.executable,
                        "-O",
                        "-B",
                        "-c",
                        "import pathlib, runpy; m = runpy.run_path('网页源码/生成网页.py'); m['write_index'](pathlib.Path('.'))",
                    ],
                    cwd=tmp_dir,
                    stdin=subprocess.DEVNULL,
                    stdout=logf,
                    stderr=logf,
                )
            self.assertEqual(res_ok.returncode, 0, out_log.read_text(encoding="utf-8"))
            original_index = (tmp_dir / "index.html").read_bytes()
            self.assertEqual(original_index, (ROOT / "index.html").read_bytes())

            manual_path = tmp_dir / "提示词逐项使用手册.md"
            orig_manual = manual_path.read_text(encoding="utf-8")
            tpl_path = tmp_dir / "网页源码" / "页面模板.html"
            orig_tpl = tpl_path.read_text(encoding="utf-8")

            # Mutated cases checked under python -O -B so assert-stripping cannot bypass them.
            p02 = next((tmp_dir / "提示词").rglob("02-*.md"))
            orig_p02 = p02.read_text(encoding="utf-8")
            cases = [
                ("missing_manual_field", manual_path, orig_manual.replace("**使用方法：** 提供产品想法", "**已移除：** 提供产品想法", 1)),
                ("empty_manual_field", manual_path, orig_manual.replace("**使用方法：** 提供产品想法、目标用户、使用环境、限制和参考产品；让主开发 Agent 追问真正影响范围的需求、列出核心流程、MVP、非目标及可观察验收条件。先讨论而非写生产代码。", "**使用方法：**   ", 1)),
                ("duplicate_manual_entry", manual_path, orig_manual + "\n### [02 · 重复条目](x.md)\n**具体使用场景：** 重复\n"),
                ("missing_data_marker", tpl_path, orig_tpl.replace("/*__DATA__*/", "{}", 1)),
                ("duplicate_data_marker", tpl_path, orig_tpl.replace("/*__DATA__*/", "/*__DATA__*/ /*__DATA__*/", 1)),
                ("unclosed_fence", p02, orig_p02 + "\n```text\nunclosed\n"),
                ("bracket_inside_fence", p02, orig_p02 + "\n```text\n【围栏内占位】\n```\n"),
            ]
            for label, target_file, bad_content in cases:
                with self.subTest(case=label):
                    target_file.write_text(bad_content, encoding="utf-8", newline="\n")
                    with out_log.open("w", encoding="utf-8") as logf:
                        res_bad = subprocess.run(
                            [
                                sys.executable,
                                "-O",
                                "-B",
                                "-c",
                                "import pathlib, runpy; m = runpy.run_path('网页源码/生成网页.py'); m['write_index'](pathlib.Path('.'))",
                            ],
                            cwd=tmp_dir,
                            stdin=subprocess.DEVNULL,
                            stdout=logf,
                            stderr=logf,
                        )
                    self.assertNotEqual(res_bad.returncode, 0, f"{label} should fail under python -O -B")
                    self.assertEqual((tmp_dir / "index.html").read_bytes(), original_index)
                    target_file.write_text(
                        orig_manual if target_file == manual_path else orig_tpl if target_file == tpl_path else orig_p02,
                        encoding="utf-8",
                        newline="\n",
                    )

            # Atomic write_index() failure must preserve original index.html and clean temp files.
            idx_target = tmp_dir / "index.html"
            idx_target.write_text("SENTINEL_HTML\n", encoding="utf-8", newline="\n")
            with mock.patch("os.replace", side_effect=OSError("simulated replace error")):
                with self.assertRaises(OSError):
                    BUILD_MOD["write_index"](tmp_dir, idx_target)
            self.assertEqual(idx_target.read_text(encoding="utf-8"), "SENTINEL_HTML\n")
            leftover_tmps = [p.name for p in tmp_dir.iterdir() if p.name.startswith(".index.html.tmp.")]
            self.assertEqual(leftover_tmps, [])
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    def test_review03_boundary_changelog_order_and_release_rebinding(self):
        rev3 = (ROOT / "docs" / "archive" / "REVIEW-03.md").read_text(encoding="utf-8")
        self.assertIn("8663A5FD", rev3)
        self.assertIn("### 结论：**通过**", rev3)
        self.assertEqual([p.name for p in sorted(ROOT.glob("REVIEW*.md")) + sorted(ROOT.glob("AUDIT*.md"))], [])
        for name in ("AUDIT.md", "REVIEW.md", "REVIEW-02.md", "REVIEW-03.md"):
            self.assertTrue((ROOT / "docs" / "archive" / name).is_file(), f"Missing archived {name}")
        self.assertTrue((ROOT / "docs" / "tasks" / "T-0005-implementation-delivery-sync" / "REVIEW-001.md").is_file())

        changelog = (ROOT / "变更日志.md").read_text(encoding="utf-8")
        unreleased = changelog.split("## 历史轮次：", 1)[0]
        self.assertIn("docs/archive/REVIEW-03.md", unreleased)
        pos_t7 = unreleased.index("（`T-0007`）")
        pos_t6 = unreleased.index("（`T-0006`）")
        pos_t5 = unreleased.index("（`T-0005`）")
        pos_0129 = unreleased.index("网页步骤卡片右侧按钮文案由「填写提示词 ›」精简为「提示词 ›」")
        pos_t4 = unreleased.index("确立项目开源协议为 GNU GPL v3.0")
        self.assertTrue(pos_t7 < pos_t6 < pos_t5 < pos_0129 < pos_t4)

        p24 = (ROOT / "提示词" / "04-代码集成与发布" / "24-正式发布与授权执行.md").read_text(encoding="utf-8")
        p23 = (ROOT / "提示词" / "04-代码集成与发布" / "23-发布前检查与发布计划.md").read_text(encoding="utf-8")
        manual = (ROOT / "提示词逐项使用手册.md").read_text(encoding="utf-8")
        self.assertIn("最终候选再绑定门禁", p24)
        self.assertIn("严禁凭旧提交授权直接外发未经最终核验的改版产物", p24)
        self.assertIn("新提交或新产物 `B`", p23)
        self.assertIn("重新绑定最终提交 SHA 与产物哈希", manual)

    def test_prompts_format_placeholders_and_common_constraints(self):
        prompt_files = sorted((ROOT / "提示词").rglob("*.md"))
        self.assertEqual(len(prompt_files), 34)
        seen_numbers = []
        constraint_blocks = set()
        for p in prompt_files:
            n = int(p.name[:2])
            seen_numbers.append(n)
            text = p.read_text(encoding="utf-8")
            inputs = BUILD_MOD["validate_prompt_text"](n, text, p)
            if n != 1:
                self.assertTrue(inputs, f"Expected input fields in {p}")

            marker = "## 通用执行约束（适用于本任务）"
            self.assertIn(marker, text, f"Missing common constraints in {p}")
            constraint_blocks.add(text[text.index(marker) :])

        self.assertEqual(sorted(seen_numbers), list(range(1, 35)))
        self.assertEqual(
            len(constraint_blocks),
            1,
            "All 34 prompts must share identical ## 通用执行约束（适用于本任务） content",
        )
        shared_constraints = next(iter(constraint_blocks))
        self.assertIn("（以上内容如存在）", shared_constraints)
        self.assertIn("Git diff（如使用 Git）", shared_constraints)
        self.assertIn("docs/tasks/INDEX.md", shared_constraints)
        self.assertIn("docs/tasks/T-000N-<slug>/", shared_constraints)
        self.assertIn("IMPLEMENTATION-00N.md", shared_constraints)
        self.assertIn("不得仅通过聊天回复或更新 CHANGELOG 完成实施交付", shared_constraints)
        self.assertIn("也不替实施者编造实施报告", shared_constraints)
        self.assertIn("不同分支或 worktree 间不自动共享未提交记录", shared_constraints)

    def reply_guidance(self, text, source, heading="## 下一步建议"):
        pattern = rf"^{re.escape(heading)}[ \t]*$"
        self.assertEqual(len(re.findall(pattern, text, re.M)), 1, f"{source}: expected one {heading}")
        masked = BUILD_MOD["mask_fenced_code"](text, source)
        before, footer, _ = masked.partition("\n## 通用执行约束（适用于本任务）\n")
        self.assertTrue(footer, f"{source}: missing common constraints")
        match = re.search(pattern, before, re.M)
        self.assertIsNotNone(match, f"{source}: guidance must be visible before common constraints")
        block = before[match.end():].strip()
        self.assertTrue(block, f"{source}: empty guidance")
        self.assertNotRegex(block, r"(?m)^## ", f"{source}: guidance must end before common constraints")
        return block

    def test_next_step_guidance_core_routes(self):
        _, _, prompts = BUILD_MOD["build_page"](ROOT)
        by_number = {p["n"]: p for p in prompts}
        long_rule = by_number[1]
        self.assertEqual(long_rule["inputs"], [])
        long_block = self.reply_guidance(long_rule["text"], long_rule["path"], "## 6. 下一步建议")
        for phrase in ("随会话加载", "普通问答", "不代为执行", "AGENTS.md"):
            self.assertIn(phrase, long_block)
        expected_routes = {
            4: ("审计", "主开发 Agent"),
            10: ("待批", "独立审查 Agent", "IMPLEMENTATION"),
            17: ("独立审查 Agent", "IMPLEMENTATION"),
            18: ("主开发 Agent", "最终验收"),
            19: ("独立审查 Agent", "FIXES", "VERIFIED"),
            20: ("主开发 Agent", "最终验收"),
            21: ("最终验收", "归档", "授权"),
        }
        for n, expected in expected_routes.items():
            with self.subTest(prompt=n):
                p = by_number[n]
                block = self.reply_guidance(p["text"], p["path"])
                for phrase in expected:
                    self.assertIn(phrase, block)

    def test_next_step_guidance_for_every_action(self):
        actions = [p for p in BUILD_MOD["build_page"](ROOT)[2] if p["n"] != 1]
        self.assertEqual([p["n"] for p in actions], list(range(2, 35)))
        routes = set()
        for p in actions:
            with self.subTest(prompt=p["n"]):
                block = self.reply_guidance(p["text"], p["path"])
                paragraphs = block.split("\n\n")
                bridge = [part for part in paragraphs if "「下一步建议」" in part]
                self.assertEqual(len(bridge), 1, f"{p['path']}: expected one reply instruction")
                guard, separator, default = bridge[0].partition("仅在上述限制均不适用时")
                self.assertTrue(separator, f"{p['path']}: default suggestions must be conditional")
                for phrase in ("本轮结果或阻塞", "接手人", "必要材料", "不代为执行", "合并"):
                    self.assertIn(phrase, default)
                for phrase in ("明确不要建议", "固定格式", "停止", "跳过本节其余建议", "待确认事项", "换个标题"):
                    self.assertIn(phrase, guard)
                route = "\n\n".join(part for part in paragraphs if part not in bridge).strip()
                self.assertTrue(route, f"{p['path']}: missing task-specific guidance")
                self.assertNotIn(route, routes, f"{p['path']}: guidance duplicates another action")
                routes.add(route)

    def test_priority_notice_not_part_of_unfilled_markdown(self):
        _, _, prompts = BUILD_MOD["build_page"](ROOT)
        self.assertEqual(len(prompts), 34)
        for p in prompts:
            with self.subTest(prompt=p["n"]):
                self.assertNotIn("**本轮用户要求优先于模板默认流程和建议。**", p["text"],
                                 "Only assembled prompts with input should get the priority notice")

    def test_next_step_gate_leads_every_action_section(self):
        actions = [p for p in BUILD_MOD["build_page"](ROOT)[2] if p["n"] != 1]
        self.assertEqual([p["n"] for p in actions], list(range(2, 35)))
        for p in actions:
            with self.subTest(prompt=p["n"]):
                first = self.reply_guidance(p["text"], p["path"]).split("\n\n")[0]
                self.assertIn("先判断本轮是否需要建议", first, p["path"])
                self.assertIn("跳过本节其余建议", first, p["path"])

    def test_delivery_requirements_stay_outside_suggestion_section(self):
        path = next((ROOT / "提示词").rglob("17-*.md"))
        text = path.read_text(encoding="utf-8")
        before, marker, after = text.partition("\n## 下一步建议\n")
        self.assertTrue(marker, "17 must keep one suggestion section")
        self.assertIn("## 5. 交付与移交要求", before)
        for phrase in ("必须在交给独立审查者之前完成", "不得擅自发布、合并"):
            self.assertIn(phrase, before, "Delivery requirements belong before the suggestion gate")
        self.assertIn("先判断本轮是否需要建议", after.split("\n\n", 1)[0])

    def test_next_step_guidance_section_must_be_visible_and_unique(self):
        block = "## 下一步建议\n\n交给本轮负责角色。\n"
        footer = "\n## 通用执行约束（适用于本任务）\n\n约束\n"
        self.assertEqual(self.reply_guidance(block + footer, "visible"), "交给本轮负责角色。")
        for content in (footer, block + "\n" + block + footer, "```markdown\n" + block + "```\n" + footer,
                        footer + "\n" + block, "## 下一步建议\n\n" + footer):
            with self.subTest(text=content), self.assertRaises(AssertionError):
                self.reply_guidance(content, "invalid")

    def test_next_step_guidance_for_repository_work_without_a_prompt(self):
        rules = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        entry = re.search(r"(?m)^- \*\*任务回复收尾\*\*：(.+)$", rules)
        self.assertIsNotNone(entry, "Repository tasks must have guidance in the root instructions")
        for phrase in ("无论是否使用本库模板", "下一步建议", "普通问答", "中途进度", "不代为执行"):
            self.assertIn(phrase, entry[1])
        protocol = (ROOT / "docs" / "task-handoff.md").read_text(encoding="utf-8")
        _, marker, remaining = protocol.partition("\n### 本轮回复的下一步\n")
        self.assertTrue(marker, "Handoff protocol must explain the repository workflow")
        for phrase in ("待批版本", "独立审查 Agent", "主开发 Agent", "最终验收", "可访问"):
            self.assertIn(phrase, remaining)
        setup = next((ROOT / "提示词").rglob("07-*.md")).read_text(encoding="utf-8")
        self.assertRegex(setup, r"同类收尾[^\n]*新会话")

    def test_persistence_protocol_and_supporting_docs(self):
        p07 = next((ROOT / "提示词").rglob("07-*.md")).read_text(encoding="utf-8")
        for required in (
            "Phase 0",
            "Phase 1",
            "Phase 2",
            "Phase 3",
            "Phase 4",
            "Phase 5",
            "Phase 6",
            "稳定路径、原地归档",
            "docs/tasks/INDEX.md",
            "TASK.md",
            "SPEC-001.md",
            "PLAN-001.md",
            "IMPLEMENTATION-001.md",
            "IMPLEMENTATION-00N.md",
            "当前候选代码状态",
            "当前有效实施报告",
            "不得仅通过聊天回复或更新 `CHANGELOG` 完成实施交付",
            "REVIEW-001.md",
            "REPORT-001.md",
            "FIXES.md",
            "CHECKPOINT-001.md",
            "ACCEPTED",
            "NOT_MERGED",
            "NOT_RELEASED",
            "FIXED_PENDING_REVIEW",
            "轻量文档治理检查",
            "不同分支、worktree 或远程环境不会自动共享未提交文件",
        ):
            self.assertIn(required, p07, f"07 prompt missing protocol requirement: {required}")

        # Ensure prompts do not reference cross-template numbers inside instructions
        for p in sorted((ROOT / "提示词").rglob("*.md")):
            body = p.read_text(encoding="utf-8")
            self.assertNotRegex(
                body,
                r"(?:按|参考|见|转|回)\s*模板\s*\d{2}\b",
                f"Prompt {p.name} must remain self-contained without cross-template number reference",
            )

        tpl_doc = (ROOT / "配套文档" / "持久化任务文档模板.md").read_text(encoding="utf-8")
        for section in (
            "A2 · INDEX.md",
            "A3 · TASK.md",
            "A4 · SPEC-00N.md",
            "A5 · PLAN-00N.md",
            "A6 · PROGRESS.md",
            "A7 · DECISIONS.md",
            "A8 · IMPLEMENTATION-00N.md",
            "A9 · REVIEW-00N.md",
            "A10 · FIXES.md",
            "A11 · REPORT-00N.md",
            "A12 · checkpoints/CHECKPOINT-00N.md",
            "占位示例",
        ):
            self.assertIn(section, tpl_doc, f"Supporting template missing section: {section}")

        index_doc = (ROOT / "docs" / "tasks" / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("T-0001", index_doc)
        self.assertIn("T-0005", index_doc)
        self.assertIn("audit-remediation", index_doc)

    def test_implementation_report_protocol_consistency(self):
        by_num = {int(p.name[:2]): p.read_text(encoding="utf-8") for p in sorted((ROOT / "提示词").rglob("*.md"))}
        self.assertIn("实施成果必须持久化", by_num[1])
        self.assertIn("IMPLEMENTATION-001.md", by_num[8])
        self.assertIn("IMPLEMENTATION-001.md", by_num[10])
        self.assertIn("不得为了保存记录而擅自提交或推送代码", by_num[11])
        self.assertIn("历史实施报告（`IMPLEMENTATION-00N.md`）", by_num[13])
        self.assertIn("IMPLEMENTATION-001.md", by_num[17])
        self.assertIn("严禁独立审查者替实施者编造或代写实施报告", by_num[18])
        self.assertIn("不强制生成新版 `IMPLEMENTATION` 报告", by_num[19])
        self.assertIn("`REPORT` 不应替代实施阶段本应生成的 `IMPLEMENTATION` 实施记录", by_num[21])
        self.assertIn("IMPLEMENTATION-00N.md", by_num[29])
        self.assertIn("IMPLEMENTATION-00N.md", by_num[33])
        self.assertIn("若实施报告或文档显示已完成", by_num[34])
        self.assertIn("若代码已修改但实施记录尚未生成", by_num[34])

        manual = (ROOT / "提示词逐项使用手册.md").read_text(encoding="utf-8")
        self.assertNotIn("低风险无需独立审查时按需直接生成 `REPORT-001.md`", manual)
        for rel in ("README.md", "使用指南.md", "提示词逐项使用手册.md", "AGENTS.md", "docs/task-handoff.md"):
            self.assertIn("IMPLEMENTATION-00N", (ROOT / rel).read_text(encoding="utf-8"), f"{rel} missing IMPLEMENTATION-00N")

    def test_intuitive_agent_role_names(self):
        for rel in ("使用指南.md", "提示词逐项使用手册.md", "网页源码/场景数据.py", "网页源码/生成网页.py"):
            txt = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotRegex(txt, r"Agent\s*[AB]\b", f"Unclear Agent A/B label found in {rel}")
        for p in BUILD_MOD["build_page"](ROOT)[2]:
            self.assertNotRegex(p["role"], r"(?:Agent\s*[AB]|\b[AB]\b)", f"Unclear role in prompt {p['n']}")

    def test_prompt_validation_negative_cases(self):
        validate = BUILD_MOD["validate_prompt_text"]
        with self.assertRaises(AssertionError):
            validate(2, "正文无任务信息标题\n\n- 字段：【提示】\n", "missing_header")
        with self.assertRaises(AssertionError):
            validate(2, "## 本次任务信息\n\n- 字段：【提示】", "eof_without_newline")
        with self.assertRaises(AssertionError):
            validate(2, "## 本次任务信息\n\n- 字段：【提示】\n紧接正文无空行\n", "missing_blank_line")
        with self.assertRaises(AssertionError):
            validate(2, "## 本次任务信息\n\n- A：【1】\n- A：【2】\n\n正文\n", "duplicate_label")

    def test_prompt_fields_are_inside_the_only_task_information_block(self):
        validate = BUILD_MOD["validate_prompt_text"]
        block = "## 本次任务信息\n\n- 项目：【示例】\n\n"
        self.assertEqual(validate(2, block + "## 操作说明\n正文\n"), [{"label": "项目", "hint": "示例"}])
        for text in (
            "- 前置字段：【示例】\n\n" + block,
            block + "## 操作说明\n\n- 资料：【示例】\n",
            block + "## 本次任务信息\n\n- 资料：【示例】\n\n",
            "```markdown\n" + block + "```\n",
            " ~~~ markdown\n" + block + " ~~~~\n",
            "## 本次任务信息\n\n- 项目：【示例】\n- 项目 ：【示例】\n\n",
        ):
            with self.subTest(text=text), self.assertRaises(AssertionError):
                validate(2, text)

    def test_appendix_d_and_non_historical_template_references(self):
        tpl_doc = (ROOT / "配套文档" / "持久化任务文档模板.md").read_text(encoding="utf-8")
        appendix_d = tpl_doc[tpl_doc.index("# 附录 D") :]
        for expected in ("08/09", "模板 34", "模板 18", "模板 19", "模板 20", "模板 21"):
            self.assertIn(expected, appendix_d)
        for stale in ("06/11", "模板 22", "模板 14", "模板 15", "模板 16", "模板 17"):
            self.assertNotIn(stale, appendix_d)

        # Ensure non-historical docs do not reference stale old template numbers via `模板 XX`
        excluded = {"变更日志.md"}
        for md in sorted(ROOT.rglob("*.md")):
            rel = md.relative_to(ROOT).as_posix()
            if rel in excluded or rel.startswith(("docs/tasks/", "docs/archive/")):
                continue
            text = md.read_text(encoding="utf-8")
            self.assertNotRegex(
                text,
                r"按模板\s*(?:06/11|14|15|16|17|22)\b",
                f"Stale template reference found in {rel}",
            )

    def test_web_template_single_source_and_a11y(self):
        tpl = (WEB_SRC / "页面模板.html").read_text(encoding="utf-8")
        self.assertNotIn("const roles", tpl)
        self.assertNotIn("<strong>34</strong>", tpl)
        self.assertNotIn("<strong>7</strong>", tpl)
        self.assertNotIn("填写提示词", tpl)
        self.assertIn("btn('提示词 ›'", tpl)
        self.assertRegex(tpl, r'<div class="search-wrap">\s*<svg\b[^>]*\baria-hidden="true"')
        self.assertIn('id="clearFilters"', tpl)
        self.assertIn('.kind.optional', tpl)
        self.assertIn('--opt:', tpl)
        scenarios, prompts = BUILD_MOD["build_page"](ROOT)[1:]
        small = next(s for s in scenarios if s["id"] == "small")
        small_steps = [{"n": st["n"], "kind": st["kind"]} for st in small["steps"]]
        self.assertIn({"n": 18, "kind": "optional"}, small_steps)
        self.assertIn({"n": 19, "kind": "optional"}, small_steps)
        small_19 = next(st for st in small["steps"] if st["n"] == 19)
        self.assertRegex(small_19["note"], r"(?:返回|退回).*18")
        for s in scenarios:
            for st in s["steps"]:
                if st["n"] == 20:
                    self.assertRegex(
                        st["note"],
                        r"(?:返回|退回)\s*19",
                        f"Scenario {s['id']} step 20 must explain returning to 19 when failing",
                    )
        for p in prompts:
            self.assertTrue(p["role"], f"Prompt {p['n']} missing role")

    def test_scenarios_integrity(self):
        _, scenarios, _ = BUILD_MOD["build_page"](ROOT)
        ids = [s["id"] for s in scenarios]
        titles = [s["title"] for s in scenarios]
        self.assertEqual(len(set(ids)), len(ids), "Duplicate scenario IDs")
        self.assertEqual(len(set(titles)), len(titles), "Duplicate scenario titles")

        covered = set()
        for s in scenarios:
            steps = s["steps"]
            self.assertTrue(steps, f"Scenario {s['id']} has no steps")
            self.assertTrue(
                any(st["kind"] != "optional" for st in steps),
                f"Scenario {s['id']} has only optional steps",
            )
            step_nums = [st["n"] for st in steps]
            self.assertEqual(len(set(step_nums)), len(step_nums), f"Duplicate steps in {s['id']}")
            for n in step_nums:
                self.assertTrue(1 <= n <= 34, f"Invalid prompt number {n} in {s['id']}")
                covered.add(n)

        self.assertEqual(covered, set(range(1, 35)), "Not all 34 prompts appear in scenarios")

    def test_markdown_relative_links(self):
        broken, missing_defs = check_markdown_links(ROOT)
        self.assertEqual(broken, [], f"Broken relative links found: {broken}")
        self.assertEqual(missing_defs, [], f"Missing reference link definitions: {missing_defs}")

    def test_markdown_relative_links_edge_cases(self):
        parent = Path(tempfile.gettempdir()).resolve()
        outside = parent / f"vibe_outside_{os.getpid()}_{uuid.uuid4().hex[:8]}.md"
        tmp_dir = parent / f"vibe_links_{os.getpid()}_{uuid.uuid4().hex[:8]}"
        tmp_dir.mkdir()
        outside.write_text("# outside\n", encoding="utf-8")
        try:
            (tmp_dir / "target.md").write_text("# ok\n", encoding="utf-8")
            (tmp_dir / "ok.md").write_text(
                "  ```md\n[bad](missing.md)\n[badref][none]\n  ````\n"
                "Inline `regex [x](missing.md)` and `<target.md>`.\n"
                "[inline](<./target.md?v=1#L1> \"t\")\n[multiline][mref]\n\n"
                "[mref]:\n  target.md\n",
                encoding="utf-8",
            )
            self.assertEqual(check_markdown_links(tmp_dir), ([], []))

            for bad_name, content in (
                ("bad_inline.md", "[x](missing.md)\n"),
                ("bad_ref.md", "[x][missing]\n"),
                ("escape_root.md", f"[out](../{outside.name})\n"),
            ):
                bad_file = tmp_dir / bad_name
                bad_file.write_text(content, encoding="utf-8")
                broken, missing = check_markdown_links(tmp_dir)
                self.assertTrue(broken or missing, f"Expected failure for {bad_name}")
                bad_file.unlink()
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)
            outside.unlink(missing_ok=True)

    def test_doc_titles_match_manual(self):
        manual = (ROOT / "提示词逐项使用手册.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        guide = (ROOT / "使用指南.md").read_text(encoding="utf-8")

        manual_titles = {
            int(m[1]): m[2]
            for m in re.finditer(r"^### \[(\d{2}) · (.*?)\]\(", manual, re.M)
        }
        guide_titles = {
            int(m[1]): m[2]
            for m in re.finditer(r"^- \[(\d{2}) · (.*?)\]\(", guide, re.M)
        }
        self.assertEqual(len(manual_titles), 34)
        self.assertEqual(manual_titles, guide_titles)

        # README intentionally delegates per-scenario/per-prompt lookup to index.html and manual/guide.
        self.assertNotIn("## 按场景选择", readme)
        self.assertNotIn("## 完整模板目录", readme)
        self.assertIn("(index.html)", readme)
        self.assertIn("主开发 Agent", readme)
        self.assertIn("独立审查 Agent", readme)
        self.assertIn("REPORT-00N.md", readme)

    def test_readme_banner_and_usage_agent_structure(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        banner = "docs/assets/vibe-coding-sop-banner.webp"
        banner_line = readme.splitlines()[0]
        self.assertTrue(banner_line.startswith("[![Vibe Coding SOP Prompt"), "README must open with the linked banner image")
        self.assertIn("全生命周期 LLM 提示词库", banner_line)
        self.assertTrue(banner_line.endswith(f"]({banner})]({banner})"), "README must link the local banner asset")
        asset = ROOT / banner
        self.assertTrue(asset.is_file(), "README banner asset must exist")
        header = asset.read_bytes()[:12]
        self.assertEqual((header[:4], header[8:]), (b"RIFF", b"WEBP"))
        demo_link = (
            "[![在线体验](docs/assets/online-demo.svg)]"
            "(https://vikrant-aleph.github.io/Vibe-Coding-SOP-Prompt/)"
        )
        self.assertLess(readme.index(f"\n\n{demo_link}\n\n"), readme.index("[![GitHub Stars]"))
        self.assertRegex(
            readme,
            r"(?s)<details>\n<summary>查看典型项目目录</summary>\n.*?\n```text\nproject/\n.*?\n```\n\n</details>",
        )
        self.assertLess(
            readme.index("### 方法一：在线访问"),
            readme.index("### 方法二：本地打开"),
            "Online access must be the first usage method",
        )
        agents = readme[readme.index("## 三、需要配置几个 Agent"): readme.index("## 四、")]
        self.assertIn("至少需要两个角色", agents)
        self.assertIn("1 个主开发 Agent", agents)
        self.assertIn("1 个独立审查 Agent", agents)
        self.assertIn("按需", agents)

    def test_readme_uses_dynamic_github_badges(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        badge_urls = re.findall(r"!\[[^\]]*\]\((https://img\.shields\.io/[^)\s]+)\)", readme)
        repo = "Vikrant-Aleph/Vibe-Coding-SOP-Prompt"
        expected = (
            f"github/stars/{repo}",
            f"github/forks/{repo}",
            f"github/contributors/{repo}",
            f"github/last-commit/{repo}",
            f"github/license/{repo}",
            "website?url=https%3A%2F%2Fvikrant-aleph.github.io%2FVibe-Coding-SOP-Prompt%2F",
        )
        self.assertGreaterEqual(len(badge_urls), len(expected), "README should show social-proof badges")
        self.assertEqual(len(badge_urls), len(set(badge_urls)), "README badge URLs must be unique")
        for slug in expected:
            self.assertTrue(any(slug in url for url in badge_urls), f"Missing README badge: {slug}")
        for url in badge_urls:
            self.assertIn("style=flat-square", url, f"README badge style must stay consistent: {url}")
        self.assertNotIn("docs/assets/badges/", readme, "README must not reference removed static badges")

    def test_text_files_utf8_no_bom_and_lf(self):
        text_exts = {".md", ".py", ".html", ".mjs", ".js", ".yml", ".yaml", ".sha256"}
        for p in sorted(ROOT.rglob("*")):
            if p.is_file() and (
                p.suffix in text_exts
                or p.name in {".editorconfig", ".gitattributes", ".gitignore", "LICENSE"}
            ):
                raw = p.read_bytes()
                self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {p}")
                self.assertNotIn(b"\r", raw, f"Non-LF line ending found in {p}")
                raw.decode("utf-8")

    def test_web_sources_and_artifact_have_no_external_urls(self):
        targets = [*sorted(WEB_SRC.rglob("*")), ROOT / "index.html"]
        for p in targets:
            if p.is_file():
                txt = p.read_text(encoding="utf-8")
                urls = re.findall(r"https?://[^\s\)\"'>]+", txt)
                self.assertEqual(urls, [], f"Unexpected external URL in {p}: {urls}")

    def test_license_pages_and_no_local_user_paths(self):
        check_license_pages_and_paths(ROOT)

    def test_license_pages_and_paths_negative_cases(self):
        tmp_dir = Path(tempfile.gettempdir()).resolve() / f"vibe_pub_{os.getpid()}_{uuid.uuid4().hex[:8]}"
        tmp_dir.mkdir()
        try:
            for rel in (
                "LICENSE",
                ".nojekyll",
                ".gitignore",
                "授权说明.md",
                "README.md",
                "AGENTS.md",
                "贡献指南.md",
                "网页部署说明.md",
                "变更日志.md",
                "docs/engineering.md",
                "index.html",
                "tests/test_repo_baseline.py",
            ):
                dst = tmp_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / rel, dst)
            check_license_pages_and_paths(tmp_dir)

            drive_sample = "C" + chr(58) + r"\Program Files\tool\bin"
            unix_sample = "/Users/" + "example_user/repo"
            linux_sample = "/home/" + "example_user/repo"
            unc_sample = ("\\" * 2) + "fileserver" + chr(92) + "share" + chr(92) + "secret"
            acl_sample = "acl-backup-" + "0123456789abcdef.ps1"

            for rel, payload in (
                ("README.md", drive_sample),
                ("README.md", unix_sample),
                ("README.md", linux_sample),
                ("README.md", unc_sample),
                (".gitignore", acl_sample),
                ("tests/test_repo_baseline.py", "# " + drive_sample),
                ("变更日志.md", "## 未发布\n\n- 正式开源许可证仍待维护者指定\n"),
            ):
                target = tmp_dir / rel
                orig = target.read_text(encoding="utf-8")
                target.write_text(payload if rel == "变更日志.md" else orig + "\n" + payload + "\n", encoding="utf-8")
                with self.subTest(rel=rel, payload=payload), self.assertRaises(AssertionError):
                    check_license_pages_and_paths(tmp_dir)
                target.write_text(orig, encoding="utf-8")
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
