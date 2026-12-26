"""How much of the weekly Codex allowance is used. Printed at the start and end of a run."""
import json
import os
import subprocess
import threading
import time

_lock, _last = threading.Lock(), [0.0, None]


def used_percent(max_age=60):
    with _lock:
        if _last[1] is not None and time.time() - _last[0] < max_age:
            return _last[1]
        env = dict(os.environ, CODEX_HOME=os.path.expanduser(os.environ.get("REPLAY_CODEX_HOME", "~/.codex")))
        p = subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, text=True)
        timer = threading.Timer(30, p.kill)
        timer.start()
        try:
            def send(o):
                p.stdin.write(json.dumps(o) + "\n")
                p.stdin.flush()
            send({"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "replay", "version": "1"}}})
            p.stdout.readline()
            send({"method": "initialized"})
            send({"id": 2, "method": "account/rateLimits/read"})
            for line in p.stdout:
                d = json.loads(line)
                if d.get("id") == 2:
                    r = d["result"]["rateLimits"]
                    _last[:] = [time.time(), max(w["usedPercent"] for w in (r["primary"], r["secondary"]) if w)]
                    return _last[1]
        finally:
            timer.cancel()
            p.kill()
        raise RuntimeError("could not read the Codex allowance")
