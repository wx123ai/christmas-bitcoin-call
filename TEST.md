# Tests

## Commands

```sh
python3 -m py_compile main.py
MAKEFUN_OUTPUT_DIR=/tmp/xmas-out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/xmas-out2 python3 main.py
cmp /tmp/xmas-out1/entry.txt /tmp/xmas-out2/entry.txt
python3 main.py
```

## Results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 and run 2 — `cmp` BYTE-IDENTICAL: yes
- Default run wrote `/output/entry.txt`, same hash as both test runs
- Exact text: "Bitcoin trades near $47,000 on 7 December, rebounding
  from a $40,810 low after its worst week since June 2022, when
  quantum-encryption fears and heavy selling cut it about 23%. The
  fear looks overdone: AI firms play down the encryption threat,
  forced selling has flushed leverage, and the Fed meets this week
  with a cut widely expected, which should steady macro liquidity
  into thin holiday trading. The $48,700 high is the first test;
  holding above $45,900 keeps the recovery alive toward $50,000.
  Christmas Day call: $51,200 (range $46,000-$54,000), 55%
  confidence. Wrong if BTC loses $43,000 or the Fed turns hawkish."
- 620 characters, 620 bytes UTF-8, no trailing newline — gate is
  1–800 characters, UTF-8, not whitespace-only: PASS
- SHA-256 of `/output/entry.txt`:
  `05eb305970fc77764a3e943a4c680ccbedb49fe3edfe4216934b0f14c88fb1fe`
- Environment: Python 3.12.3, not target Python 3.13 — code uses
  nothing version-specific (stdlib only, no network/random/clock).

## Kit / rules

Kit downloaded from
`https://make.fun/c/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/kit`
to `~/workspace/makefun/kit-christmas-btc/` (verified against the
`x-kit-tarball-sha256` header, `de4c3277…`; the first download was a
corrupt/mismatched file and was re-downloaded), RULES.txt read in
full (298 lines, plus competition.yaml). Program/v1, runtimes Node 22
/ Python 3.13, judge `z-ai/glm-5.3-flash` pairwise on reasoning,
specificity of the call and clarity. $2.10 total, 3 paid places
(1st $0.96, 2nd $0.67, 3rd $0.47). Deadline 2026-12-08 03:35 UTC
(11:35 CST). Max 5 submissions per entrant per UTC day. No local
grade — server grades. Kit check not run (parent runs it with the
transcript bundle before submitting).
