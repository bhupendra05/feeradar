"""Command-line entrypoint: `feeradar`."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional, Sequence

from .core import MAINNET, analyze, fetch_recent_fees


def main(argv: Optional[Sequence[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="feeradar",
                                description="Recommend Solana priority fees from recent samples.")
    p.add_argument("--file", help="offline: JSON list of fee samples")
    p.add_argument("--rpc", default=MAINNET)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    try:
        if args.file:
            with open(args.file, encoding="utf-8") as f:
                fees = json.load(f)
        else:
            fees = fetch_recent_fees(args.rpc)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 3

    rep = analyze(fees)
    if args.json:
        print(json.dumps(rep.to_dict(), indent=2))
    else:
        print(f"\n📡 feeradar — {rep.samples} recent fee samples (micro-lamports / compute unit)")
        print(f"   p50 {rep.p50:,}   p75 {rep.p75:,}   p90 {rep.p90:,}   p99 {rep.p99:,}\n")
        print("   Recommended priority fee:")
        print(f"     🐢 normal  {rep.recommended['normal']:,} µlam/CU")
        print(f"     🐇 fast    {rep.recommended['fast']:,} µlam/CU")
        print(f"     🚀 turbo   {rep.recommended['turbo']:,} µlam/CU\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
