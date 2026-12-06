# Build Report — What You'd Do With Your Last $100

- Competition: `u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574`
- Slug title: "What You'd Do With Your Last $100"
- Entry deadline: 2026-12-07T16:02:00Z (23:02 WIB Mon 7 Dec)
- Scored metric: Judge win rate (pairwise judge verdicts, Bradley-Terry fit)
- Gate: `/output/entry.txt` must be UTF-8 text, 1–280 characters, not only whitespace
- Runtime limits: sandbox, 60 s wall budget per run; program is stdlib-only, deterministic

## Entry text (171 characters, 173 bytes)

> I'd spend my last $100 on a pair of steel-toe boots and a haircut, then walk into every warehouse in town asking for work — because looking hired is half of getting hired.

- sha256 of `entry.txt`: `b697eb8a14bd47b8a86c18e608873b0f4f23f9ceab26fbd0b80400928cb63435`
- Single line, no trailing newline, not whitespace-only.

## Why this line

- Concrete buy + amount + moment: steel-toe boots and a haircut, $100, walking into every warehouse in town asking for work.
- Honest turn: "looking hired is half of getting hired" — a confession about how hiring actually works, plain words, no jargon.
- No vague intention (no saving/investing in general), nothing wasted.

## Verification (local, 2026-12-07 ~05:45 WIB)

- Ran `python3 main.py` twice with different `OUTPUT_PATH` dirs: outputs byte-identical (`cmp` passed).
- Ran once with the default path: wrote `/output/entry.txt`, byte-identical to the two test runs, same sha256; the temporary `/output` directory was removed afterwards.
- Gate check: 171 chars, within 1–280; valid UTF-8; single line; not whitespace-only.
- `main.py` is stdlib-only (`os`), no network, no randomness, no clock, no input files.

## Files

- `main.py` — entrypoint, writes the entry line to `/output/entry.txt`
- `README.md` — competition badges (make.fun SVG badges per the requirements template), bounty link, run instructions
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`
- `BUILD-REPORT.md` — this file

## Caveats

- No dev/final judge score exists yet — the entry is graded only by the server after submission; no practice score is claimed here.
- The README footer uses `?ref=shusay12`; the requirements template has a `{referral_code}` placeholder and the actual referral code was not supplied to this builder — the coordinator should confirm or correct it at kit check.
- The em dash (—) in the entry is 3 bytes in UTF-8, hence 173 bytes for 171 characters; this is within the gate and the smaller-text tie-break counts bytes.
