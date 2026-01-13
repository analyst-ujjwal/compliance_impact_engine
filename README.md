# Compliance Impact Engine

A static analysis tool that helps engineers and organizations answer:

> “If I change this line of code, what business rules, financial records,
> and compliance guarantees am I about to break?”

Modern enterprises embed critical business logic directly in code.
This tool makes that logic visible, traceable, and safer to change.

---

## Why This Exists

Enterprise systems (ERP, finance, healthcare) fail not because of syntax errors,
but because developers unknowingly break **business invariants**.

This tool focuses on:
- Financial compliance
- Data lineage
- Risk-aware change analysis

---

## What This Tool Does

- Parses Python code using AST
- Tracks **data lineage** (reads & writes)
- Extracts compliance-sensitive business rules
- Identifies impacted functions and files
- Produces a simple, executive-readable risk signal

---

## Demo Target

A realistic ERP-style codebase inspired by ERPNext shows:
- Sales invoices
- Tax calculation
- Ledger posting
- Financial reporting

---

## How to Run

```bash
python ciae.py
