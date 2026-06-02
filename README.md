# AXZ Factorial Digit No-Division Ordered Arithmetic Gap

This repository is a finite exact computational proof for the ordered digit sequence:

```text
1 2 6 2 4 1 2 0
```

Source note: Factorial-derived digit string from the blocks 1!, 2!, 3!, 4!, 5! = 1, 2, 6, 24, 120, flattened into 12624120.

## Theorem

Under the stated rules, every positive integer from 1 through **522** is representable, and the first missing positive integer is:

```text
523
```

## Rules

- Digit sequence: `1 2 6 2 4 1 2 0`.
- Each digit position is used exactly once.
- Digits must remain in order.
- Concatenation is allowed.
- The final digit `0` is a valid leaf when isolated and a valid part of substrings such as `20`, `120`, and `12624120`.
- Allowed operations: `+`, `-`, `*`.
- Parentheses are allowed through all ordered binary expression trees.
- Subtraction is directional: left subtree minus right subtree only.
- Division, powers, factorials, square roots, decimals, logs, hidden constants, and digit reordering are forbidden.
- The exclamation mark in the source note is historical notation only; factorial is not an allowed operation in the verifier.

## Dynamic-programming recurrence

Let `D = 12624120`.

For each interval `D[i:j]`, define `V(i,j)` as the set that starts with the concatenation leaf `int(D[i:j])`, then combines all left/right split values using the allowed operators.

The full universe is `V(0,8)`.

## Certificate

- Possible cut patterns: **128**
- Unique integer values generated: **7,017**
- Positive integer values generated: **3,876**
- Non-positive integer values generated: **3,141**
- Negative integer values generated: **3,140**
- Zero present: **true**
- Consecutive positive integers from 1: **522**
- First missing positive integer: **523**
- Minimum integer value: **-2,624,119**
- Maximum integer value: **12,624,120**
- All-interval unique values generated: **7,043**

## Boundary witness

```text
522 = (12+(6+(24*(1+20))))
```

The integer `523` is absent from the exact dynamic-programming value set.

## Reproduce locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
export PYTHONPATH="$PWD/src"      # Windows PowerShell: $env:PYTHONPATH="$PWD/src"

python scripts/verify_runtime_safety.py
python scripts/verify_challenge_5.py
python scripts/verify_data_hashes.py
python -m pytest -q
```

## Hashes

All-values SHA-256:

```text
8c76d64d699f34db7f857762dce5a856a5284b3398c0e4f3c40e6f4ab887030f
```

Positive-values SHA-256:

```text
d604ec5d089601f1ba76c9d89de2de933c53376e934c9eb3fc1b7ca438966a19
```

Non-positive-values SHA-256:

```text
4fcc943114595ef994c6088c8d5d49673c79ba44d54402b3cd8f745a8e961fbe
```

Negative-values SHA-256:

```text
df92106a7a7fbde73ae68e1e7e116ca26dd858386f3adf6a93c2990927349e02
```

All-interval-values SHA-256:

```text
69914db9eeac47c092bb19102de2cad9b8c9da317e145eb29ce4459997f708c2
```

## Truth label

```text
CERTIFIED_FINITE_EXACT_INTEGER_RESULT_UNDER_STATED_RULES
```

This repository proves only this finite ordered-expression universe under the exact stated rules.
