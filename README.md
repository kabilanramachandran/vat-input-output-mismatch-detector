# VAT Invoice Mismatch Detector

**Invoice-level VAT validation that quarantines mismatches before recovery.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: UAE Tax · Tools: Python, pandas

> Operations view: what needs attention, at a glance.

![VAT Invoice Mismatch Detector — dashboard summary from sample data](outputs/dashboard.png)
*Operations view from synthetic sample data. Not real company results.*

![VAT Invoice Mismatch Detector — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Invoices checked | 70 |
| Mismatches flagged | 10 |
| Mismatch rate % | 14.29% |
| Net value checked (AED) | 1,898,007 |
| VAT charged (AED) | 92,861 |
| Expected VAT at 5% (AED) | 94,900 |

> **Insight:** 10 of 70 invoices do not carry exactly 5% VAT on the net amount (tolerance AED 0.05).

## The business problem
Input VAT is recovered on invoices where the VAT charged is not 5% of the net amount.

## How it works
1. Recompute expected VAT at 5% for every invoice.
2. Flag differences beyond a rounding tolerance.
3. Route flagged input VAT to correction before recovery.

## What this shows — hire me for
This project demonstrates VAT mismatch detection before recovery is claimed — and tax workings a reviewer can follow box by box. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python vat_input_output_mismatch_detector.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (70 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `vat_input_output_mismatch_detector.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
UAE VAT, UAE Corporate Tax, Tax reconciliation, Compliance checks · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [uae-vat-return-reconciliation](https://github.com/kabilanramachandran/uae-vat-return-reconciliation) · [uae-corporate-tax-estimator](https://github.com/kabilanramachandran/uae-corporate-tax-estimator)
