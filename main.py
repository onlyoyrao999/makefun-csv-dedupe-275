#!/usr/bin/env python3
"""Write the Node CSV dedupe program to /output/entry.txt."""
import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, basename } from 'node:path';

mkdirSync('/output', { recursive: true });
// Use an explicit path if given, otherwise process every /input/<id>.in.
const files = process.argv[2]
  ? [process.argv[2]]
  : readdirSync('/input').filter(f => f.endsWith('.in')).map(f => join('/input', f));

for (const path of files) {
  const id = basename(path).replace(/\\.in$/, '');
  const lines = readFileSync(path, 'utf8').split('\\n').map(l => l.replace(/\\r$/, ''));
  if (lines.at(-1) === '') lines.pop(); // final newline
  if (lines.at(-1) === '') lines.pop(); // single trailing empty line
  const seen = new Set();
  const out = [];
  for (const line of lines) {
    if (!seen.has(line)) { seen.add(line); out.push(line); }
  }
  writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
}
"""


def validate(entry):
    """One Node program, total length within 1-1000 chars."""
    assert 1 <= len(entry) <= 1000, f"length {len(entry)} out of bounds"
    for token in ("/input", "/output", "readFileSync", "writeFileSync", "new Set()"):
        assert token in entry, f"missing {token}"
    assert entry.count("for (const path of files)") == 1


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
