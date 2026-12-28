#!/usr/bin/env python3
"""VAT Invoice Mismatch Detector

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python vat_input_output_mismatch_detector.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — VAT Invoice Mismatch Detector", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_vat_input_output_mismatch_detector():
    df = load_data()

    df["expected_vat"] = (df["net_amount_aed"] * 0.05).round(2)
    df["vat_difference"] = (df["vat_charged_aed"] - df["expected_vat"]).round(2)
    df["flag"] = df["vat_difference"].abs().apply(lambda d: "OK" if d <= 0.05 else "MISMATCH")
    bad = df[df["flag"] == "MISMATCH"]
    metrics = {"Invoices checked": int(len(df)), "Mismatches flagged": int(len(bad)),
               "Mismatch rate %": round(float(len(bad) / len(df) * 100), 2),
               "Net value checked (AED)": round(float(df["net_amount_aed"].sum()), 2),
               "VAT charged (AED)": round(float(df["vat_charged_aed"].sum()), 2),
               "Expected VAT at 5% (AED)": round(float(df["expected_vat"].sum()), 2),
               "Total VAT difference (AED)": round(float(df["vat_difference"].sum()), 2),
               "Largest mismatch (AED)": round(float(bad["vat_difference"].abs().max()), 2) if len(bad) else 0}
    summary = bad.sort_values("vat_difference", key=lambda s: s.abs(), ascending=False).round(2) if len(bad) else df.head(0)
    notes = [f"{len(bad)} of {len(df)} invoices do not carry exactly 5% VAT on the net amount (tolerance AED 0.05).",
             "Common causes to check: zero-rated/exempt supplies coded as standard, discounts applied after VAT, rounding, or supplier error.",
             "Flagged input VAT should not be recovered until the tax invoice is corrected or the treatment is confirmed."]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_vat_input_output_mismatch_detector()
    write_outputs(_metrics, _summary, _notes)
