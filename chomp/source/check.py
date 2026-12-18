"""Tiny deterministic cross-checks for README.md. Standard library only."""
from functools import lru_cache
from itertools import combinations_with_replacement


def cuts(t):
    for i, length in enumerate(t):
        for c in range(length):
            yield t[:i] + (tuple(min(c, x) for x in t[i:]) if c else ())


@lru_cache(None)
def losing(t):
    # Ordinary minimax. The empty board is excluded (suicide).
    return not any(child and losing(child) for child in cuts(t))


def gate_step(H, V, m):
    assert not V & 1
    carry = H & 1
    out = 0
    signs = [0, 0]
    for j in range(1, m):
        value = (H >> j) & 1
        if not (V >> j) & 1:
            if value != carry:
                signs[carry] |= 1 << j
            value, carry = value | carry, value & carry
        out |= value << (j - 1)
    out |= carry << (m - 1)
    # Independent mex update
    slot = 1
    while slot & (H | V):
        slot <<= 1
    assert out == (H | slot) >> 1
    return out, signs, slot.bit_length() - 1


def check_networks():
    # Every 2-phase forcing word with zero unblocked.
    # An orbit cycle cannot contain opposite mixed inputs on the same gate.
    cases = max_delay = max_period = 0
    for m in range(1, 7):
        n = 1 << m
        table = {(H, V): gate_step(H, V, m)
                 for H in range(n) for V in range(0, n, 2)}
        for v in range(0, n, 2):
            for w in range(0, n, 2):
                F = []
                for H in range(n):
                    a, s, _ = table[H, v]
                    b, t, _ = table[a, w]
                    F.append((b, s[0] | (t[0] << m), s[1] | (t[1] << m)))
                for H in range(n):
                    seen = {}
                    while H not in seen:
                        seen[H] = len(seen)
                        H = F[H][0]
                    a = seen[H]
                    p = len(seen) - a
                    assert a <= m**5
                    plus = minus = 0
                    for _ in range(p):
                        H, u, z = F[H]
                        plus |= u
                        minus |= z
                    assert not plus & minus
                    max_delay, max_period = max(a, max_delay), max(p, max_period)
                    cases += 1
    print("two-phase circuits and seeds", cases, "max transient", max_delay,
          "max period", max_period)


def play_check():
    # F(q,t) by recurrence on the second row and the shorter tails.
    @lru_cache(None)
    def target(q, t):
        if not q:
            return 1
        if t and t[0] > q:
            return target(q, tuple(min(q, v) for v in t))
        prev = target(q - 1, t)
        if prev < q:
            return prev
        row = {target(i, t) for i in range(q)}
        forced = {target(q, u) for u in cuts(t)}
        x = q
        while x in row or x in forced:
            x += 1
        assert x <= q + sum(t) + 1
        if q not in forced:
            m = 1 + sum(t)
            H = sum(1 << (a-q) for a in row if a >= q)
            V = sum(1 << (a-q) for a in forced if a >= q)
            out, _, k = gate_step(H, V, m)
            assert q+k == x
            assert out == sum(1 << (a-q-1) for a in row | {x} if a > q)
        return x

    count = 0
    for a in combinations_with_replacement(range(11), 6):
        t = tuple(v for v in reversed(a) if v)
        if t:
            q = t[1] if len(t) >= 2 else 0
            assert losing(t) == (target(q, t[2:]) == t[0]), t
            count += 1
    print("boards compared against direct minimax", count)


if __name__ == "__main__":
    check_networks()
    play_check()
