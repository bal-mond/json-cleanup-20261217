# JSON Cleanup Sprint

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bal-mond/json-cleanup-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bal-mond/json-cleanup-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

`main.py` writes the entry program to `/output/entry.txt`. The entry is a
Node.js 22, standard-library-only program that reads a JSON array of
objects from stdin, keeps the first record for each `id` (later duplicates
dropped, whatever their data), sorts survivors by ascending numeric `id`
(negatives and large safe integers handled numerically), and writes the
resulting JSON array to stdout with every field preserved.

Design notes:

- One O(n) pass with a `Map` keyed by `id`; records are never mutated, so
  nested fields and unicode survive untouched.
- The sort comparator compares ids explicitly instead of subtracting, so
  ids near `Number.MAX_SAFE_INTEGER` cannot lose precision.
- Empty input array yields `[]`; output is exactly the JSON array.

Verified locally by extracting the entry program and running it under
Node on cases covering: empty array, duplicate ids with different data,
negative ids, id 0, `Number.MAX_SAFE_INTEGER` / `MIN_SAFE_INTEGER`,
nested fields, and unicode strings.
