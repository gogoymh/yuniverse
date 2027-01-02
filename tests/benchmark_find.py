"""Compare complete offline find CLI runs, including startup, indexing and JSON I/O."""
import argparse
import json
import os
from pathlib import Path
import platform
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


def run(script, queries, ndjson=False):
    if ndjson:
        payload = "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in queries).encode()
    else:
        payload = json.dumps(queries, ensure_ascii=False).encode()
    start = time.perf_counter()
    output = subprocess.check_output([sys.executable, "-I", script, "find", "--batch", "--json",
                                      "--ndjson" if ndjson else "--stdin"],
                                     input=payload, env={**os.environ, "YUNIVERSE_ROOT": str(ROOT)})
    elapsed = time.perf_counter() - start
    rows = json.loads(output)
    if [row["query"] for row in rows] != queries:
        raise SystemExit("Missing or reordered requests")
    return elapsed, rows


def measure_capacity(old, current):
    """Time one invocation per size against the same local records, excluding input generation."""
    print(platform.platform(), "Python", platform.python_version())
    frames = ["I said", "Note", "For this request", "What I said", "As I said", "One note",
              "Please note", "Please remember", "To remember", "New note", "Keep in mind",
              "One thing", "Caution", "Reminder", "FYI"]
    actions = ["do not draw a cat", "do not animate a ball", "do not merge layers",
               "don't make a logo", "never draw a cat"]
    queries = [f"{frame}: {action}" for frame in frames for action in actions]
    for label, script in [("baseline", old), ("current", current)]:
        rows = run(script, queries)[1]
        print(label, "framed prohibitions:", sum(r["status"] == "found" for r in rows), "/", len(rows))

    requests = [f"draw a cat sample{i}" if i % 2 else f"은행 잔액 sample{i}" for i in range(200_000)]
    env = {**os.environ, "YUNIVERSE_ROOT": str(ROOT)}
    for label, script, flag, sizes in [
        ("baseline", old, "--stdin", (20_000, 20_001, 200_000)),
        ("current", current, "--stdin", (20_000, 20_001)),
        ("current", current, "--ndjson", (200_000, 2_000_000, 2_000_001)),
    ]:
        for size in sizes:
            if size > len(requests):
                # Exercise the line limit separately from the distinct-query workload.
                payload = b'"draw a cat"\n' * size
            elif flag == "--stdin":
                payload = json.dumps(requests[:size], ensure_ascii=False).encode()
            else:
                payload = "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in requests[:size]).encode()
            start = time.perf_counter()
            result = subprocess.run([sys.executable, "-I", script, "find", "--batch", "--json", flag],
                                    input=payload, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, env=env)
            elapsed = time.perf_counter() - start
            print(label, flag, size, "exit", result.returncode, f"{elapsed:.3f}s", flush=True)
            limit = 20_000 if flag == "--stdin" else 2_000_000
            if result.returncode != (0 if size <= limit else 2):
                raise SystemExit(result.stderr.decode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--capacity", action="store_true", help="measure batch limits and framed prohibitions")
    modes.add_argument("--repeated-batch", action="store_true", help="cycle through 1,024 requests in 20,000 NDJSON lines")
    parser.add_argument("--min-speedup", type=float, default=10)
    args = parser.parse_args()
    if args.repeated_batch:
        actions = ["draw a cat", "레이어를 합치기", "animate a ball", "make a logo"]
        queries = [f"{actions[i % 4]} sample{i % 1024}" for i in range(20_000)]
        label = "20,000 NDJSON requests (1,024 distinct)"
        print(platform.platform(), "Python", platform.python_version())
    else:
        queries = [f"{BASE[i % len(BASE)]} {i}" for i in range(200)]
        label = "200 numbered requests (8 templates)"
    with tempfile.TemporaryDirectory() as tmp:
        old = Path(tmp) / "universe.py"
        old.write_bytes(subprocess.check_output(["git", "show", args.baseline + ":scripts/universe.py"], cwd=ROOT))
        scripts = [old, ROOT / "scripts/universe.py"]
        if args.capacity:
            return measure_capacity(*scripts)
        samples = {script: [] for script in scripts}
        expected = None
        for _ in range(3):
            for script in scripts:
                elapsed, rows = run(script, queries, ndjson=args.repeated_batch)
                samples[script].append(elapsed)
                if expected is None:
                    expected = rows
                elif rows != expected:
                    raise SystemExit("Search JSON changed")
        before, after = [statistics.median(times) for times in samples.values()]
        for version, times in zip([args.baseline, "current"], samples.values()):
            print(version, [round(t, 4) for t in times], "median %.4fs" % statistics.median(times))
        print(f"{label}, identical JSON, {before / after:.2f}x")
        if before / after < args.min_speedup:
            raise SystemExit("Speed target missed")
        if args.repeated_batch:
            return
        counts = [sum(bool(row["results"]) for row in run(script, BLOCKED)[1]) for script in scripts]
        print(f"Recommendations for 8 prohibitions: {counts[0]} -> {counts[1]}")
        if counts[1] * 10 > counts[0]:
            raise SystemExit("Prohibition target missed")


if __name__ == "__main__":
    main()
