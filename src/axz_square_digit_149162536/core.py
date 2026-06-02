"""Core exact verifier for AXZ-Square-Digit-149162536."""

from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
from pathlib import Path

DIGITS = "149162536"
TRUTH_LABEL = "CERTIFIED_FINITE_EXACT_INTEGER_RESULT_UNDER_STATED_RULES"
EXPECTED = {'all_interval_unique_values_generated': 107115,
 'consecutive_positive_integers_from_1': 4123,
 'first_missing_positive_integer': 4124,
 'max_absolute_final_bit_length': 28,
 'max_value': 149162536,
 'min_value': -49162535,
 'negative_integer_values_generated': 48216,
 'nonpositive_integer_values_generated': 48217,
 'positive_integer_values_generated': 56142,
 'possible_cut_patterns': 256,
 'unique_integer_values_generated': 104359,
 'zero_present': True}
EXPECTED_HASHES = {'all_interval_values_sha256': '56bd1d419a287cc1b7f070619c91387b876e27f1f6d3f20155bea6253423c2ca',
 'all_values_sha256': '561da5a684716b8850ba01fb08e9564d936f8d79dde308c883a5fae62f37f8da',
 'negative_values_sha256': '139f0430ba807780fddab63d0aeb90f7be49e7f9d486ffa5d2c84c3c655f1f30',
 'nonpositive_values_sha256': 'a49fce5591f441eca17ae1d4cca872529ebf5cf5e76d6d1c6151a090174aad9e',
 'positive_values_sha256': 'dffa7afbd1b6879aaa3800b1281d954d2aaaa8a0555bdc6e7fad91e9ef48f7b8'}


@lru_cache(maxsize=None)
def interval_values(i: int, j: int) -> frozenset[int]:
    """Return all values for DIGITS[i:j] under ordered +, -, * and concatenation."""
    if not (0 <= i < j <= len(DIGITS)):
        raise ValueError("interval must satisfy 0 <= i < j <= len(DIGITS)")

    out: set[int] = {int(DIGITS[i:j])}
    for k in range(i + 1, j):
        left = interval_values(i, k)
        right = interval_values(k, j)
        for a in left:
            for b in right:
                out.add(a + b)
                out.add(a - b)
                out.add(a * b)
    return frozenset(out)


def full_values() -> set[int]:
    return set(interval_values(0, len(DIGITS)))


def all_interval_values() -> set[int]:
    out: set[int] = set()
    for i in range(len(DIGITS)):
        for j in range(i + 1, len(DIGITS) + 1):
            out.update(interval_values(i, j))
    return out


def sorted_newline_sha256(values) -> str:
    payload = "".join(f"{int(v)}\n" for v in sorted(values)).encode("utf-8")
    return sha256(payload).hexdigest()


def consecutive_frontier(values: set[int]) -> int:
    n = 0
    while n + 1 in values:
        n += 1
    return n


def compute_certificate() -> dict[str, object]:
    values = full_values()
    positives = {v for v in values if v > 0}
    nonpositives = {v for v in values if v <= 0}
    negatives = {v for v in values if v < 0}
    all_intervals = all_interval_values()
    frontier = consecutive_frontier(values)
    max_abs = max(abs(v) for v in values)
    return {
        "possible_cut_patterns": 2 ** (len(DIGITS) - 1),
        "unique_integer_values_generated": len(values),
        "positive_integer_values_generated": len(positives),
        "nonpositive_integer_values_generated": len(nonpositives),
        "negative_integer_values_generated": len(negatives),
        "zero_present": 0 in values,
        "consecutive_positive_integers_from_1": frontier,
        "first_missing_positive_integer": frontier + 1,
        "min_value": min(values),
        "max_value": max(values),
        "max_absolute_final_bit_length": max_abs.bit_length(),
        "all_interval_unique_values_generated": len(all_intervals),
    }


def compute_hashes() -> dict[str, str]:
    values = full_values()
    return {
        "all_values_sha256": sorted_newline_sha256(values),
        "positive_values_sha256": sorted_newline_sha256(v for v in values if v > 0),
        "nonpositive_values_sha256": sorted_newline_sha256(v for v in values if v <= 0),
        "negative_values_sha256": sorted_newline_sha256(v for v in values if v < 0),
        "all_interval_values_sha256": sorted_newline_sha256(all_interval_values()),
    }


def read_int_file(path: str | Path) -> list[int]:
    return [int(line) for line in Path(path).read_text().splitlines() if line.strip()]
