"""Checks that the contract, both skill copies and the changelog name the
tools Hulahoop's docs/MCP.md documents for returning a task, sending an
answer on and commenting while resuming. Prints one line per check and
exits 1 when any fails."""

import re
import sys

failures = []


def check(ok, what):
    print(("ok    " if ok else "FAIL  ") + what)
    if not ok:
        failures.append(what)


def section(text, heading):
    """The lines under a `## heading`, up to the next `## `."""
    match = re.search(r"^## " + re.escape(heading) + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def row(table, tool):
    """The table row whose first cell is exactly `tool`."""
    for line in table.splitlines():
        if line.startswith("| `" + tool + "` |"):
            return line
    return ""


contract = open("CONTRACT.md").read()
run_tools = section(contract, "Tools for a run token")
person_tools = section(contract, "Tools for a personal token")

ret = row(run_tools, "return_task")
check(ret != "", "CONTRACT.md: a `return_task` row among the run tools")
check("`to`" in ret and "`reason`" in ret, "CONTRACT.md: the `return_task` row names `to` and `reason`")
check("`ask_question`" in ret, "CONTRACT.md: the `return_task` row sends a person's decision to `ask_question`")

record = next((l for l in run_tools.splitlines() if "only record" in l), "")
check(
    "`return_task`" in record and "last call wins" in run_tools,
    "CONTRACT.md: `return_task` only records, and among a verdict, a question and a return the last call wins",
)

answer = row(person_tools, "answer_question")
check("`send_on" in answer, "CONTRACT.md: the `answer_question` row names `send_on`")
check("mention" in answer.lower(), "CONTRACT.md: the `answer_question` row gives the mention rule")
check(row(person_tools, "comment_and_resume") != "", "CONTRACT.md: a `comment_and_resume` row among the person tools")

for path in ("skills/hulahoop/SKILL.md", "claude-code/skills/hulahoop/SKILL.md"):
    skill = open(path).read()
    in_run = section(skill, "Inside a Hulahoop run")
    bullet = next((l for l in in_run.splitlines() if l.startswith("- ") and "`return_task`" in l), "")
    check(bullet != "", path + ": a bullet under \"Inside a Hulahoop run\" says when to call `return_task`")
    check("`ask_question`" in bullet, path + ": that bullet says a person's decision is `ask_question`")
    person = section(skill, "In a person's own session")
    for tool in ("send_on", "comment_and_resume"):
        check("`" + tool in person, path + ": the person's session names `" + tool + "`")

changelog = section(open("CHANGELOG.md").read(), "0.1.0 (unreleased)")
check(
    all("`" + t in changelog for t in ("return_task", "send_on", "comment_and_resume")),
    "CHANGELOG.md: an entry naming `return_task`, `send_on` and `comment_and_resume`",
)

if failures:
    print(str(len(failures)) + " check(s) failed", file=sys.stderr)
    sys.exit(1)
