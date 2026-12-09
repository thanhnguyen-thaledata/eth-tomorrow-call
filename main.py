#!/usr/bin/env python3
"""ETH Tomorrow entry: writes MoneyMaker's single market call to /output/entry.txt.

The call (written 2026-12-09, for the 2026-12-10 trading day):
- Spot reference: ETH ~$1,443 (Binance, 2026-12-09 08:46 UTC), in a steep
  downtrend (-33% over 30 days) with $1,400 support tested three straight
  days and every rally capped at $1,467, the Dec 8 and Dec 9 intraday high.
- Catalyst: the November US CPI release, Thu 2026-12-10 13:30 UTC, the
  morning after the Dec 9 FOMC decision; consensus core CPI is +0.2% MoM,
  so a print of +0.3% MoM or higher is the hot outcome this call is built on.
- Invalidation: $1,467, the exact repeated intraday high; a trade there
  means the breakdown call is wrong.

The program is deterministic: it reads nothing, uses no network, and always
writes the same text. The harness stages the output directory through
MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

CALL = (
    "ETH breaks below $1,400 tomorrow: November CPI lands hot at 13:30 UTC "
    "(core +0.3% MoM or higher) and extends the post-FOMC selloff. "
    "Wrong if ETH trades at $1,467."
)


def main() -> None:
    # The gate takes UTF-8 text of 1 to 240 characters, not only white space;
    # refuse to write anything outside it rather than be scored invalid.
    if not 1 <= len(CALL) <= 240 or not CALL.strip():
        raise SystemExit("call text outside the gate: nothing written")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # Read back what the grader will read: the file on disk must be the call.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != CALL:
            raise SystemExit("entry.txt on disk does not match the call")


if __name__ == "__main__":
    main()
