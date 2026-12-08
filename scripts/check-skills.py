#!/usr/bin/env python3
"""namustack の Skills（plugin/skills/）とプラグインの設定を、モデルを呼ばずに機械的に検査する。

使い方:
  python3 scripts/check-skills.py   # 検査する（エラーがあれば終了コード 1）

標準を配るリポジトリ（namu112358/skills-poc-20261109）の scripts/check-skills.py を、プラグインの形（plugin/skills/<名前>/）に合わせて直したもの。
Python の標準ライブラリだけで動く（skill-creator の quick_validate.py の決まりを、ここに写している）。

検査の内容:
- 各 Skill
  - SKILL.md の frontmatter が skill-creator の決まりを満たす（使える項目・name の形と長さ・description の長さと山かっこ）。
  - frontmatter の name がディレクトリ名と一致する。
  - SKILL.md が 500 行以内。
  - SKILL.md と同じフォルダーの .md から相対パスで参照しているファイルが存在する。
  - evals/evals.json（skill-creator の形式）がある。各ケースに id・prompt・expectations があり、files が存在する。
  - evals/trigger.json（{"query", "should_trigger"} の配列）があり、発火すべき例と発火すべきでない例の両方を含む。
- 入口（plugin/skills/namustack/SKILL.md）の表に、ほかのすべての Skill へのリンクがある。
- plugin/.claude-plugin/plugin.json と .claude-plugin/marketplace.json が JSON として読め、
  マーケットプレイスがプラグインの名前で plugin/ を指している。
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SKILLS = PLUGIN / "skills"
ENTRY = "namustack"
MAX_LINES = 500
MIN_TRIGGER_EACH = 5  # 発火する例・しない例のそれぞれ。skill-creator の推奨は合わせて 20 件
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}

REF_PATTERNS = [
    re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)"),  # Markdown のリンク
    re.compile(r"`((?:scripts|references|assets|evals|agents)/[^`\s]+)`"),  # コード表記のパス
]


def parse_frontmatter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return None, "frontmatter（--- で囲んだ先頭の部分）がありません"
    fm = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([a-z-]+):\s*(.*)$", line)
        if not kv:
            return None, f"frontmatter の行を読めません（1 行に「項目: 値」で書いてください）: {line[:40]}"
        fm[kv.group(1)] = kv.group(2).strip().strip("'\"")
    return fm, ""


def check_frontmatter(fm: dict, dirname: str) -> list:
    errors = []
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        errors.append(f"frontmatter に使えない項目があります: {', '.join(sorted(extra))}")
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("frontmatter に name がありません")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"name（{name}）は 64 文字以内の小文字・数字・ハイフンにしてください")
    elif name != dirname:
        errors.append(f"frontmatter の name（{name}）がディレクトリ名（{dirname}）と一致しません")
    if not desc:
        errors.append("frontmatter に description がありません")
    elif "<" in desc or ">" in desc:
        errors.append("description に山かっこ（< >）は使えません")
    elif len(desc) > 1024:
        errors.append(f"description が {len(desc)} 文字あります（1024 文字以内）")
    return errors


def broken_refs(md: Path) -> list:
    text = md.read_text(encoding="utf-8")
    refs = set()
    for pat in REF_PATTERNS:
        refs.update(pat.findall(text))
    broken = []
    for r in sorted(refs):
        if re.match(r"^[a-z]+:", r) or r.startswith("/") or any(c in r for c in "<>*{}$"):
            continue  # URL・絶対パス・プレースホルダは対象外
        if not (md.parent / r).exists():
            broken.append(f"{md.name} が参照している {r} がありません")
    return broken


def check_evals(skill: Path, name: str) -> list:
    path = skill / "evals" / "evals.json"
    if not path.exists():
        return ["evals/evals.json がありません（skill-creator の形式で評価ケースを置いてください）"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"evals/evals.json が JSON として読めません: {e}"]
    errors = []
    if data.get("skill_name") != name:
        errors.append(f"evals/evals.json の skill_name（{data.get('skill_name')!r}）が name（{name!r}）と一致しません")
    cases = data.get("evals")
    if not isinstance(cases, list) or not cases:
        return errors + ["evals/evals.json の evals が空です"]
    seen = set()
    for i, c in enumerate(cases):
        where = f"evals/evals.json の {i + 1} 件目"
        cid = c.get("id")
        if not isinstance(cid, int) or isinstance(cid, bool):
            errors.append(f"{where}: id が整数ではありません")
        elif cid in seen:
            errors.append(f"{where}: id {cid} が重複しています")
        seen.add(cid)
        if not isinstance(c.get("prompt"), str) or not c["prompt"].strip():
            errors.append(f"{where}: prompt が空です")
        exp = c.get("expectations")
        if not isinstance(exp, list) or not exp or not all(isinstance(e, str) and e.strip() for e in exp):
            errors.append(f"{where}: expectations（確かめる内容の文の配列）が空です")
        for f in c.get("files", []) or []:
            if not (skill / f).exists():
                errors.append(f"{where}: files の {f} がありません")
    return errors


def check_trigger(skill: Path) -> tuple:
    path = skill / "evals" / "trigger.json"
    if not path.exists():
        return ["evals/trigger.json（発火の評価）がありません"], []
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"evals/trigger.json が JSON として読めません: {e}"], []
    if not isinstance(items, list) or not all(
        isinstance(x, dict) and isinstance(x.get("query"), str) and x["query"].strip()
        and isinstance(x.get("should_trigger"), bool) for x in items
    ):
        return ["evals/trigger.json は {\"query\": 文字列, \"should_trigger\": 真偽値} の配列にしてください"], []
    pos = sum(x["should_trigger"] for x in items)
    neg = len(items) - pos
    if not pos or not neg:
        return ["evals/trigger.json に、発火すべき例と発火すべきでない例の両方を入れてください"], []
    if pos < MIN_TRIGGER_EACH or neg < MIN_TRIGGER_EACH:
        return [], [f"evals/trigger.json の例が少なめです（発火する {pos} 件・しない {neg} 件。それぞれ {MIN_TRIGGER_EACH} 件以上を推奨）"]
    return [], []


def check_skill(skill: Path) -> tuple:
    md = skill / "SKILL.md"
    if not md.exists():
        return ["SKILL.md がありません"], []
    text = md.read_text(encoding="utf-8")
    fm, err = parse_frontmatter(text)
    if fm is None:
        return [err], []
    errors = check_frontmatter(fm, skill.name)
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"SKILL.md が {lines} 行あります（{MAX_LINES} 行以内にし、詳細は references/ などに分けてください）")
    for other in sorted(skill.glob("*.md")) + sorted((skill / "references").glob("*.md")):
        errors += broken_refs(other)
    errors += check_evals(skill, skill.name)
    t_errors, warns = check_trigger(skill)
    return errors + t_errors, warns


def check_entry(names: list) -> list:
    entry = SKILLS / ENTRY / "SKILL.md"
    if not entry.exists():
        return [f"入口の Skill（plugin/skills/{ENTRY}/SKILL.md）がありません"]
    text = entry.read_text(encoding="utf-8")
    return [
        f"入口（plugin/skills/{ENTRY}/SKILL.md）の表に {n} へのリンク（../{n}/SKILL.md）がありません"
        for n in names if n != ENTRY and f"](../{n}/SKILL.md)" not in text
    ]


def check_plugin() -> list:
    errors, data = [], {}
    for key, path in [("plugin", PLUGIN / ".claude-plugin" / "plugin.json"),
                      ("marketplace", ROOT / ".claude-plugin" / "marketplace.json")]:
        try:
            data[key] = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            errors.append(f"{path.relative_to(ROOT)} を読めません: {e}")
    if errors:
        return errors
    name = data["plugin"].get("name")
    entries = [p for p in data["marketplace"].get("plugins", []) if p.get("name") == name]
    if not entries:
        errors.append(f"marketplace.json の plugins に、plugin.json の name（{name}）がありません")
    elif (ROOT / entries[0].get("source", "")).resolve() != PLUGIN.resolve():
        errors.append(f"marketplace.json の {name} の source（{entries[0].get('source')}）が plugin/ を指していません")
    return errors


def main() -> int:
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    total = 0
    for skill in skills:
        errors, warns = check_skill(skill)
        print(f"[{'NG' if errors else 'OK'}] {skill.name}")
        for e in errors:
            print(f"  エラー: {e}")
        for w in warns:
            print(f"  警告: {w}")
        total += len(errors)
    for e in check_entry([p.name for p in skills]) + check_plugin():
        print(f"[NG] {e}")
        total += 1
    print(f"\nエラー {total} 件")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
