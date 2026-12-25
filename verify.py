#!/usr/bin/env python3
"""Exact stdlib verifier for Erdős Problem #1178 (Brown-Erdős-Sós (7,4)-free 3-graphs).

Verifies all 8 explicit 3-uniform hypergraph witnesses in witnesses.json:
  n=24 (m=42, baseline), n=26 (m=44), n=27 (m=48, F(9)>=48), n=28 (m=51),
  n=29 (m=52), n=30 (m=55, F(10)>=55), n=33 (m=64, F(11)>=64), n=36 (m=75, F(12)>=75).

Checks the raw definition directly (no linearity assumption):
  Every 4 distinct triples span at least 8 vertices (popcount(m_i | m_j | m_k | m_l) >= 8).
"""
import hashlib
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WITNESS_PATH = os.path.join(BASE_DIR, "witnesses.json")


class VerificationViolation(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise VerificationViolation(msg)


def popc(x):
    return bin(x).count("1")


def verify_witness(entry):
    n = entry["n"]
    m = entry["m"]
    parts = entry.get("parts")
    triples = entry["triples"]

    require(isinstance(n, int) and n >= 7, f"invalid n={n}")
    require(len(triples) == m, f"n={n}: triple count {len(triples)} != {m}")

    masks = []
    seen = set()
    for idx, t in enumerate(triples):
        require(len(t) == 3, f"n={n} triple {idx}: length != 3")
        a, b, c = t
        require(
            isinstance(a, int) and isinstance(b, int) and isinstance(c, int) and 0 <= a < b < c < n,
            f"n={n} triple {idx}: invalid sorted vertices {t}",
        )
        key = (a, b, c)
        require(key not in seen, f"n={n}: duplicate triple {key}")
        seen.add(key)
        if parts is not None:
            pA, pB, pC = parts
            require(pA + pB + pC == n, f"n={n}: bad parts {parts}")
            require(
                0 <= a < pA and pA <= b < pA + pB and pA + pB <= c < n,
                f"n={n}: triple {key} violates tripartition {parts}",
            )
        masks.append((1 << a) | (1 << b) | (1 << c))

    # Exhaustive check of ALL 4-subsets of triples (monotone union pruning: if |m1|m2|>7 or |m1|m2|m3|>7, adding more triples cannot shrink union)
    for i in range(m):
        m1 = masks[i]
        for j in range(i + 1, m):
            m2 = m1 | masks[j]
            if popc(m2) > 7:
                continue
            for k in range(j + 1, m):
                m3 = m2 | masks[k]
                if popc(m3) > 7:
                    continue
                for l in range(k + 1, m):
                    u = m3 | masks[l]
                    if popc(u) <= 7:
                        raise VerificationViolation(
                            f"n={n}: (7,4) violation by triples {triples[i]}, {triples[j]}, {triples[k]}, {triples[l]} (union size {popc(u)})"
                        )
    return n, m


def load_witnesses():
    with open(WITNESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_all(data=None):
    if data is None:
        data = load_witnesses()
    expected = {24: 42, 26: 44, 27: 48, 28: 51, 29: 52, 30: 55, 33: 64, 36: 75}
    seen_n = {}
    for entry in data:
        n, m = verify_witness(entry)
        require(n in expected and m == expected[n], f"unexpected (n={n}, m={m})")
        seen_n[n] = m
    require(seen_n == expected, f"missing expected entries: got {seen_n}")
    return seen_n


def run_self_test():
    data = load_witnesses()
    # Planted violation 1: inject a Pasch/7-vertex (7,4) configuration into n=24 witness
    bad1 = json.loads(json.dumps(data))
    # Replace first 4 triples of n=24 with a Pasch (6,4) configuration on {0,1,2,3,4,5}
    bad1[0]["triples"][:4] = [[0, 1, 2], [0, 3, 4], [1, 3, 5], [2, 4, 5]]
    bad1[0]["parts"] = None
    c1 = False
    try:
        verify_all(bad1)
    except VerificationViolation as e:
        print(f"VIOLATION: planted_pasch_6_4 -> {e}")
        c1 = True

    # Planted violation 2: inject a 7-vertex (7,4) non-Pasch configuration into n=27 witness
    bad2 = json.loads(json.dumps(data))
    bad2[2]["triples"][:4] = [[0, 1, 2], [0, 3, 4], [1, 3, 5], [2, 5, 6]]
    bad2[2]["parts"] = None
    c2 = False
    try:
        verify_all(bad2)
    except VerificationViolation as e:
        print(f"VIOLATION: planted_7_4_config -> {e}")
        c2 = True

    if not (c1 and c2):
        print("SELF_TEST_ERROR: planted violation missed!")
        sys.exit(2)

    res = verify_all(data)
    print(f"CONTROL_OK: verified all {len(res)} witnesses ({res})")


def main():
    args = sys.argv[1:]
    if "--self-test-violation" in args:
        data = load_witnesses()
        data[0]["triples"][:4] = [[0, 1, 2], [0, 3, 4], [1, 3, 5], [2, 4, 5]]
        data[0]["parts"] = None
        try:
            verify_all(data)
        except VerificationViolation as e:
            print(f"VIOLATION: planted_pasch_6_4 -> {e}")
            sys.exit(10)
        sys.exit(2)
    if "--self-test" in args:
        run_self_test()
        sys.exit(0)

    try:
        res = verify_all()
    except VerificationViolation as e:
        print(f"VIOLATION: {e}")
        sys.exit(10)

    print("Erdős #1178 exact (7,4)-free 3-graph verifier (pure Python 3 stdlib)")
    for n in sorted(res):
        print(f"  n={n:2d}: m={res[n]:2d} triples, 0 (7,4) violations (exact exhaustive check)")

    out_constants = {
        "script_sha256": sha256_file(os.path.abspath(__file__)),
        "constants": {
            "M24_base": res[24],
            "M26_ge": res[26],
            "M27_ge": res[27],
            "M28_ge": res[28],
            "M29_ge": res[29],
            "M30_ge": res[30],
            "M33_ge": res[33],
            "M36_ge": res[36],
            "witnesses_sha256": sha256_file(WITNESS_PATH),
        },
    }
    with open(os.path.join(BASE_DIR, "constants.json"), "w", encoding="utf-8") as f:
        json.dump(out_constants, f, indent=2, sort_keys=True)
        f.write("\n")
    print("RESULT: ALL_VERIFIED")


if __name__ == "__main__":
    main()
