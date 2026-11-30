from pathlib import Path
import json
import os
import re
import runpy
import uuid

ROLE_LABELS = {
    1: '项目负责人 · 所有 Agent 共同遵守',
    2: '你 + 主开发 Agent',
    3: '主开发 Agent',
    4: '主开发 / 独立审查 Agent',
    5: '主开发 Agent',
    6: '主开发 / 独立审查 Agent · 你决策',
    7: '主开发 Agent',
    8: '你授权 · 主开发 Agent 执行',
    9: '主开发 Agent',
    10: '主开发 Agent',
    11: '主开发 Agent',
    12: '主开发 Agent · 你体验',
    13: '主开发 Agent · 你确认',
    14: '主开发 Agent',
    15: '你 + 主开发 Agent',
    16: '主开发 / 独立审查 Agent',
    17: '主开发 Agent',
    18: '独立审查 Agent',
    19: '主开发 Agent',
    20: '独立审查 Agent · 复审',
    21: '你 + 主开发 / 独立审查 Agent',
    22: '主开发 Agent',
    23: '主开发 Agent · 独立审查按需复核',
    24: '你授权 · 主开发 Agent 执行',
    25: '主开发 Agent · 你定优先级',
    26: '主开发 Agent',
    27: '优先独立审查 Agent',
    28: '主开发 Agent · 独立审查按需复核',
    29: '主开发 Agent 实施 · 独立审查 Agent 审查',
    30: '主开发 Agent / 独立诊断者',
    31: '主开发 Agent / 安全审查者',
    32: '优先独立审查 Agent / 新会话',
    33: '当前 Agent',
    34: '接手 Agent',
}

MANUAL_FIELD_MAP = [
    ('scene', '具体使用场景'),
    ('method', '使用方法'),
    ('example', '可以这样启动'),
    ('output', '产出与下一步'),
    ('boundary', '使用边界'),
]


def _line_of_offset(text: str, pos: int) -> int:
    return text.count('\n', 0, pos) + 1


def mask_fenced_code(text: str, source: str | Path = '<prompt>') -> str:
    """Keep line boundaries without treating fenced examples as task fields."""
    fence_char = ''
    fence_len = 0
    fence_start_line = 0
    lines = []
    for lineno, line in enumerate(text.split('\n'), start=1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence_char:
            lines.append(' ')
            if (
                marker
                and marker[1][0] == fence_char
                and len(marker[1]) >= fence_len
                and not marker[2].strip()
            ):
                fence_char = ''
                fence_len = 0
                fence_start_line = 0
        elif marker and not (marker[1][0] == '`' and '`' in marker[2]):
            fence_char = marker[1][0]
            fence_len = len(marker[1])
            fence_start_line = lineno
            lines.append(' ')
        else:
            lines.append(line)
    if fence_char:
        raise AssertionError(
            f'{source}: 第 {fence_start_line} 行的代码块围栏 `{fence_char * fence_len}` 未闭合'
        )
    return '\n'.join(lines)


def validate_prompt_text(n: int, text: str, source: str | Path = '<prompt>') -> list[dict[str, str]]:
    if text.startswith('# ') or '> 适用场景：' in text or '> 默认授权：' in text:
        raise AssertionError(
            f'{source}: 正文不得以 # 标题或适用场景/默认授权标签开头'
        )

    masked = mask_fenced_code(text, source)
    raw_brackets = list(re.finditer(r'【[^】]*】', text))
    masked_brackets = list(re.finditer(r'【[^】]*】', masked))
    if len(raw_brackets) != len(masked_brackets):
        masked_lines = masked.split('\n')
        for m in raw_brackets:
            lineno = _line_of_offset(text, m.start())
            if masked_lines[lineno - 1] == ' ':
                raise AssertionError(
                    f'{source}: 第 {lineno} 行的代码块围栏内不得包含 `【...】` 占位符'
                )
        raise AssertionError(f'{source}: 代码块围栏与 `【...】` 占位符作用域不一致')

    field_re = re.compile(r'^- ([^：\n]+)：【([^】\n]+)】$', re.M)
    field_matches = list(field_re.finditer(masked))
    inputs = [dict(label=m[1], hint=m[2]) for m in field_matches]
    if len(inputs) != len(masked_brackets):
        valid_spans = [m.span() for m in field_matches]
        for m in masked_brackets:
            pos = m.start()
            if not any(s <= pos <= e for s, e in valid_spans):
                lineno = _line_of_offset(masked, pos)
                bad_line = masked.split('\n')[lineno - 1]
                raise AssertionError(
                    f'{source}: 第 {lineno} 行存在未按 `- 字段：【提示】` 单行格式编写的占位符: {bad_line}'
                )
        raise AssertionError(f'{source}: 存在未按 `- 字段：【提示】` 格式编写的占位符')

    seen_labels: set[str] = set()
    for m in field_matches:
        label = m[1]
        lineno = _line_of_offset(masked, m.start())
        if label != label.strip():
            raise AssertionError(f'{source}: 第 {lineno} 行输入字段名 `{label}` 不得首尾留空')
        if label in seen_labels:
            raise AssertionError(f'{source}: 第 {lineno} 行输入字段名 `{label}` 重复')
        seen_labels.add(label)

    if n != 1:
        raw_headers = list(re.finditer(r'^## 本次任务信息[ \t]*$', text, re.M))
        masked_headers = list(re.finditer(r'^## 本次任务信息[ \t]*$', masked, re.M))
        if len(raw_headers) != len(masked_headers):
            raise AssertionError(f'{source}: `## 本次任务信息` 二级标题不得放在代码块围栏内')
        if len(masked_headers) != 1:
            raise AssertionError(
                f'{source}: 必须有且只有一个 `## 本次任务信息` 二级标题（当前 {len(masked_headers)} 个）'
            )
        block = re.search(
            r'^## 本次任务信息\n\n((?:- [^：\n]+：【[^】\n]+】\n)+)\n',
            masked,
            re.M,
        )
        if block is None:
            header_line = _line_of_offset(masked, masked_headers[0].start())
            raise AssertionError(
                f'{source}: 第 {header_line} 行 `## 本次任务信息` 字段块必须位于围栏外，使用标准字段行并前后留空行'
            )
        if block[1].count('\n') != len(inputs):
            block_start, block_end = block.span(1)
            for m in field_matches:
                if not (block_start <= m.start() < block_end):
                    lineno = _line_of_offset(masked, m.start())
                    raise AssertionError(
                        f'{source}: 第 {lineno} 行输入字段 `{m[1]}` 位于 `## 本次任务信息` 字段块外'
                    )
            raise AssertionError(f'{source}: 输入字段必须全部位于 `## 本次任务信息` 字段块内')
    return inputs


def build_page(root: Path | None = None) -> tuple[str, list[dict], list[dict]]:
    if root is None:
        root = Path(__file__).resolve().parents[1]
    base = root / '网页源码'
    scenarios = runpy.run_path(str(base / '场景数据.py'))['get_scenarios']()
    if not scenarios:
        raise ValueError('场景数据.py 返回的场景列表不能为空')
    for s in scenarios:
        steps = s.get('steps') or []
        if not steps:
            raise ValueError(f"场景 {s.get('id')} 缺少步骤")
        for x in steps:
            if not (1 <= x['n'] <= 34):
                raise ValueError(f"场景 {s.get('id')} 引用了非法模板编号: {x['n']}")

    manual = (root / '提示词逐项使用手册.md').read_text(encoding='utf-8')
    meta: dict[int, dict[str, str]] = {}
    titles: dict[int, str] = {}
    pattern = re.compile(
        r'^### \[(\d{2}) · (.*?)\]\([^\n]+\)\n([\s\S]*?)(?=^### \[(\d{2}) · |^## |\Z)',
        re.M,
    )
    for m in pattern.finditer(manual):
        num = int(m[1])
        if num in titles:
            raise ValueError(f'提示词逐项使用手册.md 存在重复编号条目: {num:02d}')
        titles[num] = m[2]
        meta[num] = dict(re.findall(r'^\*\*(.+?)：\*\*[ \t]*([^\n]*)$', m[3], re.M))

    if set(titles) != set(range(1, 35)):
        missing = sorted(set(range(1, 35)) - set(titles))
        extra = sorted(set(titles) - set(range(1, 35)))
        raise ValueError(f'提示词逐项使用手册.md 编号条目不完整（缺失: {missing}，多余: {extra}）')

    if set(ROLE_LABELS) != set(range(1, 35)) or any(not v.strip() for v in ROLE_LABELS.values()):
        raise ValueError('ROLE_LABELS 必须完整且非空覆盖 1..34 号模板')

    prompts = []
    seen_prompt_nums: set[int] = set()
    for p in sorted((root / '提示词').rglob('*.md')):
        n = int(p.name[:2])
        if n in seen_prompt_nums:
            raise ValueError(f'{p}: 存在重复模板编号 {n:02d}')
        seen_prompt_nums.add(n)
        text = p.read_text(encoding='utf-8')
        title = titles[n]
        entry_meta = meta.get(n, {})
        fields: dict[str, str] = {}
        for k, v in MANUAL_FIELD_MAP:
            val = entry_meta.get(v, '').strip()
            if not val:
                raise ValueError(f'提示词逐项使用手册.md 第 {n:02d} 条缺少或为空字段: {v}')
            fields[k] = val
        inputs = validate_prompt_text(n, text, p)
        prompts.append(
            dict(
                n=n,
                title=title,
                path=p.relative_to(root).as_posix(),
                stage=p.parent.name[3:],
                role=ROLE_LABELS[n],
                text=text,
                inputs=inputs,
                **fields,
            )
        )
    prompts.sort(key=lambda p: p['n'])
    if [p['n'] for p in prompts] != list(range(1, 35)):
        raise ValueError(f"提示词文件编号必须为 01..34，当前为 {[p['n'] for p in prompts]}")

    data = json.dumps(dict(scenarios=scenarios, prompts=prompts), ensure_ascii=False).replace('</', '<\\/')
    template_html = (base / '页面模板.html').read_text(encoding='utf-8')
    placeholder = '/*__DATA__*/'
    marker_count = template_html.count(placeholder)
    if marker_count != 1:
        raise ValueError(f'页面模板.html 必须包含且仅包含 1 处 {placeholder} 占位符（当前 {marker_count} 处）')
    page = template_html.replace(placeholder, data)
    return page, scenarios, prompts


def write_index(root: Path | None = None, output_path: Path | None = None) -> tuple[str, list[dict], list[dict]]:
    if root is None:
        root = Path(__file__).resolve().parents[1]
    page, scenarios, prompts = build_page(root)
    target = output_path or (root / 'index.html')
    tmp_path = target.parent / f'.{target.name}.tmp.{os.getpid()}.{uuid.uuid4().hex[:8]}'
    temp_file = tmp_path.open('x', encoding='utf-8', newline='\n')
    try:
        with temp_file as f:
            f.write(page)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, target)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    return page, scenarios, prompts


def main() -> None:
    _, scenarios, prompts = write_index()
    print('Generated index.html:', len(scenarios), 'scenarios;', len(prompts), 'templates')


if __name__ == '__main__':
    main()
