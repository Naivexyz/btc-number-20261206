#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Basis (Binance BTCUSDT, checked 2026-12-06 ~01:00 UTC / 09:00 CST):
  - Price now: ~$43,127. 24h range $40,833 - $45,428.
  - 3-day crash: Dec 3 close $52,853 (-10.3%), Dec 4 close $45,500 (-13.9%,
    low $42,000), Dec 5 close $43,079 (-5.3%, low $40,833).
  - Capitulation: ~$4B of realized losses on Dec 3 (largest single-day
    capitulation on record) and ~60% of BTC supply underwater.
  - The $41,000 area was defended twice (lows $42,000 on Dec 4 and
    $40,833 on Dec 5, both followed by sharp intraday recoveries of
    $3,000-4,000), so a base is forming. The Dec 5 16:00 UTC 4h candle
    alone ran $42,000 -> $44,998 (+7%), showing dip buyers are active
    rather than absent.
  - Call: $46,200, a +7% relief move that reclaims the $45,500 breakdown
    level (Dec 4 close) on short-covering and dip buying. No major
    macro catalyst lands before 00:00 UTC Dec 8 (US CPI is Dec 10),
    so the move is technical/flow-driven, not event-driven.
  - Being right is never scored; the call is judged on the number-plus-
    reason pair, its specificity and the fit between driver and move.

Only the standard library is used. The program writes exactly one file
and never touches the output directory's own permissions.
"""

import os
import stat

ENTRY_TEXT = (
    "Bitcoin: $46,200 at 00:00 UTC on 8 December 2026. "
    "After the 3-5 December crash flushed $4B of realized losses and left "
    "60% of supply underwater, buyers defended the $41,000 area twice and "
    "short-covering lifts price back through the $45,500 breakdown level."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The gate requires UTF-8 text of 1-280 characters, and the judge
    # reads the call in one pass, so the entry must be a single line.
    text = ENTRY_TEXT.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # chmod only the file we created, never the output directory itself:
    # in the grader sandbox /output is a root-owned mount and chmod on it
    # fails with EPERM.
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    print(f"wrote {path} ({len(text)} chars, mode {oct(mode)})")


if __name__ == "__main__":
    main()
