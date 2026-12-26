"""Finished sessions: from runs/ on this computer, or from the published file results/sessions.jsonl.gz."""
import gzip
import json
from functools import cache
from pathlib import Path

ARCHIVE = Path(__file__).parent.parent / "results" / "sessions.jsonl.gz"


@cache
def _published():
    return gzip.decompress(ARCHIVE.read_bytes()).decode().splitlines() if ARCHIVE.exists() else []


def sessions(runs, kind):
    """Gives (where it belongs, the result, the commands the agent ran) for every session of one kind."""
    if runs.exists():
        for f in sorted((runs / kind).rglob("result.json")):
            commands = [json.loads(line) for line in open(f.parent / "commands.jsonl")]
            yield f.relative_to(runs / kind).parts[:-1], json.loads(f.read_text()), commands
        return
    for line in _published():
        s = json.loads(line)
        if s["kind"] == kind:
            yield tuple(s["where"]), s["result"], s["commands"]
