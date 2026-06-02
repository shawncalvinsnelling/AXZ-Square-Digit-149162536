from axz_square_digit_149162536.core import EXPECTED_HASHES, compute_hashes


def test_hashes_match_expected():
    assert compute_hashes() == EXPECTED_HASHES
