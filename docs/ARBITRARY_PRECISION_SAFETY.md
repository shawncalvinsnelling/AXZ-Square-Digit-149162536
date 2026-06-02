# Arbitrary Precision Safety

The verifier runs on Python integers. Python integers are arbitrary-precision, subject to available memory.

For this exact full-universe final value set, the maximum absolute value is `149162536` and the maximum absolute bit length is `28`.

A separate runtime guard tests arithmetic above `2^64` in CI.
