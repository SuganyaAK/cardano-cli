#!/usr/bin/env python3
"""Check cardano-cli golden help files for inconsistencies between commands.

Reads the per-command golden help files and reports:

  missing-description      an option, command or sub-command with no help text
  role-mismatch            help text that names another role than its flag does
                           (for example --all-spos, "Query for all DReps.")
  undocumented-option      a flag in the usage line that "Available options" omits,
                           which is what a flag with no help text looks like
  unused-option            a flag in "Available options" that the usage line omits
  metavar-drift            one flag, several metavars (FILEPATH / FILE / ...)
  description-drift        one flag on one command, worded differently per era
  era-option-diff          a flag on a command in one era but not in the other
  era-command-diff         a command in one era but not in the other
  flag-spelling            flags that differ only in separators or plural "s"
  command-description-style  command descriptions with no final full stop
  shared-description       several flags with the same metavar and help text

Only the Python standard library is used. Exit status is 0 unless --fail-on
names a check that has findings that are not in the --baseline file.

Examples:
  cli_help_lint.py path/to/files/golden/help
  cli_help_lint.py HELP_DIR --format markdown > report.md
  cli_help_lint.py HELP_DIR --write-baseline baseline.json
  cli_help_lint.py HELP_DIR --baseline baseline.json --fail-on undocumented-option
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path

FLAG = re.compile(r"(?<![\w-])--[A-Za-z0-9][A-Za-z0-9-]*")
SECTION = re.compile(r"^Available (options|commands):\s*$")
ENTRY = re.compile(r"^  (\S.*)$")
DESCRIPTION_COLUMN = 27
HELP_FLAG = "--help"

CHECKS = {
    "role-mismatch": "Help text that names another role than its flag",
    "missing-description": "Options or commands with no help text",
    "undocumented-option": "Flags with no help text (in the usage line, missing from the option list)",
    "unused-option": "Flags in the option list that are missing from the usage line",
    "metavar-drift": "One flag with several argument names",
    "description-drift": "Same command and flag, worded differently per era",
    "era-option-diff": "Flags present in one era only",
    "era-command-diff": "Commands present in one era only",
    "flag-spelling": "Flags that differ only in separators or a plural s",
    "command-description-style": "Command descriptions without a final full stop",
    "shared-description": "Different flags with the same metavar and help text",
}

# Pairs of roles that are easy to mix up when help text is copied. Each role has
# the words that a flag uses for it and the words that help text uses for it.
ROLES = {
    "hot": ({"hot"}, r"\bhot\b"),
    "cold": ({"cold"}, r"\bcold\b"),
    "DRep": ({"drep", "dreps"}, r"\bdreps?\b"),
    "SPO": ({"spo", "spos", "pool"}, r"\bspos?\b|\bpools?\b"),
}
# A stake pool has a cold key, so these two belong together.
COMPATIBLE_ROLES = {frozenset({"cold", "SPO"})}


@dataclass
class Option:
    flags: list[str]
    metavar: str
    description: str


@dataclass
class Command:
    path: tuple[str, ...]
    file: str
    usage_flags: set[str] = field(default_factory=set)
    description: str = ""
    options: list[Option] = field(default_factory=list)
    subcommands: dict[str, str] = field(default_factory=dict)

    @property
    def name(self) -> str:
        return " ".join(self.path)

    @property
    def is_group(self) -> bool:
        return bool(self.subcommands)


@dataclass(frozen=True)
class Finding:
    check: str
    subject: str
    detail: str
    files: tuple[str, ...]

    @property
    def key(self) -> str:
        return f"{self.check}|{self.subject}|{self.detail}"


def squash(text: str) -> str:
    return " ".join(text.split())


def split_entries(lines: list[str]) -> list[tuple[str, str]]:
    """Split a two-column section into (left column, description) pairs."""
    entries: list[tuple[str, list[str]]] = []
    for line in lines:
        if not line.strip():
            continue
        entry = ENTRY.match(line)
        if entry:
            left = line[2:DESCRIPTION_COLUMN]
            right = line[DESCRIPTION_COLUMN:]
            # A left column that is too wide takes the whole line, and its
            # description starts on the next one.
            if len(line) >= DESCRIPTION_COLUMN and line[DESCRIPTION_COLUMN - 1] != " ":
                left, right = line[2:], ""
            entries.append((left.strip(), [right]))
        elif entries:
            entries[-1][1].append(line)
    return [(left, squash(" ".join(right))) for left, right in entries]


def parse_option(left: str, description: str) -> Option:
    flags = re.findall(r"(?:^|,)(--?[A-Za-z0-9][A-Za-z0-9-]*)", left)
    metavar = re.sub(r"^(?:--?[A-Za-z0-9][A-Za-z0-9-]*,?)+", "", left).strip()
    return Option(flags, metavar, description)


def parse_file(path: Path) -> Command | None:
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("Usage: cardano-cli")), None)
    if start is None:
        return None

    usage, body, sections = [], [], defaultdict(list)
    state = "usage"
    for line in lines[start:]:
        section = SECTION.match(line)
        if section:
            state = section.group(1)
        elif state == "usage" and not line.strip():
            state = "body"
        elif state == "usage":
            usage.append(line)
        elif state == "body":
            body.append(line)
        else:
            sections[state].append(line)

    command = Command(tuple(path.stem.split("_")), path.name)
    command.usage_flags = set(FLAG.findall("\n".join(usage)))
    command.description = squash(" ".join(body))
    command.options = [parse_option(*entry) for entry in split_entries(sections["options"])]
    command.subcommands = dict(split_entries(sections["commands"]))
    return command


def load(directory: Path) -> tuple[list[Command], list[str]]:
    commands, skipped = [], []
    for path in sorted(directory.glob("*.cli")):
        command = parse_file(path)
        if command is None:
            skipped.append(path.name)
        else:
            commands.append(command)
    return commands, skipped


def long_flags(command: Command) -> set[str]:
    return {f for o in command.options for f in o.flags if f.startswith("--")}


def check_missing_description(commands):
    for c in commands:
        if not c.description:
            yield Finding("missing-description", c.name, "command has no description", (c.file,))
        for o in c.options:
            if not o.description:
                yield Finding("missing-description", c.name, f"option {o.flags[-1] if o.flags else o.metavar}", (c.file,))
        for name, description in c.subcommands.items():
            if not description:
                yield Finding("missing-description", c.name, f"sub-command {name}", (c.file,))


def check_role_mismatch(commands):
    seen: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    for c in commands:
        for o in c.options:
            for flag in o.flags:
                words = set(flag.strip("-").lower().split("-"))
                own = [r for r, (names, _) in ROLES.items() if words & names]
                named = [r for r, (_, pattern) in ROLES.items() if re.search(pattern, o.description, re.I)]
                if set(own) & set(named):
                    continue
                wrong = [n for n in named if any(frozenset({n, r}) not in COMPATIBLE_ROLES for r in own)]
                if wrong:
                    seen[flag, o.description, wrong[0]].append(c.file)
    for (flag, description, role), files in sorted(seen.items()):
        yield Finding("role-mismatch", flag, f"says {role}: \"{description}\" (x{len(files)})", tuple(files))


def check_shared_description(commands):
    seen: dict[tuple[str, str], dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    for c in commands:
        for o in c.options:
            for flag in o.flags:
                if flag.startswith("--") and o.description:
                    seen[o.metavar, o.description][flag].add(c.file)
    for (_, description), flags in sorted(seen.items()):
        if len(flags) > 1:
            yield Finding("shared-description", f"\"{description}\"", ", ".join(sorted(flags)),
                          tuple(sorted({f for files in flags.values() for f in files})))


def check_usage_against_options(commands):
    for c in commands:
        documented = long_flags(c)
        for flag in sorted(c.usage_flags - documented):
            yield Finding("undocumented-option", c.name, flag, (c.file,))
        for flag in sorted(documented - c.usage_flags - {HELP_FLAG}):
            text = next(o.description for o in c.options if flag in o.flags)
            note = " (its help text says deprecated)" if "deprecated" in text.lower() else ""
            yield Finding("unused-option", c.name, flag + note, (c.file,))


def check_metavar_drift(commands):
    seen: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for c in commands:
        for o in c.options:
            for flag in o.flags:
                if flag.startswith("--"):
                    seen[flag][o.metavar or "(no argument)"].append(c.file)
    for flag, metavars in sorted(seen.items()):
        if len(metavars) > 1:
            ranked = sorted(metavars.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            detail = ", ".join(f"{m} x{len(files)}" for m, files in ranked)
            rare = tuple(sorted(f for _, files in ranked[1:] for f in files))
            yield Finding("metavar-drift", flag, detail, rare)


def by_era(commands, eras):
    grouped = {era: {} for era in eras}
    for c in commands:
        if c.path[0] in grouped:
            grouped[c.path[0]][c.path[1:]] = c
    return grouped


def check_eras(commands, eras):
    grouped = by_era(commands, eras)
    for i, left in enumerate(eras):
        for right in eras[i + 1:]:
            a, b = grouped[left], grouped[right]
            for path in sorted(a.keys() ^ b.keys()):
                era = left if path in a else right
                c = grouped[era][path]
                yield Finding("era-command-diff", " ".join(path), f"only in {era} ({left} / {right})", (c.file,))
            for path in sorted(a.keys() & b.keys()):
                ca, cb = a[path], b[path]
                fa, fb = long_flags(ca), long_flags(cb)
                for flag in sorted(fa ^ fb):
                    era = left if flag in fa else right
                    yield Finding(
                        "era-option-diff", " ".join(path), f"{flag} only in {era} ({left} / {right})",
                        (ca.file, cb.file),
                    )
                da = {f: o.description for o in ca.options for f in o.flags}
                db = {f: o.description for o in cb.options for f in o.flags}
                for flag in sorted(da.keys() & db.keys()):
                    if da[flag] != db[flag]:
                        yield Finding(
                            "description-drift", " ".join(path),
                            f"{flag}: {left} says \"{da[flag]}\"; {right} says \"{db[flag]}\"",
                            (ca.file, cb.file),
                        )


def spelling_key(flag: str) -> str:
    return "".join(re.sub(r"s$", "", word) for word in flag.lstrip("-").lower().split("-"))


def check_flag_spelling(commands):
    groups: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    for c in commands:
        for flag in long_flags(c):
            groups[spelling_key(flag)][flag].add(c.file)
    for variants in groups.values():
        if len(variants) > 1:
            ranked = sorted(variants.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            detail = ", ".join(f"{f} x{len(files)}" for f, files in ranked)
            rare = tuple(sorted(f for _, files in ranked[1:] for f in files))
            yield Finding("flag-spelling", ranked[0][0], detail, rare)


def check_command_style(commands):
    for c in commands:
        if c.description and c.description[-1] not in ".!?:)":
            yield Finding("command-description-style", c.name, f"\"{c.description[-60:]}\"", (c.file,))


def run_checks(commands: list[Command], eras: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for check in (
        check_role_mismatch,
        check_missing_description,
        check_usage_against_options,
        check_metavar_drift,
        lambda cs: check_eras(cs, eras),
        check_flag_spelling,
        check_command_style,
        check_shared_description,
    ):
        findings.extend(check(commands))
    order = list(CHECKS)
    return sorted(findings, key=lambda f: (order.index(f.check), f.subject, f.detail))


def render_text(commands, skipped, findings) -> str:
    out = [f"{len(commands)} help files read, {len(findings)} findings"]
    if skipped:
        out.append(f"skipped, no usage line: {', '.join(skipped)}")
    for check, title in CHECKS.items():
        group = [f for f in findings if f.check == check]
        out.append(f"\n[{check}] {title}: {len(group)}")
        out.extend(f"  {f.subject}: {f.detail}" for f in group)
    return "\n".join(out)


def render_markdown(commands, skipped, findings) -> str:
    out = ["# cardano-cli help consistency report", "", f"{len(commands)} help files read.", "",
           "| Check | Findings |", "|---|---|"]
    out += [f"| {title} (`{c}`) | {sum(f.check == c for f in findings)} |" for c, title in CHECKS.items()]
    if skipped:
        out += ["", f"Skipped, no usage line: {', '.join(skipped)}"]
    for check, title in CHECKS.items():
        group = [f for f in findings if f.check == check]
        if group:
            out += ["", f"## {title}", "", "| Where | Finding |", "|---|---|"]
            out += [f"| `{f.subject}` | {f.detail.replace('|', chr(92) + '|')} |" for f in group]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="directory of golden *.cli help files")
    parser.add_argument("--eras", default="conway,dijkstra", help="eras to compare (default: %(default)s)")
    parser.add_argument("--format", choices=["text", "markdown", "json"], default="text")
    parser.add_argument("--check", action="append", choices=list(CHECKS), help="run only this check (repeatable)")
    parser.add_argument("--baseline", type=Path, help="ignore the findings recorded in this file")
    parser.add_argument("--write-baseline", type=Path, help="record the current findings and exit")
    parser.add_argument("--fail-on", action="append", default=[], choices=list(CHECKS),
                        help="exit 1 if this check has findings (repeatable)")
    args = parser.parse_args(argv)

    if not args.directory.is_dir():
        parser.error(f"not a directory: {args.directory}")
    commands, skipped = load(args.directory)
    if not commands:
        parser.error(f"no help files with a usage line in {args.directory}")

    findings = run_checks(commands, [e.strip() for e in args.eras.split(",") if e.strip()])
    if args.check:
        findings = [f for f in findings if f.check in args.check]
    if args.write_baseline:
        args.write_baseline.write_text(json.dumps(sorted(f.key for f in findings), indent=2) + "\n", encoding="utf-8")
        print(f"{len(findings)} findings written to {args.write_baseline}")
        return 0
    if args.baseline:
        known = set(json.loads(args.baseline.read_text(encoding="utf-8")))
        findings = [f for f in findings if f.key not in known]

    if args.format == "json":
        print(json.dumps([asdict(f) for f in findings], indent=2))
    else:
        render = render_markdown if args.format == "markdown" else render_text
        print(render(commands, skipped, findings))
    return int(any(f.check in args.fail_on for f in findings))


if __name__ == "__main__":
    sys.exit(main())
