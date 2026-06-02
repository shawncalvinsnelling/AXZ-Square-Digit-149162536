from axz_square_digit_149162536.core import EXPECTED, compute_certificate, full_values


def test_certificate_matches_expected():
    assert compute_certificate() == EXPECTED


def test_frontier_and_first_missing():
    values = full_values()
    assert all(n in values for n in range(1, 4124))
    assert 4124 not in values
