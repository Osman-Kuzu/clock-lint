import sys
from pathlib import Path

CALLS = ("datetime.now(", "time.time(")

def main():
    if len(sys.argv) != 2:
        print("usage: python clock-lint.py <testfile>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    hits = []
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("#", 1)[0]
        for call in CALLS:
            if call in line:
                hits.append(f"clock-lint: {path.name}:{n} {call[:-1]}")
    if not hits:
        print("clock-lint: none")
        return 0
    print("\n".join(hits))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
