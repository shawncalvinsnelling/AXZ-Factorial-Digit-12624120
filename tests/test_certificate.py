from axz_factorial_digit_12624120.core import EXPECTED, compute_certificate, full_values


def test_certificate_matches_expected():
    assert compute_certificate() == EXPECTED


def test_frontier_and_first_missing():
    values = full_values()
    assert all(n in values for n in range(1, 523))
    assert 523 not in values
