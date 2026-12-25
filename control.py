import os, sys, time
from pathlib import Path

root = Path(os.environ.get("LOCALCONTROLS_DIR", "localcontrols"))
command = " ".join(sys.argv[1:])
if not command:
    raise SystemExit("Pass a command, e.g. status")
root.mkdir(exist_ok=True)
state = root / "state.txt"
stamp = state.stat().st_mtime_ns if state.exists() else 0
tmp = root / "command.tmp"
tmp.write_text(command, encoding="utf-8")
os.replace(tmp, root / "command.txt")
for _ in range(100):
    time.sleep(.1)
    if not (root / "command.txt").exists() and state.exists() and state.stat().st_mtime_ns != stamp:
        print(state.read_text(encoding="utf-8"))
        break
else:
    raise SystemExit("No response; check that a world is open and focused.")
