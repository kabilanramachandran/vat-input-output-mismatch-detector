# Results — VAT Invoice Mismatch Detector

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Invoices checked:** 70
- **Mismatches flagged:** 10
- **Mismatch rate %:** 14.29
- **Net value checked (AED):** 1898007.03
- **VAT charged (AED):** 92861.16
- **Expected VAT at 5% (AED):** 94900.37
- **Total VAT difference (AED):** -2039.21
- **Largest mismatch (AED):** 2661.79

## Interpretation

- 10 of 70 invoices do not carry exactly 5% VAT on the net amount (tolerance AED 0.05).
- Common causes to check: zero-rated/exempt supplies coded as standard, discounts applied after VAT, rounding, or supplier error.
- Flagged input VAT should not be recovered until the tax invoice is corrected or the treatment is confirmed.

Full detail: `outputs/summary.csv`.
