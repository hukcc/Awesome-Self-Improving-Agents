"""Validate the public catalog and render the GitHub index with Python 3.9+."""
import argparse
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://hukcc.github.io/Awesome-Self-Improving-Agents/'
GROUPS = {
    'memory': ('🔵', 'Memory and reusable skills', 'What does the agent carry into its next episode?', 'Reset the conversation and vary which memories or skill files remain accessible.'),
    'harness': ('🟢', 'Harness and code evolution', 'Which part of the agent code has changed?', 'Run old and new models with both versions of the harness.'),
    'weights': ('🟠', 'Model updates', 'What is retained in the weights?', 'Remove the extra instructions and check earlier tasks as well as new ones.'),
    'evaluation': ('🟣', 'Evaluation and limits', 'What counts as evidence of improvement?', 'Match inference budgets and separate retries, generalization and transfer.'),
}


def records():
    rows = json.loads((ROOT / 'data/papers.json').read_text())
    ids = set()
    ranks = []
    for p in rows:
        key = p['id']
        if key in ids or not re.fullmatch(r'\d{4}\.\d{4,5}', key):
            raise ValueError(f'Duplicate or invalid arXiv ID: {key}')
        ids.add(key)
        if 'rsi' in p:
            entry = p['rsi']
            if type(entry['order']) is not int or not entry['question'].strip().endswith('?'):
                raise ValueError(f'Invalid RSI reading guide entry: {key}')
            ranks.append(entry['order'])
        if p['url'] != 'https://arxiv.org/abs/' + key or p['year'] != int('20' + key[:2]):
            raise ValueError(f'Inconsistent paper URL or year: {key}')
        if (p['category'] not in GROUPS or not all(p[k].strip() for k in ('name', 'title', 'summary'))):
            raise ValueError(f'Incomplete record: {key}')
        if p['code'] and not re.fullmatch(r'https://github.com/[\w.-]+/[\w.-]+', p['code']):
            raise ValueError(f'Check the official repository URL: {key}')
    if not ranks or sorted(ranks) != list(range(1, len(ranks) + 1)):
        raise ValueError('RSI reading order must start at 1 with no duplicates or gaps')
    return sorted(rows, key=lambda p: p['id'], reverse=True)


def anchor(p):
    return 'paper-' + p['id'].replace('.', '-')


def render(rows):
    focus = sorted((p for p in rows if 'rsi' in p), key=lambda p: p['rsi']['order'])
    n = len(rows)
    nc = sum(bool(p['code']) for p in rows)
    by_group = {k: [p for p in rows if p["category"] == k] for k in GROUPS}
    lines = [
        '# Awesome Recursive Self-Improvement (RSI) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)',
        '',
        f'[![RSI reading list](https://img.shields.io/badge/RSI%20focus-{len(focus)}-087869.svg)]({URL}?rsi=1) '
        f'[![Papers](https://img.shields.io/badge/Papers-{n}-blue.svg)](#find-your-papers) '
        f'[![Code](https://img.shields.io/badge/With%20code-{nc}-2ea44f.svg)]({URL}?code=1) '
        f'[![Browser](https://img.shields.io/badge/Interactive-Browser-blueviolet.svg)]({URL}) '
        '[![Last commit](https://img.shields.io/github/last-commit/hukcc/Awesome-Self-Improving-Agents)](https://github.com/hukcc/Awesome-Self-Improving-Agents/commits/main)',
        '',
        '**Can an AI agent get better at improving itself?**', '',
        'In **recursive self-improvement (RSI)**, a change made in one round helps shape how the system proposes, evaluates or applies changes in the next. A useful test is to hold the original improver fixed and give it the same tasks and budget as the evolving one.', '',
        f'> **[Start with {len(focus)} RSI papers]({URL}?rsi=1)** · [Explore all {n} papers]({URL}) · [RSI reading guide]({URL}?tab=guide) · [With code]({URL}?code=1)', '',
        '## RSI reading list', '',
        'Start with the experiments that isolate the role of the improver. Then follow feedback through model updates and read the evidence on diminishing returns.', '',
        '| Paper | Question to ask |', '| --- | --- |',
    ]
    for p in focus:
        lines.append(f'| [**{p["name"]}**]({p["url"]}) | {p["rsi"]["question"]} |')
    lines += [
        '', f'The other {n - len(focus)} papers cover supporting methods, benchmarks and baselines. A better second attempt alone does not establish RSI.', '',
        '📖 [Worked example](docs/reading-guide.md#a-control-worth-remembering) · Why the same harness change helped one model checkpoint and hurt another.', '',
        '## Table of Contents', '',
        '- [RSI reading list](#rsi-reading-list)',
        '- [Latest Updates](#latest-updates)',
        '- [Find Your Papers](#find-your-papers)',
        '- [Taxonomy](#taxonomy)',
    ]
    for k, (_, label, _, _) in GROUPS.items():
        lines.append(f'  - [{label}](#{k}) · {len(by_group[k])} papers')
    lines += [
        '- [Contributing](#contributing)', '', '---', '', '## Latest Updates', '',
        '- **[2026/12]** Added an RSI reading list, a dedicated filter and two studies of how the improver itself changes, STOP and Hyperagents.',
        '- **[2026/12]** Released the first 21 annotated papers, the interactive browser and a guide to evaluating transfer.', '',
        '## Find Your Papers', '',
        ' · '.join(f'[{label}]({URL}?category={k})' for k, (_, label, _, _) in GROUPS.items()), '',
        '<details>', f'<summary><b>Browse by topic</b> · {len(GROUPS)} topics · {n} papers</summary>', ''
    ]
    for k, (_, label, _, _) in GROUPS.items():
        links = ' · '.join(f'[{p["name"]}](#{anchor(p)})' for p in by_group[k])
        lines += [f'- **{label}** — {links}']
    lines += ['', '</details>', '', '## Taxonomy', '',
              'The RSI reading list cuts across these topics. Each paper below has one primary category. Some experiments isolate a recursive mechanism, while others measure what an agent can accomplish with fixed tools, memory or extra attempts.', '',
              '| Topic | Question | Useful control |', '| --- | --- | --- |']
    for k, (dot, label, question, control) in GROUPS.items():
        lines.append(f'| {dot} [{label}](#{k}) | {question} | {control} |')
    lines += ['', 'Dates refer to the first arXiv submission. Code badges link to verified project repositories. A dash means a code link has yet to be verified.', '']
    for k, (dot, label, _, _) in GROUPS.items():
        group = by_group[k]
        lines += [f'<a id="{k}"></a>', '', f'## {dot} {label}', '', '<details open>',
                  f'<summary><b>{len(group)} papers</b> · {sum(bool(p["code"]) for p in group)} with code</summary>', '',
                  '<table width="100%">',
                  '<thead><tr><th align="left" width="63%">Paper and experimental finding</th><th>Method / study</th><th>arXiv</th><th>Resources</th></tr></thead>', '<tbody>']
        for p in group:
            title, name, summary = (escape(p[f]) for f in ('title', 'name', 'summary'))
            date = str(p['year']) + '/' + p['id'][2:4]
            code = f'<a href="{p["code"]}"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a>' if p['code'] else '—'
            lines += ['<tr>',
                      f'  <td><a id="{anchor(p)}"></a><b><a href="{p["url"]}">{title}</a></b><br><sub>{summary}</sub></td>',
                      f'  <td align="center"><a href="{URL}?paper={p["id"]}">{name}</a></td>',
                      f'  <td align="center">{date}</td>',
                      f'  <td align="center">{code}</td>', '</tr>']
        lines += ['</tbody>', '</table>', '', '</details>', '']
    lines += ['---', '', '## Contributing', '',
              'For an RSI paper, tell us what changes, how the next round uses it and which experiment tests its contribution. We also welcome baselines and evaluations that clarify the limits of RSI.', '',
              'To add a paper, edit [data/papers.json](data/papers.json). Include the first arXiv year, a short name, the full title and a two-sentence experimental note. Use an empty string for unverified code links. To include a paper in the RSI reading list, add an `rsi` object with a consecutive integer `order` and a short `question`. Run `python3 scripts/generate_readme.py`, then `python3 scripts/generate_readme.py --check`. The website reads the same records directly.', '',
              'To preview locally, run `python3 -m http.server 8000` from the repository root and open [localhost](http://localhost:8000/).', '',
              'Curated by [Yiyang Huang](https://hukcc.github.io/).','']
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    text = render(records())
    path = ROOT / 'README.md'
    if args.check:
        if path.read_text() != text:
            raise SystemExit('README differs from the catalog. Regenerate it before committing.')
    else:
        path.write_text(text)
