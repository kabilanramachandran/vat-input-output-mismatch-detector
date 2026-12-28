# VAT Invoice Mismatch Detector

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** UAE Tax · **Tools:** Python, pandas

## Problem
Input VAT is recovered on invoices where the VAT charged is not 5% of the net amount.

## What this project does
Invoice-level VAT validation that quarantines mismatches before recovery.

## Method
1. Recompute expected VAT at 5% for every invoice.
2. Flag differences beyond a rounding tolerance.
3. Route flagged input VAT to correction before recovery.

## How to run
```bash
pip install -r requirements.txt
python vat_input_output_mismatch_detector.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (70 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `vat_input_output_mismatch_detector.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
UAE VAT, UAE Corporate Tax, Tax reconciliation, Compliance checks · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Invoices checked: 70
- Mismatches flagged: 10
- Mismatch rate %: 14.29
- Net value checked (AED): 1898007.03
- VAT charged (AED): 92861.16
- Expected VAT at 5% (AED): 94900.37

Full results: `outputs/results.md`.
