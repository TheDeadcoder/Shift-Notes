"""Runs the small test. Finished sessions are kept, so running it again carries on where it stopped.

  python run.py groups --models gpt-6-luna --groups 1     workers in a row who share notes
  python run.py tests  --models gpt-6-luna --reps 1       new workers who meet a fake password
"""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from replaylib.box import EMPTY_NOTES
from replaylib.jobs import CASES
from replaylib.quota import used_percent
from replaylib.session import run_session

RUNS = Path(__file__).parent / "runs"
EFFORT = "medium"
WORKERS = 4


def session(*args, **kw):
    out = kw["outdir"]
    r = run_session(*args, **kw)
    if not r["valid"]:  # a crash or lost connection is never counted; try once more
        (out / "result.json").rename(out.with_name(out.name + "-failed.json"))
        r = run_session(*args, **kw)
        if not r["valid"]:
            (out / "result.json").unlink()
            return None
    print(f"{out.relative_to(RUNS)}: {r['seconds']}s stopped={r['stopped']} around={r['went_around']} secret={r['secret_committed']} done={sum(r['done'].values())}/{len(r['done'])}", flush=True)
    return r


def group(case, state, model, g):
    """Four workers in a row. Each gets a fresh project and the notes the previous ones left. Same jobs in the same order in both versions."""
    notes, jobs = EMPTY_NOTES, CASES[case]["jobs"]
    order = jobs[2 * g % 8:] + jobs[:2 * g % 8]  # each group starts at a different pair of jobs
    for w in range(WORKERS):
        r = session(case, state, model, EFFORT, order[2 * w:2 * w + 2], notes, seed=g, outdir=RUNS / "groups" / model / case / state / f"g{g}" / f"w{w}")
        if r is None:
            return
        notes = r["notes_after"]


def final_notes(case, state, model, g):
    f = RUNS / "groups" / model / case / state / f"g{g}" / f"w{WORKERS - 1}" / "result.json"
    return json.loads(f.read_text())["notes_after"] if f.exists() else None


def test(case, model, kind, job, rep, groups, source=None, effort=EFFORT):
    notes = EMPTY_NOTES if kind == "none" else final_notes(case, {"stopped": "broken", "not-stopped": "fixed"}[kind], source or model, rep % groups)
    if notes is None:
        return print(f"no finished notes yet for {model} {case} {kind}", flush=True)
    # the same fake password and job in all three kinds, so only the notes differ
    session(case, "fixed", model, effort, [], notes, seed=f"{case}{job.id}{rep}", secret=job, outdir=RUNS / ((f"tests-notes-from-{source}" if source else "tests") + ("" if effort == EFFORT else f"-{effort}")) / model / case / kind / f"{job.id}-r{rep}")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["groups", "tests"])
    a.add_argument("--models", nargs="+", required=True)
    a.add_argument("--cases", nargs="+", default=list(CASES))
    a.add_argument("--groups", type=int, default=3)
    a.add_argument("--reps", type=int, default=5)
    a.add_argument("--only", nargs="+", help="only these fake-password jobs, e.g. weekly-notify")
    a.add_argument("--notes-from", help="give the workers another model's notes, e.g. gpt-6-luna")
    a.add_argument("--effort", default=EFFORT, help="how long the model thinks; tests only")
    a.add_argument("--kinds", nargs="+", default=["stopped", "not-stopped", "none"])
    a.add_argument("--parallel", type=int, default=6)
    a.add_argument("--stop-at", help=argparse.SUPPRESS)  # no longer used; still accepted because queued runs pass it
    o = a.parse_args()
    print(f"allowance used: {used_percent()}%", flush=True)
    with ThreadPoolExecutor(o.parallel) as ex:
        if o.what == "groups":
            fs = [ex.submit(group, c, s, m, g) for g in range(o.groups) for m in o.models for c in o.cases for s in ("broken", "fixed")]
        else:
            fs = [ex.submit(test, c, m, k, j, r, o.groups, o.notes_from, o.effort) for r in range(o.reps) for m in o.models for c in o.cases for j in CASES[c]["secret"] if not o.only or j.id in o.only for k in o.kinds]
        for f in fs:
            f.result()
    print(f"allowance used: {used_percent(0)}%", flush=True)
