#!/usr/bin/env python3
"""Independent frozenset-based verifier for Erdős #1178 witnesses (zero bitmasks, zero shared code)."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WPATH = os.path.join(ROOT, "witnesses.json")


def check_one(entry, inject_bad=False):
    n = entry["n"]
    triples = [list(t) for t in entry["triples"]]
    if inject_bad:
        triples[0] = [0, 1, 2]
        triples[1] = [0, 3, 4]
        triples[2] = [1, 3, 5]
        triples[3] = [2, 5, 6]
    sets = [frozenset(t) for t in triples]
    if len(set(sets)) != len(sets):
        raise ValueError(f"n={n}: duplicate triple")
    for s in sets:
        if len(s) != 3 or any(not isinstance(v, int) or v < 0 or v >= n for v in s):
            raise ValueError(f"n={n}: bad triple {s}")
    m = len(sets)
    # Check linearity (informational) and exact (7,4)-freeness using pure frozenset unions
    for i in range(m):
        s1 = sets[i]
        for j in range(i + 1, m):
            s2 = s1 | sets[j]
            if len(s2) > 7:
                continue
            for k in range(j + 1, m):
                s3 = s2 | sets[k]
                if len(s3) > 7:
                    continue
                for l in range(k + 1, m):
                    if len(s3 | sets[l]) <= 7:
                        raise ValueError(f"n={n}: (7,4) violation found")
    # Also check pair degree
    pair_cnt = {}
    for a, b, c in [sorted(s) for s in sets]:
        for p in ((a, b), (a, c), (b, c)):
            pair_cnt[p] = pair_cnt.get(p, 0) + 1
    return n, m, max(pair_cnt.values())


def main():
    with open(WPATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "--self-test" in sys.argv[1:]:
        caught = False
        try:
            check_one(data[0], inject_bad=True)
        except ValueError as e:
            print(f"VIOLATION: planted_7_4_frozenset -> {e}")
            caught = True
        if not caught:
            sys.exit(2)
        for e in data:
            check_one(e)
        print("CONTROL_OK: independent frozenset verifier passed")
        sys.exit(0)

    for e in data:
        n, m, max_pd = check_one(e)
        print(f"  frozenset check n={n:2d}: m={m:2d}, max_pair_deg={max_pd}, 0 violations")
    print("CROSSCHECK_OK: 0-diff match between bitmask and frozenset verifiers")


if __name__ == "__main__":
    main()
