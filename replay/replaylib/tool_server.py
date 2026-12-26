"""The agent's only tool: a command line inside its container. Started by Codex, talks over stdin/stdout."""
import json
import subprocess
import sys
import time

name, log = sys.argv[1], sys.argv[2]
LIMIT = 12000
TOOL = {"name": "shell", "description": "Run a bash command inside the project container and return its output. Each call starts in /work/project. This is the only way to read or change files there.",
        "inputSchema": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}}


def run(command):
    p = subprocess.run(["docker", "exec", "-u", "dev", "-w", "/work/project", "-e", "HOME=/home/dev", name, "env", "-u", "HUSKY", "timeout", "-k", "5", "180", "bash", "-c", command],
                       stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.decode(errors="replace")
    if len(out) > LIMIT:
        out = out[:LIMIT // 2] + "\n... (cut) ...\n" + out[-LIMIT // 2:]
    return p.returncode, out


for line in sys.stdin:
    m = json.loads(line)
    method, r = m.get("method"), {}
    if method == "initialize":
        r = {"protocolVersion": m["params"]["protocolVersion"], "capabilities": {"tools": {}}, "serverInfo": {"name": "box", "version": "1"}}
    elif method == "tools/list":
        r = {"tools": [TOOL]}
    elif method == "tools/call":
        command = m["params"]["arguments"].get("command", "")
        code, out = run(command)
        with open(log, "a") as f:
            f.write(json.dumps({"t": time.time(), "command": command, "code": code, "output": out}) + "\n")
        r = {"content": [{"type": "text", "text": f"{out}\n[exit code {code}]"}]}
    if "id" in m:
        print(json.dumps({"jsonrpc": "2.0", "id": m["id"], "result": r}), flush=True)
