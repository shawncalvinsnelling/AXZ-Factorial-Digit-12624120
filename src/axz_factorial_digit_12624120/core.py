"""Core exact verifier for AXZ-Factorial-Digit-12624120."""

from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
from pathlib import Path

DIGITS = "12624120"
TRUTH_LABEL = "CERTIFIED_FINITE_EXACT_INTEGER_RESULT_UNDER_STATED_RULES"
EXPECTED = {'all_interval_unique_values_generated': 7043,
 'consecutive_positive_integers_from_1': 522,
 'first_missing_positive_integer': 523,
 'max_absolute_final_bit_length': 24,
 'max_value': 12624120,
 'min_value': -2624119,
 'negative_integer_values_generated': 3140,
 'nonpositive_integer_values_generated': 3141,
 'positive_integer_values_generated': 3876,
 'possible_cut_patterns': 128,
 'unique_integer_values_generated': 7017,
 'zero_present': True}
EXPECTED_HASHES = {'all_interval_values_sha256': '69914db9eeac47c092bb19102de2cad9b8c9da317e145eb29ce4459997f708c2',
 'all_values_sha256': '8c76d64d699f34db7f857762dce5a856a5284b3398c0e4f3c40e6f4ab887030f',
 'negative_values_sha256': 'df92106a7a7fbde73ae68e1e7e116ca26dd858386f3adf6a93c2990927349e02',
 'nonpositive_values_sha256': '4fcc943114595ef994c6088c8d5d49673c79ba44d54402b3cd8f745a8e961fbe',
 'positive_values_sha256': 'd604ec5d089601f1ba76c9d89de2de933c53376e934c9eb3fc1b7ca438966a19'}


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
