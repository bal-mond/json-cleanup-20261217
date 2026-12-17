"""Emit the JSON-cleanup program judged by this bounty.

The entry text is a self-contained Node.js 22 program (standard library
only). It reads a JSON array from stdin, keeps the first record for each
id, sorts survivors by ascending numeric id, and writes the resulting
JSON array -- every field preserved -- to stdout.
"""

import os

ENTRY = r'''// JSON cleanup: first record per id, sorted by ascending numeric id.
import { readFileSync } from "node:fs";

// Input is always valid: a JSON array, ids are safe integers.
const records = JSON.parse(readFileSync(0, "utf8"));

// One O(n) pass: keep only the first record for each id; later
// duplicates are dropped. Records are never modified, so every
// field -- nested objects and unicode included -- is preserved.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric sort (not string): negatives and large ids order correctly.
// Explicit comparison avoids precision loss from a.id - b.id near
// Number.MAX_SAFE_INTEGER.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

// Exactly the resulting JSON array on stdout; an empty input gives [].
process.stdout.write(JSON.stringify(cleaned) + "\n");
'''


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
