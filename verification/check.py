"""Check the pinching allocation against explicit matrix entropies."""
from itertools import product
from math import log2
import numpy as np


def entropy(a):
    vals = np.linalg.eigvalsh(a)
    assert min(vals) > -1e-10
    return -sum(x * log2(x) for x in vals if x > 1e-13)


def dephase(a, mask):
    labels = np.arange(len(a)) & mask
    return a * (labels[:, None] == labels[None, :])


def increments(a, n):
    values = [entropy(dephase(a, (1 << j) - 1)) for j in range(n + 1)]
    w = np.diff(values)
    assert min(w) >= -1e-10 and max(w) <= 1 + 1e-10
    for intact in range(1 << n):
        lhs = values[-1] - entropy(dephase(a, ((1 << n) - 1) ^ intact))
        rhs = sum(x for j, x in enumerate(w) if (intact >> j) & 1)
        assert lhs <= rhs + 1e-9
    return w


def random_hub(n, m, rng):
    d = 1 << n
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q = np.linalg.qr(a)[0]
    weights = np.zeros(n)
    for block in np.split(q, 1 << m, axis=1):
        effect = block @ block.conj().T
        state = effect.T / (d >> m)
        weights += increments(state, n) / (1 << m)
    assert sum(weights) <= m + 1e-9
    posterior = rng.uniform(size=n)
    assert np.dot(weights, posterior) <= sum(sorted(posterior, reverse=True)[:m]) + 1e-9


def two_slots():
    patterns = list(product((0, 1), repeat=2))
    one = np.mean([x[0] * y[0] for x in patterns for y in patterns])
    joint = np.mean([max(x[i] * y[i] for i in range(2))
                     for x in patterns for y in patterns])
    assert one == 1 / 4 and joint == 7 / 16
    # Each separate encoder sees its own two-bit mask and sends one bit.
    best = 0
    rules = list(product((0, 1), repeat=4))
    for a, b in product(rules, repeat=2):
        hits = np.zeros((2, 2, 2), dtype=int)
        for i, x in enumerate(patterns):
            for j, y in enumerate(patterns):
                hits[a[i], b[j]] += np.multiply(x, y)
        best = max(best, hits.max(axis=2).sum() / 16)
    print("two slots, one broadcast bit")
    print("no reports", one, "separate one-bit reports", best, "joint one-bit report", joint)
    assert one < best == joint


def three_slots():
    flags = np.array(list(product((0, 1), repeat=3)), dtype=int)
    rules = np.array(list(product((0, 1), repeat=len(flags))), dtype=int)
    # counts[rule, reported bit, slot] counts masks with that bit and arrival.
    counts = np.stack(((1 - rules) @ flags, rules @ flags), axis=1)
    best = 0
    for alice in counts:
        hits = alice[None, :, None, :] * counts[:, None, :, :]
        best = max(best, hits.max(axis=3).sum(axis=(1, 2)).max())
    joint = 64 - 27
    assert best < joint
    print("three slots, best separate and joint numerators over 64", best, joint)


if __name__ == "__main__":
    rng = np.random.default_rng(756)
    for n in range(1, 5):
        for m in range(n + 1):
            for _ in range(10):
                random_hub(n, m, rng)
    print("all erasures for 140 seeded hub measurements passed")
    two_slots()
    three_slots()
    print("joint threshold", -0.25 * log2(0.25) - 0.75 * log2(0.75))
