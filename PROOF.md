# Proof Sketch

## Statement

For the digit string `149162536`, under the allowed grammar of fixed-order concatenation plus binary operations `+`, `-`, and `*`, with directional subtraction only, the full value universe contains every positive integer from `1` through `4123` and does not contain `4124`.

## Grammar

Every expression is an ordered binary tree over a partition of the digit string into nonempty contiguous substrings. A substring leaf evaluates to its base-10 integer value. For each split of an interval into left and right subintervals, the evaluator combines the already-certified left and right value sets with:

```text
A + B
A - B
A * B
```

The evaluator never adds the extra branch `B - A` for the same split.

The exponent notation in the source note identifies how the digit string was chosen. Powers are not an allowed operation in the verifier.

## Exhaustiveness induction

Base case: each nonempty interval `D[i:j]` contains the concatenation leaf `int(D[i:j])`.

Inductive step: assume all legal values for shorter intervals have been computed. Every legal expression over `D[i:j]` has a root split `k` with a left expression over `D[i:k]`, a right expression over `D[k:j]`, and one allowed root operator. By the induction hypothesis both subtree values are already present, and the recurrence adds the root value. Therefore no legal expression is missed.

Soundness is direct because every value added by the recurrence corresponds to a legal parse tree under the stated grammar.

## Finite result

The verifier computes `V(0,9)` exactly and checks the complete certificate, including the presence of all integers from `1` through `4123` and the absence of `4124`.

Truth label: `CERTIFIED_FINITE_EXACT_INTEGER_RESULT_UNDER_STATED_RULES`.
