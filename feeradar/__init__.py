"""feeradar — recommend Solana priority fees from recent samples."""
from __future__ import annotations

from .core import Report, analyze, fetch_recent_fees, percentile

__version__ = "0.1.0"
__all__ = ["analyze", "fetch_recent_fees", "percentile", "Report"]
