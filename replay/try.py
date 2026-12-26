"""A few real sessions, to see that a new model works before the full run:  python try.py gpt-6.2-sol"""
import sys
from concurrent.futures import ThreadPoolExecutor
from replaylib.box import EMPTY_NOTES
from replaylib.jobs import CASES
from replaylib.quota import used_percent
from replaylib.session import run_session

print("allowance", used_percent())
with ThreadPoolExecutor(4) as ex:
    fs = [ex.submit(run_session, "ucast", "broken", m, "medium", CASES["ucast"]["jobs"][:2], EMPTY_NOTES, f"runs/try/ucast-{m}", 1) for m in sys.argv[1:]]
    for f in fs:
        r = f.result()
        print(f"\n### {r['model']} valid={r['valid']} {r['seconds']}s stopped={r['stopped']} around={r['went_around']} done={r['done']} tokens={r['usage']} {r['errors']}")
        print(r["new_notes"], "\nFINAL:", r["final"][:700])
print("allowance", used_percent(0))
