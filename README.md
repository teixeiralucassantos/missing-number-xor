# missing-number-xor

Finding the single missing number from a list containing `n`
distinct numbers taken from the range `0` to `n` (inclusive),
built entirely from scratch using bitwise XOR.

## Decisions worth knowing

- **Two XOR properties make this work**: `x ^ x == 0` (a value
  XORed with itself cancels out to zero), and XOR is associative
  and commutative (the order values are XORed together in doesn't
  matter).
- **XORing together every index from `0` to `n`, and separately
  every value actually present in the input, then XORing those two
  results together**, makes every number that *is* present in the
  input appear exactly twice overall (once as an index, once as a
  value) - and since each pair cancels to zero, only the missing
  number's single, unpaired appearance (as an index with no
  matching value) survives.
- **No sorting, no extra set or array, and no risk of integer
  overflow** that a sum-based approach ("expected sum minus actual
  sum") could have for very large inputs - XOR of bounded-size
  integers never overflows the way repeated addition can in a
  fixed-width integer type (not a practical concern in Python's
  arbitrary-precision integers, but a real one in many other
  languages, and worth noting as part of why XOR is the classic
  textbook solution to this problem).

## Usage

```python
from missing_number_xor import find_missing_number

find_missing_number([3, 0, 1])  # 2
find_missing_number([0, 1])     # 2 (missing number is the largest possible value)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a raffle-ticket-
missing-number scenario, edge-of-range cases (missing number is
`0` or the largest value), a single-element case, and 200 random
sequences (a complete range with one randomly chosen value
removed and the rest shuffled) matched against the exact known
removed value.

- `test_many_random_sequences_find_the_exact_removed_value` is
  the strongest available correctness check - confirming the
  "every present number cancels itself out, leaving only the
  unpaired missing number" reasoning holds across many random
  range sizes and missing values.

## Known limitations

- Assumes the input satisfies the problem's own guarantee: exactly
  `len(numbers)` distinct values drawn from `0` to `len(numbers)`
  inclusive, with exactly one missing. An input violating this
  (duplicates, values outside the range, more than one number
  missing) produces an unspecified result rather than raising an
  error, since there is no efficient way to detect such a
  violation using XOR alone.
