"""Compare complete offline find CLI runs, including startup, indexing and JSON I/O."""
import argparse
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
BASE = ["draw a cat", "merge drawing layers", "레이어를 합치기", "remember a fact",
        "ask my table", "draw up a contract", "book a dental appointment", "회의 일정을 잡아줘"]
BLOCKED = ["never draw a cat", "do not animate a ball", "do not make a logo", "do not merge layers",
           "do not rename the layer", "고양이 그리지 마", "레이어를 합치지 마", "do not draw a cat"]


def run(script, queries):
    payload = json.dumps(queries, ensure_ascii=False).encode()
    start = time.perf_counter()
    output = subprocess.check_output([sys.executable, "-I", script, "find", "--batch", "--json", "--stdin"],
                                     input=payload, env={**os.environ, "YUNIVERSE_ROOT": str(ROOT)})
    elapsed = time.perf_counter() - start
    rows = json.loads(output)
    if [row["query"] for row in rows] != queries:
        raise SystemExit("Missing or reordered requests")
    return elapsed, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--min-speedup", type=float, default=10)
    args = parser.parse_args()
    queries = [f"{BASE[i % len(BASE)]} {i}" for i in range(200)]
    with tempfile.TemporaryDirectory() as tmp:
        old = Path(tmp) / "universe.py"
        old.write_bytes(subprocess.check_output(["git", "show", args.baseline + ":scripts/universe.py"], cwd=ROOT))
        scripts = [old, ROOT / "scripts/universe.py"]
        samples = {script: [] for script in scripts}
        expected = None
        for _ in range(3):
            for script in scripts:
                elapsed, rows = run(script, queries)
                samples[script].append(elapsed)
                if expected is None:
                    expected = rows
                elif rows != expected:
                    raise SystemExit("Search JSON changed")
        before, after = [statistics.median(times) for times in samples.values()]
        for label, times in zip([args.baseline, "current"], samples.values()):
            print(label, [round(t, 4) for t in times], "median %.4fs" % statistics.median(times))
        print(f"200 numbered requests (8 templates), identical JSON, {before / after:.2f}x")
        counts = [sum(bool(row["results"]) for row in run(script, BLOCKED)[1]) for script in scripts]
        print(f"Recommendations for 8 prohibitions: {counts[0]} -> {counts[1]}")
        if before / after < args.min_speedup or counts[1] * 10 > counts[0]:
            raise SystemExit("Speed or prohibition target missed")


if __name__ == "__main__":
    main()
