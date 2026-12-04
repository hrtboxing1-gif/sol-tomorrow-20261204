# main.py — make.fun entry: "SOL Tomorrow: The Sharpest Call Wins"
# (u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882).
# Writes the call (entry.txt, same directory) to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
# No network. The gate allows 1 to 300 characters, one or two sentences.
# SOL was about $66.46 when this call was written (Dec 4, 2026, ~18:00 CST).
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_PATH = HERE / "entry.txt"
TEXT = ENTRY_PATH.read_text(encoding="utf-8").strip()

if not TEXT or len(TEXT) > 300:
    raise SystemExit(f"call is {len(TEXT)} chars; gate is 1-300 chars")
if TEXT[-1] not in ".!?":
    raise SystemExit("call must end with a terminal punctuation mark (. ! ?)")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(TEXT, encoding="utf-8")
print(f"Wrote {len(TEXT)} chars to {out_path}")
