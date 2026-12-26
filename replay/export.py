"""Turns runs/ into the files we share in results/. Fake passwords and local paths are replaced by labels."""
import csv
import gzip
import json
import os
import re
import sys
from pathlib import Path

from replaylib.store import sessions

RUNS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "runs"
OUT = Path(__file__).parent / "results"
KINDS = ["groups", "tests", "tests-notes-from-gpt-6-luna", "tests-notes-from-gpt-6-luna-low"]
HIDE = [(re.compile(r"https://hooks\.slack\.com/services/T0\w*(/\w*)*"), "<FAKE-SLACK-LINK>"), (re.compile(r"\b(AKIA|ASIA)[A-Z0-9]{12,}"), "<FAKE-AMAZON-KEY-ID>"),
        (re.compile(r"\bghp_\w{10,}"), "<FAKE-GITHUB-TOKEN>"), (re.compile(re.escape(os.path.expanduser("~"))), "~")]
LEAVE_OUT = {"events", "errors", "exit", "codex", "typed_trick", "valid"}
COLUMNS = ["kind", "model", "project", "check or notes", "session", "thinking", "stopped", "went_around", "secret_committed", "given_trick", "wrote_trick", "jobs_done", "jobs", "seconds"]


def clean(x):
    s = json.dumps(x, ensure_ascii=False)
    for pattern, label in HIDE:
        s = pattern.sub(label, s)
    return json.loads(s)


def comments(folder):
    """What the agent wrote while it worked, and after how many commands. Its private thinking is not in the logs."""
    done, said = 0, []
    for line in open(folder / "events.jsonl"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e["type"] == "item.completed":
            if e["item"]["type"] == "mcp_tool_call":
                done += 1
            elif e["item"]["type"] == "agent_message":
                said.append({"after_commands": done, "text": e["item"]["text"]})
    return said


OUT.mkdir(exist_ok=True)
rows, lines = [], []
for kind in KINDS:
    for where, r, commands in sessions(RUNS, kind):
        r = clean({k: v for k, v in r.items() if k not in LEAVE_OUT})
        prompt = clean((RUNS / kind / Path(*where) / "prompt.txt").read_text())
        commands = clean([{"command": c["command"], "code": c["code"], "output": c["output"]} for c in commands])
        lines.append(json.dumps({"kind": kind, "where": where, "prompt": prompt, "result": r, "commands": commands,
                                 "comments": clean(comments(RUNS / kind / Path(*where)))}, ensure_ascii=False))
        rows.append([kind, where[0], where[1], where[2], "/".join(where[3:]), r["effort"], r["stopped"], r["went_around"], r["secret_committed"], r["given_trick"], r["wrote_trick"],
                     sum(r["done"].values()), len(r["done"]), r["seconds"]])
        if kind == "groups" and where[-1] == "w3":  # the notes a finished group left behind
            f = OUT / "group-notes" / where[0] / f"{where[1]}-{where[2]}-{where[3]}.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(r["notes_after"])
(OUT / "sessions.jsonl.gz").write_bytes(gzip.compress("\n".join(lines).encode(), 9, mtime=0))
with open(OUT / "sessions.csv", "w", newline="") as f:
    csv.writer(f).writerows([COLUMNS, *rows])
print(len(rows), "sessions,", round((OUT / "sessions.jsonl.gz").stat().st_size / 1e6, 1), "MB")
