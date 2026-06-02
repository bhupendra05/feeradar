# feeradar 📡🟣

**Stop guessing Solana priority fees.** Pay too little and your transaction gets dropped during congestion; pay too much and you burn SOL. `feeradar` samples the network's recent prioritization fees and tells you exactly what to set for **normal / fast / turbo** confirmation. Zero dependencies.

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org)
[![Solana](https://img.shields.io/badge/chain-Solana-9945FF.svg)](https://solana.com)
[![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

```text
$ feeradar

📡 feeradar — 150 recent fee samples (micro-lamports / compute unit)
   p50  1,200   p75  5,000   p90  20,000   p99  150,000

   Recommended priority fee:
     🐢 normal  5,000 µlam/CU
     🐇 fast    20,000 µlam/CU
     🚀 turbo   150,000 µlam/CU
```

## Usage
```bash
feeradar                          # live via public RPC (getRecentPrioritizationFees)
feeradar --rpc https://your-rpc
feeradar --file fees.json --json  # offline (list of fee samples)
```

## How it works
Pulls recent prioritization fees, computes percentiles, and maps them to tiers: **normal = p75**, **fast = p90**, **turbo = p99**. Plug the value into your transaction's `ComputeBudget::SetComputeUnitPrice` instruction.

## Install
```bash
pip install feeradar
```

## License
MIT
