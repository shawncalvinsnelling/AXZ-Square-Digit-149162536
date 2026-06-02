# AXZ Square Digit No-Division Ordered Arithmetic Gap

This repository is a finite exact computational proof for the ordered digit sequence:

```text
1 4 9 1 6 2 5 3 6
```

Source note: Square-derived digit string from the square blocks 1^2, 2^2, 3^2, 4^2, 5^2, 6^2 = 1, 4, 9, 16, 25, 36, flattened into 149162536.

The exponent notation in the source note identifies how the digit string was chosen. Powers are not an allowed operation in the verifier.

## Theorem

Under the stated rules, every positive integer from 1 through **4123** is representable, and the first missing positive integer is:

```text
4124
```

## Rules

- Digit sequence: `1 4 9 1 6 2 5 3 6`.
- Each digit position is used exactly once.
- Digits must remain in order.
- Concatenation is allowed.
- Allowed operations: `+`, `-`, `*`.
- Parentheses are allowed through all ordered binary expression trees.
- Subtraction is directional: left subtree minus right subtree only.
- Division, powers, factorials, square roots, decimals, logs, hidden constants, and digit reordering are forbidden.
- The exponent notation in the source note is historical notation only; powers are not an allowed operation in the verifier.

## Dynamic-programming recurrence

Let `D = 149162536`.

For each interval `D[i:j]`, define `V(i,j)` as the set that starts with the concatenation leaf `int(D[i:j])`, then combines all left/right split values using the allowed operators.

The full universe is `V(0,9)`.

## Certificate

- Possible cut patterns: **256**
- Unique integer values generated: **104,359**
- Positive integer values generated: **56,142**
- Non-positive integer values generated: **48,217**
- Negative integer values generated: **48,216**
- Zero present: **true**
- Consecutive positive integers from 1: **4,123**
- First missing positive integer: **4,124**
- Minimum integer value: **-49,162,535**
- Maximum integer value: **149,162,536**
- All-interval unique values generated: **107,115**

## Boundary witness

```text
4123 = (1+((4+(9*((1+(6-2))*5)))*(3*6)))
```

The integer `4124` is absent from the exact dynamic-programming value set.

## Reproduce locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
export PYTHONPATH="$PWD/src"      # Windows PowerShell: $env:PYTHONPATH="$PWD/src"

python scripts/verify_runtime_safety.py
python scripts/verify_challenge_6.py
python scripts/verify_data_hashes.py
python -m pytest -q
```

## Hashes

All-values SHA-256:

```text
561da5a684716b8850ba01fb08e9564d936f8d79dde308c883a5fae62f37f8da
```

Positive-values SHA-256:

```text
dffa7afbd1b6879aaa3800b1281d954d2aaaa8a0555bdc6e7fad91e9ef48f7b8
```

Non-positive-values SHA-256:

```text
a49fce5591f441eca17ae1d4cca872529ebf5cf5e76d6d1c6151a090174aad9e
```

Negative-values SHA-256:

```text
139f0430ba807780fddab63d0aeb90f7be49e7f9d486ffa5d2c84c3c655f1f30
```

All-interval-values SHA-256:

```text
56bd1d419a287cc1b7f070619c91387b876e27f1f6d3f20155bea6253423c2ca
```

## Truth label

```text
CERTIFIED_FINITE_EXACT_INTEGER_RESULT_UNDER_STATED_RULES
```

This repository proves only this finite ordered-expression universe under the exact stated rules.
