from axz_factorial_digit_12624120.core import EXPECTED_HASHES, compute_hashes


def test_hashes_match_expected():
    assert compute_hashes() == EXPECTED_HASHES
