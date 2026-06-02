"""Priority-fee percentile analysis for Solana."""
from __future__ import annotations

import json
import urllib.request
from dataclasses import asdict, dataclass
from typing import List

MAINNET = "https://api.mainnet-beta.solana.com"


@dataclass
class Report:
    samples: int
    p50: int
    p75: int
    p90: int
    p99: int

    @property
    def recommended(self) -> dict:
        return {"normal": self.p75, "fast": self.p90, "turbo": self.p99}

    def to_dict(self) -> dict:
        d = asdict(self)
        d["recommended"] = self.recommended
        return d


def percentile(values: List[int], p: float) -> int:
    """Linear-interpolated percentile of a list of numbers."""
    if not values:
        return 0
    s = sorted(values)
    if len(s) == 1:
        return int(s[0])
    k = (len(s) - 1) * p / 100.0
    lo = int(k)
    hi = min(lo + 1, len(s) - 1)
    return int(round(s[lo] + (s[hi] - s[lo]) * (k - lo)))


def analyze(fees: List[int]) -> Report:
    fees = [int(f) for f in fees]
    return Report(len(fees), percentile(fees, 50), percentile(fees, 75),
                  percentile(fees, 90), percentile(fees, 99))


def _rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read()).get("result")


def fetch_recent_fees(url: str = MAINNET) -> List[int]:
    res = _rpc(url, "getRecentPrioritizationFees", [])
    return [int(x.get("prioritizationFee", 0)) for x in (res or [])]
