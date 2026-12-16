# Test results — entry 9

Entry: "Sorry, my pocket answered you at 9; you heard me lose an argument with a self-checkout machine."
95 chars, one line, inside the 1-120 gate.

Local runs, 2026-12-16:

- `python3 main.py /tmp/missed-call9-test` wrote
  `/tmp/missed-call9-test/entry.txt` (95 chars) and printed the entry.
- Second run to `/tmp/missed-call9-test2` produced a byte-identical
  file (`diff` clean, same md5): deterministic.
- `entry.txt` holds the entry plus one trailing newline, no other
  lines.
- Candidate audit: all 48 lines in `CANDIDATES.md` parse as unique
  single lines of 87-106 chars, inside the gate.
- Bad input rejected: extra argument exits 2, blank output_dir
  exits 2, a file passed as output_dir exits 1.

No push, no submit, no state.json edit in this build.

Revision run, 2026-12-16 (thinking_revised fix):

- `python3 main.py /tmp/mc9-out` wrote `/tmp/mc9-out/entry.txt`
  (95 chars) and printed the entry; file is 96 bytes with the
  trailing newline, one line.
- CANDIDATES.md gained a post-run revision section recording this
  verification; entry text and prediction unchanged.
