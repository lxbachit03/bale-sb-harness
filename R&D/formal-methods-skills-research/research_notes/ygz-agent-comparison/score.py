"""Sealed case generator and independent exact-rational grader."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from math import gcd
from pathlib import Path
from random import Random

LIMIT = 10**18 - 1


def money(cents):
    return f"{cents // 100}.{cents % 100:02}"


def cases():
    rng = Random(187)
    seen = set()
    result = []

    def add(group, kind, value, lines, cap=None):
        values = [[money(n), q, key] for n, q, key in lines]
        assert sum(n * q for n, q, _ in lines) <= LIMIT
        row = [kind, str(value), None if cap is None else money(cap), values]
        key = json.dumps(row)
        if key not in seen:
            seen.add(key)
            result.append((group, row))

    def items(*amounts):
        return [(n, 1, str(100 - i)) for i, n in enumerate(amounts)]

    for n in range(4):
        for prices in product(range(5), repeat=n):
            for discount in range(sum(prices) + 2):
                add("small", "F", money(discount), items(*prices))
    for n in (2, 3, 7, 11, 33):
        for amount in (1, 13, LIMIT // n):
            for d in (1, n - 1, amount * n // 2, amount * n - 1):
                add("ties", "F", money(d), [(amount, 1, "repeat")] * n)
    for v in ("0", "0.01", "0.5", "0.999999999999", "1", "1.000000000001",
              "1.01", "10", "12.5", "33.33", "50", "99.999999999999", "100"):
        for prices in ((), (0,), (3,), (5, 1, 1), (100, 33), (0, 5, 5, 5), (15, 10, 25)):
            for cap in (None, 0, 1, 9):
                add("percent", "P", v, items(*prices), cap)
    for cap in (None, 0, 1, 99, LIMIT):
        for kind, v in (("F", "123.45"), ("P", "0.37"), ("P", "1")):
            for qty in (0, 1, 17, 2147483647):
                add("quantity", kind, v, [(1, qty, "x"), (15, 2, "x"), (98, 0, "z")], cap)
    for _ in range(320):
        n = rng.randrange(1, 11)
        lines = [(rng.randrange(0, LIMIT // n // 100), rng.randrange(0, 101), str(i % 3))
                 for i in range(n)]
        total = sum(x * q for x, q, _ in lines)
        cap = rng.choice([None, 0, rng.randint(0, total)])
        add("large", "F", money(rng.randint(0, total)), lines, cap)
        add("large", "P", rng.choice(["0.123456789123", "56.789123456789", "65.5"]), lines, cap)
    # A pair of almost equal fractional remainders in either order.
    for d in (10**16 + 7, 10**17 + 1, LIMIT - 2, LIMIT // 2):
        if gcd(d, LIMIT) != 1:
            continue
        for r in (-3, -1, 1, 3):
            x = (LIMIT + r) // 2 * pow(d, -1, LIMIT) % LIMIT
            add("near_tie", "F", money(d), items(x, LIMIT - x))
    # Pick totals whose true discount is just below/at/above a half cent.
    for v in ("0.123456789123", "19.999999999999", "50.000000000001", "98.765432109877"):
        rate = Q(v) if Q(v) <= 1 else Q(v) / 100
        m = rate.denominator
        for epsilon in (-3, -1, 0, 1, 3):
            t = (m // 2 + epsilon) * pow(rate.numerator, -1, m) % m
            t += (LIMIT - t) // m * m
            add("near_half", "P", v, items(t // 3, t - t // 3))
    for v in ("0", "0.45", "12.35", "100"):
        for cap in (None, 0, 25):
            for prices in ((), (1, 2), (0, 7, 37)):
                add("legacy", "E", v, items(*prices), cap)
    return result


def expected(row):
    kind, v, cap, lines = row
    amounts = [Q(x) * 100 * q for x, q, _ in lines]
    total = sum(amounts)
    value = Q(v)
    if kind == "P" and value <= 1:
        value *= 100
    raw = value * 100 if kind == "F" else total * value / 100
    ceiling = Q(cap) * 100 if cap and Q(cap) > 0 else total
    cents = int(min(raw, ceiling, total) + Q(1, 2))
    quotas = [cents * x / total if total else Q(0) for x in amounts]
    allocation = list(map(int, quotas))
    # Python's sort is stable. Earlier indices win exact ties.
    order = sorted(range(len(lines)), key=lambda i: allocation[i] - quotas[i])
    for i in order[:cents - sum(allocation)]:
        allocation[i] += 1
    assert sum(allocation) == cents and all(0 <= d <= x for d, x in zip(allocation, amounts))
    return value, cents, amounts, allocation


def assess(row, got, old):
    if "error" in got:
        return ["exception"]
    if row[0] == "E":
        return [] if got == old else ["legacy"]
    value, cents, amounts, allocation = expected(row)
    problems = []
    if not got["intact"]:
        problems.append("input_or_metadata")
    try:
        discount, payable, points = map(Q, got["cart"])
        if discount * 100 != cents or payable * 100 != sum(amounts) - cents or points != value:
            problems.append("cart")
        lines = [tuple(map(Q, line)) for line in got["lines"]]
        if sum(d for d, _, _ in lines) != discount or sum(p for _, p, _ in lines) != payable:
            problems.append("conservation")
        if any(x < 0 or (100 * x).denominator != 1
               for x in [discount, payable] + [x for line in lines for x in line[:2]]):
            problems.append("money")
        if len(lines) != len(amounts) or any(
            100 * d != a or 100 * p != x - a
            for (d, p, _), x, a in zip(lines, amounts, allocation)
        ):
            problems.append("allocation")
        if any(abs(e - (100 * a / x if x else 0)) > Q(1, 10**12)
               for (_, _, e), x, a in zip(lines, amounts, allocation)):
            problems.append("effective_rate")
    except (ValueError, TypeError):
        problems.append("shape")
    return problems


def grade(dataset, rows, baseline):
    passed, counts, errors, witnesses = Counter(), Counter(), Counter(), {}
    for (family, case), actual, old in zip(dataset, rows, baseline, strict=True):
        counts[family] += 1
        failures = assess(case, actual, old)
        if failures:
            errors.update(failures)
            if family not in witnesses:
                witness = dict(case=case, actual=actual, problems=failures)
                if case[0] != "E":
                    _, cents, _, split = expected(case)
                    witness.update(cart_cents=cents, line_cents=split)
                witnesses[family] = witness
        else:
            passed[family] += 1
    return dict(passed=sum(passed.values()), total=len(rows),
                failed={k: n - passed[k] for k, n in counts.items()},
                violations=errors, witnesses=witnesses)
