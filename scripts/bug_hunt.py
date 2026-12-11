#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from result import render_markdown, render_share, render_svg, summarize

ROOT = Path(__file__).resolve().parents[1]
CHALLENGES = ROOT / "challenges"
STATE_DIR = ROOT / ".bug-hunt"
STATE_FILE = STATE_DIR / "progress.json"
LEVELS = ("easy", "medium", "hard")


def now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def load_state():
    if not STATE_FILE.exists():
        return {"challenges": {}}
    state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    state.setdefault("challenges", {})
    return state


def save_state(state):
    STATE_DIR.mkdir(exist_ok=True)
    STATE_FILE.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def load_challenges():
    challenges = []
    for directory in sorted(CHALLENGES.iterdir()):
        if not directory.is_dir():
            continue
        metadata = json.loads((directory / "challenge.json").read_text(encoding="utf-8"))
        challenges.append({**metadata, "slug": directory.name, "directory": directory})
    return challenges


def find_challenge(slug):
    for challenge in load_challenges():
        if challenge["slug"] == slug:
            return challenge
    raise SystemExit(f"Unknown challenge: {slug}")


def status_label(state, slug):
    entry = state["challenges"].get(slug, {})
    return entry.get("status", "not started")


def mark_result(state, challenge, returncode, duration_ms):
    previous = state["challenges"].get(challenge["slug"], {})
    current = now()
    state["challenges"][challenge["slug"]] = {
        **previous,
        "status": "passed" if returncode == 0 else "failed",
        "attempts": previous.get("attempts", 0) + 1,
        "lastDurationMs": duration_ms,
        "lastRunAt": current,
        "startedAt": previous.get("startedAt", current),
    }
    if returncode == 0:
        state["challenges"][challenge["slug"]]["completedAt"] = previous.get(
            "completedAt", current
        )


def run_challenge(challenge):
    started = datetime.now(timezone.utc)
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            str(challenge["directory"] / "tests"),
            "-v",
        ],
        cwd=ROOT,
        check=False,
    )
    elapsed = int((datetime.now(timezone.utc) - started).total_seconds() * 1000)
    return result.returncode, elapsed


def command_list(_args):
    state = load_state()
    print("\nWild Bug Hunt: Python\n")
    print(f"{'ID':<34} {'LEVEL':<8} {'STATUS':<12} TITLE")
    print(f"{'-' * 34} {'-' * 8} {'-' * 12} {'-' * 40}")
    for challenge in load_challenges():
        print(
            f"{challenge['slug']:<34} {challenge['level']:<8} "
            f"{status_label(state, challenge['slug']):<12} {challenge['title']}"
        )
    print("\nRun one challenge with: python scripts/bug_hunt.py check <slug>")


def command_check(args):
    challenge = find_challenge(args.slug)
    state = load_state()
    print(f"\nRunning {challenge['slug']}: {challenge['title']}\n")
    returncode, elapsed = run_challenge(challenge)
    mark_result(state, challenge, returncode, elapsed)
    save_state(state)
    if returncode == 0:
        print(f"\nPassed {challenge['slug']}.")
    else:
        print(f"\nFailed {challenge['slug']}. Inspect the failure and try again.")
        raise SystemExit(1)


def parse_hints(markdown):
    sections = []
    current = None
    for line in markdown.splitlines():
        if line.startswith("## Hint "):
            current = {"number": int(line.rsplit(" ", 1)[1]), "body": []}
            sections.append(current)
        elif current is not None:
            current["body"].append(line)
    return [
        {"number": section["number"], "body": "\n".join(section["body"]).strip()}
        for section in sections
    ]


def command_hint(args):
    challenge = find_challenge(args.slug)
    state = load_state()
    entry = state["challenges"].get(challenge["slug"], {})
    hints = parse_hints((challenge["directory"] / "hints.md").read_text(encoding="utf-8"))
    used = int(entry.get("hintsUsed", 0))
    if used >= len(hints):
        print(f"All {len(hints)} hints for {challenge['slug']} are used.")
        return
    hint = hints[used]
    print(f"\n{challenge['slug']} · Hint {hint['number']}/{len(hints)}\n")
    print(hint["body"])
    state["challenges"][challenge["slug"]] = {
        **entry,
        "hintsUsed": used + 1,
        "startedAt": entry.get("startedAt", now()),
    }
    save_state(state)


def command_result(_args):
    challenges = load_challenges()
    state = load_state()
    summary = summarize(challenges, state, now())
    STATE_DIR.mkdir(exist_ok=True)
    (STATE_DIR / "result.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (STATE_DIR / "result.md").write_text(render_markdown(summary), encoding="utf-8")
    (STATE_DIR / "result.svg").write_text(render_svg(summary), encoding="utf-8")
    print("\nResult written:\n")
    for name in ("result.json", "result.md", "result.svg"):
        print(f"  .bug-hunt/{name}")
    print(f"\n{summary['totals']['fixed']}/{summary['totals']['challenges']} fixed.")


def command_share(_args):
    challenges = load_challenges()
    state = load_state()
    summary = summarize(challenges, state, now())
    print(f"\n{render_share(summary)}\n")


def command_solution(args):
    challenge = find_challenge(args.slug)
    target = challenge["directory"] / "SOLUTION.md"
    if target.exists():
        print(f"\n{target.relative_to(ROOT)} already exists.\n")
        return
    template = (ROOT / "docs" / "solution-template.md").read_text(encoding="utf-8")
    content = (
        template.replace("{{id}}", challenge["slug"])
        .replace("{{title}}", challenge["title"])
        .replace("{{level}}", challenge["level"])
    )
    target.write_text(content, encoding="utf-8")
    print(f"\nCreated {target.relative_to(ROOT)}. Fill it in and commit it in your fork.\n")


def command_test(_args):
    challenges = load_challenges()
    state = load_state()
    failed = 0
    for challenge in challenges:
        print(f"\nRunning {challenge['slug']}: {challenge['title']}\n")
        returncode, elapsed = run_challenge(challenge)
        mark_result(state, challenge, returncode, elapsed)
        if returncode != 0:
            failed += 1
    save_state(state)
    print(f"\n{len(challenges) - failed}/{len(challenges)} challenges passed.")
    if failed:
        print("A fresh checkout is expected to have failing challenges.")
        raise SystemExit(1)


def command_validate(_args):
    challenges = load_challenges()
    problems = []
    counts = {level: 0 for level in LEVELS}
    if len(challenges) != 9:
        problems.append(f"expected 9 challenges, found {len(challenges)}")
    for challenge in challenges:
        slug = challenge["slug"]
        directory = challenge["directory"]
        if challenge.get("id") != slug:
            problems.append(f"{slug}: challenge.json id must match the folder")
        if challenge.get("level") not in LEVELS:
            problems.append(f"{slug}: invalid level")
        else:
            counts[challenge["level"]] += 1
        for name in ("README.md", "README.de.md", "hints.md", "challenge.json"):
            if not (directory / name).exists():
                problems.append(f"{slug}: missing {name}")
        if not (directory / "src").is_dir():
            problems.append(f"{slug}: missing src/")
        if not list((directory / "tests").glob("test_*.py")):
            problems.append(f"{slug}: missing test files")
        for name in ("README.md", "README.de.md"):
            text = (directory / name).read_text(encoding="utf-8")
            if f"python scripts/bug_hunt.py check {slug}" not in text:
                problems.append(f"{slug}: {name} must name the run command")
        hints = parse_hints((directory / "hints.md").read_text(encoding="utf-8"))
        if len(hints) != 3 or any(not hint["body"] for hint in hints):
            problems.append(f"{slug}: expected exactly 3 non-empty hints")
    for level in LEVELS:
        if counts[level] != 3:
            problems.append(f"{level}: expected 3 challenges, found {counts[level]}")
    if problems:
        print("Challenge validation failed:\n")
        for problem in problems:
            print(f"- {problem}")
        raise SystemExit(1)
    print("Challenge validation passed: 9 challenges (3 easy, 3 medium, 3 hard).")


def main():
    parser = argparse.ArgumentParser(prog="bug_hunt.py")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "result", "share", "test", "validate"):
        subparsers.add_parser(name)
    for name in ("check", "hint", "solution"):
        subparser = subparsers.add_parser(name)
        subparser.add_argument("slug")
    args = parser.parse_args()
    {
        "list": command_list,
        "check": command_check,
        "hint": command_hint,
        "result": command_result,
        "share": command_share,
        "solution": command_solution,
        "test": command_test,
        "validate": command_validate,
    }[args.command](args)


if __name__ == "__main__":
    main()
