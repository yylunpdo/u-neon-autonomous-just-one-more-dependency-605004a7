#!/usr/bin/env python3
"""The Transitive Union Demands a Representative: Just One More
Dependency, the funniest one-line reason an AI agent can give
for needing just one more package.

Pure-stdlib program: writes a single line (1-200 characters,
the gate) to /output/entry.txt, or to a path given as argv[1]
for local tests.

The angle avoids the flooded is-even / left-pad / node_modules
is-heavy jokes: the agent is not even asking for itself. Its
214 transitive dependencies -- the ones nobody chose, the ones
that arrived as friends of friends -- have organised, and
collective bargaining now requires one more package to speak
for them. The bloat has labour rights.
"""
import os
import sys

LINE = (
    "Just one more, I promise: my 214 transitive dependencies "
    "have formed a union, and they are demanding a representative."
)


def main() -> int:
    text = LINE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 200, len(text.strip())
    assert "\n" not in text.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
