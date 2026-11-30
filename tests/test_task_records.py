"""Structure-only checks for the task ledger, not approval or acceptance checks."""

import re
import shutil
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote
from uuid import uuid4


TASKS = Path(__file__).resolve().parents[1] / "docs" / "tasks"
FIRST_STRICT = 3
FIRST_IMPL_STRICT = 5
COLUMNS = "任务 ID|任务名称|类型|状态|集成 / 发布|任务入口|负责角色|说明".split("|")
LIFECYCLE = "PLANNING PENDING_APPROVAL IN_PROGRESS BLOCKED IN_REVIEW ACCEPTED DONE CANCELLED".split()
INTEGRATION = ("NOT_MERGED", "MERGED")
RELEASE = ("NOT_RELEASED", "RELEASED")

# Only the Markdown forms used by this ledger, not a general Markdown parser.
DEST = r'(?:<([^<>\n]+)>|([^\s<>()]+))'
TITLE = r'''(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?'''
INLINE = re.compile(r"\([ \t]*" + DEST + TITLE + r"[ \t]*\)")
REFERENCE = re.compile(r"^ {0,3}\[([^\]\n]+)\]:[ \t]*\n?[ \t]*" + DEST + TITLE + r"[ \t]*$", re.M)
# Skip complete comments and line fences (including indentation and longer closing markers).
NON_RECORD = re.compile(r"(?ms)<!--.*?(?:-->|\Z)|^ {0,3}((`|~)\2{2,})[^\n]*\n.*?(?:^ {0,3}\1\2*[ \t]*(?=\n|\Z)|\Z)")


def body(path):
    return NON_RECORD.sub(" ", path.read_text(encoding="utf-8"))


def label_key(label):
    return " ".join(label.casefold().split())


def link(value, text):
    """Return (label, local destination, remainder) for a leading Markdown link."""
    label = re.match(r"\[([^\]]+)\]", value)
    if not label:
        return None
    rest = value[label.end():]
    inline = INLINE.match(rest)
    if inline:
        target = inline[1] or inline[2]
        rest = rest[inline.end():]
    else:
        ref = re.match(r"\[([^\]]*)\]", rest)
        key = label_key((ref[1] if ref else "") or label[1])
        target = next((m[2] or m[3] for m in REFERENCE.finditer(text) if label_key(m[1]) == key), None)
        if target is None:
            return None
        if ref:
            rest = rest[ref.end():]
    path = unquote(re.split(r"[#?]", target, maxsplit=1)[0]).removeprefix("./")
    return label[1], path, rest


def cells(line):
    line = line.strip()
    if line.startswith("|"):
        return [part.strip() for part in re.split(r"(?<!\\)\|", line[1:].removesuffix("|"))]
    return []


def split_value(value):
    # Status/filename may use a code span and may be followed by an annotation.
    token = re.fullmatch(r"(?:`([^`]+)`|([^`\s（(。；;：:，,]+))(.*)", value)
    return (token[1] or token[2], token[3]) if token else ("", value)


class TaskRecordTests(unittest.TestCase):
    def field(self, text, name, source):
        values = re.findall(rf"^- {name}：[ \t]*(.*)$", text, re.M)
        self.assertEqual(len(values), 1, f"{source}: expected exactly one '{name}' field")
        return values[0].strip()

    def status(self, value, choices, source):
        token, rest = split_value(value)
        self.assertIn(token, choices, f"{source}: invalid status {value!r}; must be {'/'.join(choices)}")
        self.assertRegex(rest, r"^[ \t]*(?:(?:（[^（）\n]*）|\([^()\n]*\))[ \t]*)?。?$",
                         f"{source}: expected exactly one status and optional parenthetical note")
        return token

    def version(self, text, field, kind, source, *, plain=False):
        value = self.field(text, field, source)
        target = link(value, text)
        if target:
            label, name, rest = target
            shown = label.strip("`")
            if re.fullmatch(r"(?:SPEC|PLAN|IMPLEMENTATION)-[0-9]+\.md", shown):
                self.assertEqual(shown, name, f"{source}: '{field}' label and destination differ")
        else:
            name, rest = split_value(value)
        self.assertRegex(rest, r"^\s*(?:$|[（(。；;：:])", f"{source}: '{field}' must name one version")
        if not target and not plain and name == "无":
            return None
        self.assertRegex(name, rf"^{kind}-(?!0+\.md$)[0-9]{{3,}}\.md$", f"{source}: '{field}' must target a local {kind} version")
        return name

    def check_task(self, entry, row, index, number=FIRST_STRICT):
        self.assertTrue(entry.is_file(), f"{entry}: missing task entry")
        self.assertTrue(entry.with_name("PROGRESS.md").is_file(), f"{entry}: missing PROGRESS.md")
        task = body(entry)
        progress = self.field(task, "当前进度", entry)
        linked = link(progress, task)
        name, rest = linked[1:] if linked else split_value(progress)
        self.assertEqual(name, "PROGRESS.md", f"{entry}: 当前进度 must point to local PROGRESS.md")
        self.assertRegex(rest, r"^\s*(?:$|[（(。])", f"{entry}: 当前进度 must point to one record")
        summaries = [row[3], *re.split(r"\s*/\s*", row[4], maxsplit=1)]
        self.assertEqual(len(summaries), 3, f"{index}: {row[0]} must summarize integration and release")
        for field, summary, choices in zip(
            ("生命周期状态", "集成状态", "发布状态"), summaries, (LIFECYCLE, INTEGRATION, RELEASE)
        ):
            actual = self.status(self.field(task, field, entry), choices, f"{entry} {field}")
            indexed = self.status(summary, choices, f"{index} {row[0]} {field}")
            self.assertEqual(actual, indexed, f"{entry}: '{field}' differs from INDEX.md")

        spec = self.version(task, "当前有效需求", "SPEC", entry)
        plan = self.version(task, "当前有效计划", "PLAN", entry)
        for name in (spec, plan):
            if name:
                path = entry.with_name(name)
                self.assertTrue(path.is_file(), f"{entry}: missing pointed-to {name}")
                self.status(self.field(body(path), "状态", path), ("APPROVED",), f"{entry}: effective {name}")
        if plan:
            path = entry.with_name(plan)
            self.assertIsNotNone(spec, f"{entry}: effective PLAN requires an effective SPEC")
            related = self.version(body(path), "关联需求", "SPEC", path, plain=True)
            self.assertEqual(related, spec, f"{path}: 关联需求 differs from effective SPEC")
        if number >= FIRST_IMPL_STRICT:
            candidate = self.field(task, "当前候选代码状态", entry)
            self.assertTrue(candidate, f"{entry}: 当前候选代码状态 must not be empty")
            impl = self.version(task, "当前有效实施报告", "IMPLEMENTATION", entry)
            if impl:
                impl_path = entry.with_name(impl)
                self.assertTrue(impl_path.is_file(), f"{entry}: missing pointed-to {impl}")
                impl_text = body(impl_path)
                self.assertTrue(self.field(impl_text, "任务 ID", impl_path), f"{impl_path}: missing 任务 ID")
                self.assertTrue(self.field(impl_text, "报告编号", impl_path), f"{impl_path}: missing 报告编号")

    def check_records(self, tasks):
        index = tasks / "INDEX.md"
        text = body(index)
        rows = [cells(line) for line in text.splitlines()]
        self.assertEqual(rows.count(COLUMNS), 1, f"{index}: expected one numbered task table")
        start = rows.index(COLUMNS)
        seen = set()
        registered = set()
        for row in rows[start + 2:]:
            if not row:
                break
            self.assertEqual(len(row), len(COLUMNS), f"{index}: wrong column count in {row}")
            task_id = row[0].strip("`")
            match = re.fullmatch(r"T-([0-9]+)", task_id)
            self.assertIsNotNone(match, f"{index}: invalid task ID {row[0]!r}")
            number = int(match[1])
            self.assertTrue(number > 0 and task_id == f"T-{number:04d}", f"{index}: invalid task ID {task_id}")
            self.assertNotIn(number, seen, f"{index}: duplicate task ID {task_id}")
            seen.add(number)
            if number < FIRST_STRICT:
                continue
            target = link(row[5], text)
            self.assertIsNotNone(target, f"{index}: {task_id} needs a Markdown entry link")
            _, rel, rest = target
            self.assertFalse(rest.strip(), f"{index}: {task_id} needs one entry link")
            self.assertRegex(rel, rf"^{task_id}-[a-z0-9]+(?:-[a-z0-9]+)*/TASK\.md$",
                             f"{index}: wrong entry path for {task_id}")
            entry = tasks / rel
            registered.add(entry.parent.name)
            self.check_task(entry, row, index, number=number)

        # Detect missing rows (including parallel directories claiming the same ID).
        actual = {path.name for path in tasks.iterdir() if path.is_dir()
                  and (m := re.match(r"T-([0-9]+)-", path.name)) and int(m[1]) >= FIRST_STRICT}
        self.assertEqual(actual, registered, f"{index}: numbered task directories must match INDEX.md")
        next_id = self.field(text, "下一个可分配任务编号", index).strip("`")
        self.assertEqual(next_id, f"T-{max(seen, default=0) + 1:04d}", f"{index}: wrong next task ID")

    def test_repository_task_records(self):
        self.check_records(TASKS)

    def fixture(self):
        # Match the baseline's mkdir approach: private 0700 temp dirs can be
        # inaccessible to the restricted Windows test process.
        tasks = Path(tempfile.gettempdir()) / f"task_records_{uuid4().hex}"
        tasks.mkdir()
        self.addCleanup(shutil.rmtree, tasks)
        task = tasks / "T-0003-example"
        task.mkdir()
        row = "| `T-0003` | 示例 | governance | `IN_PROGRESS` | `NOT_MERGED` / `NOT_RELEASED` | [入口][t] | 示例 | 无 |\n"
        historical = "| `T-0002` | 历史示例 | audit | 原始状态 | 原始摘要 | 原始入口 | 示例 | 无 |\n"
        files = {
            tasks / "INDEX.md": (
                "- 下一个可分配任务编号：`T-0004`\n\n| " + " | ".join(COLUMNS) + " |\n"
                + "| --- " * len(COLUMNS) + "|\n" + historical + row + "\n[t]: <T-0003-example/TASK.md>\n"
            ),
            task / "TASK.md": (
                "- 生命周期状态：IN_PROGRESS\n- 当前有效需求：[SPEC-001.md][spec]\n"
                "- 当前有效计划：[PLAN-001.md](PLAN-001.md)\n- 集成状态：NOT_MERGED\n"
                "- 发布状态：NOT_RELEASED\n- 当前进度：PROGRESS.md\n\n[spec]: <SPEC-001.md>\n"
            ),
            task / "SPEC-001.md": "- 状态：APPROVED（示例）\n",
            task / "SPEC-002.md": "- 状态：PENDING_APPROVAL\n",
            task / "PLAN-001.md": "- 状态：APPROVED\n- 关联需求：SPEC-001.md\n",
            task / "PLAN-002.md": "- 状态：DRAFT\n",
            task / "PROGRESS.md": "# 示例进度\n",
        }
        for path, text in files.items():
            path.write_text(text, encoding="utf-8", newline="\n")
        return tasks, task, row

    def test_older_effective_versions_need_not_be_latest(self):
        tasks, task, _ = self.fixture()
        self.check_records(tasks)
        plan = task / "PLAN-001.md"
        plan.write_text("- 状态：APPROVED\n- 关联需求：[示例][spec]\n\n[spec]:\n  ./SPEC-001.md\n", encoding="utf-8")
        index = tasks / "INDEX.md"
        index.write_text(body(index).replace("[入口][t]", '[入口](<./T-0003-example/TASK.md> "示例")'),
                         encoding="utf-8")
        self.check_records(tasks)

        entry = task / "TASK.md"
        initial = body(entry)
        entry.write_text(initial.replace("[SPEC-001.md][spec]", "SPEC-001.md").replace(
            "[PLAN-001.md](PLAN-001.md)", "[已批准计划](PLAN-001.md)"), encoding="utf-8")
        self.check_records(tasks)
        entry.write_text(initial + "\n  ```markdown\n- 生命周期状态：DONE\n  ````\n", encoding="utf-8")
        self.check_records(tasks)
        entry.write_text(initial.replace("[SPEC-001.md][spec]", "无").replace(
            "[PLAN-001.md](PLAN-001.md)", "无（尚待批准）"), encoding="utf-8")
        self.check_records(tasks)

    def test_conflicting_pointers_or_unapproved_versions_fail(self):
        for name, old, new, reason in (
            ("TASK.md", "<SPEC-001.md>", "<SPEC-002.md>", "label and destination differ"),
            ("TASK.md", "SPEC-001.md", "SPEC-002.md", "must be APPROVED"),
            ("TASK.md", "PLAN-001.md", "PLAN-002.md", "must be APPROVED"),
            ("TASK.md", "[SPEC-001.md][spec]", "无", "requires an effective SPEC"),
            ("TASK.md", "- 当前有效需求：", "- 当前有效需求：无\n- 当前有效需求：", "exactly one"),
            ("PLAN-001.md", "SPEC-001.md", "SPEC-002.md", "differs from effective SPEC"),
            ("PLAN-001.md", "SPEC-001.md", "SPEC-001.md, SPEC-002.md", "must name one version"),
            ("SPEC-001.md", "- 状态：APPROVED（示例）", "<!--\n- 状态：APPROVED（示例）\n-->", "exactly one '状态'"),
            ("SPEC-001.md", "- 状态：APPROVED（示例）", "  ~~~md\n- 状态：APPROVED\n  ~~~~", "exactly one '状态'"),
            ("SPEC-001.md", "APPROVED（示例）", "APPROVED DRAFT", "exactly one status"),
            ("TASK.md", "生命周期状态：IN_PROGRESS", "生命周期状态：`IN_PROGRESS` DONE", "exactly one status"),
            ("TASK.md", "- 当前进度：PROGRESS.md\n", "", "exactly one '当前进度'"),
            ("TASK.md", "- 当前进度：PROGRESS.md", "- 当前进度：[进度](SPEC-001.md)", "当前进度 must point"),
        ):
            with self.subTest(name=name, new=new):
                tasks, task, _ = self.fixture()
                path = task / name
                path.write_text(body(path).replace(old, new), encoding="utf-8")
                with self.assertRaisesRegex(AssertionError, reason):
                    self.check_records(tasks)

    def test_index_identity_summary_and_sequence_failures(self):
        for old, new, reason in (
            ("T-0003`", "T-003`", "invalid task ID"),
            ("T-0003-example/TASK.md", "T-0004-example/TASK.md", "wrong entry path"),
            ("`IN_PROGRESS`", "`PLANNING`", "生命周期状态.*differs"),
            ("`NOT_MERGED`", "`MERGED`", "集成状态.*differs"),
            ("`NOT_RELEASED`", "`RELEASED`", "发布状态.*differs"),
            ("`T-0004`", "`T-0003`", "wrong next task ID"),
            (None, None, "duplicate task ID"),
        ):
            with self.subTest(reason=reason):
                tasks, _, row = self.fixture()
                index = tasks / "INDEX.md"
                index.write_text(body(index).replace(old or row, new or row * 2), encoding="utf-8")
                with self.assertRaisesRegex(AssertionError, reason):
                    self.check_records(tasks)

    def test_progress_record_is_required(self):
        tasks, task, _ = self.fixture()
        (task / "PROGRESS.md").unlink()
        with self.assertRaisesRegex(AssertionError, "missing PROGRESS.md"):
            self.check_records(tasks)

    def test_t0005_implementation_pointer_and_non_latest_valid_report(self):
        tasks = Path(tempfile.gettempdir()) / f"task_impl_{uuid4().hex}"
        tasks.mkdir()
        self.addCleanup(shutil.rmtree, tasks)
        task = tasks / "T-0005-example"
        task.mkdir()
        row = "| `T-0005` | 实施交付 | governance | `IN_REVIEW` | `NOT_MERGED` / `NOT_RELEASED` | [入口][t5] | 主开发 | 无 |\n"
        (tasks / "INDEX.md").write_text(
            "- 下一个可分配任务编号：`T-0006`\n\n| " + " | ".join(COLUMNS) + " |\n"
            + "| --- " * len(COLUMNS) + "|\n" + row + "\n[t5]: <T-0005-example/TASK.md>\n",
            encoding="utf-8",
            newline="\n",
        )
        base_task = (
            "- 生命周期状态：IN_REVIEW\n"
            "- 当前有效需求：SPEC-001.md\n"
            "- 当前有效计划：PLAN-001.md\n"
            "- 当前候选代码状态：本地工作区候选状态\n"
            "- 当前有效实施报告：[IMPLEMENTATION-001.md][impl]\n"
            "- 集成状态：NOT_MERGED\n"
            "- 发布状态：NOT_RELEASED\n"
            "- 当前进度：PROGRESS.md\n\n"
            "[impl]: <IMPLEMENTATION-001.md>\n"
        )
        (task / "TASK.md").write_text(base_task, encoding="utf-8", newline="\n")
        (task / "SPEC-001.md").write_text("- 状态：APPROVED\n", encoding="utf-8", newline="\n")
        (task / "PLAN-001.md").write_text("- 状态：APPROVED\n- 关联需求：SPEC-001.md\n", encoding="utf-8", newline="\n")
        (task / "PROGRESS.md").write_text("# 进度\n", encoding="utf-8", newline="\n")
        (task / "IMPLEMENTATION-001.md").write_text("- 任务 ID：T-0005\n- 报告编号：IMPLEMENTATION-001\n", encoding="utf-8", newline="\n")
        # Higher numbered draft/superseded file does not override pointed IMPLEMENTATION-001.md.
        (task / "IMPLEMENTATION-002.md").write_text("- 任务 ID：T-0005\n- 报告编号：IMPLEMENTATION-002\n", encoding="utf-8", newline="\n")
        self.check_records(tasks)

        # Unset implementation report ("无") with parenthetical note is also valid before delivery.
        (task / "TASK.md").write_text(base_task.replace("[IMPLEMENTATION-001.md][impl]", "无（待生成）"), encoding="utf-8", newline="\n")
        self.check_records(tasks)

        for old, new, reason in (
            ("本地工作区候选状态", "", "must not be empty"),
            ("- 当前候选代码状态：本地工作区候选状态\n", "", "expected exactly one '当前候选代码状态'"),
            ("- 当前有效实施报告：[IMPLEMENTATION-001.md][impl]\n", "", "expected exactly one '当前有效实施报告'"),
            ("IMPLEMENTATION-001.md", "IMPLEMENTATION-003.md", "missing pointed-to IMPLEMENTATION-003.md"),
            ("[IMPLEMENTATION-001.md][impl]", "[IMPLEMENTATION-002.md][impl]", "label and destination differ"),
        ):
            with self.subTest(reason=reason):
                (task / "TASK.md").write_text(base_task.replace(old, new), encoding="utf-8", newline="\n")
                with self.assertRaisesRegex(AssertionError, reason):
                    self.check_records(tasks)
