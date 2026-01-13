# examples/erpnext/financial_statements.py

def compute_revenue(invoices):
    return sum(inv.grand_total for inv in invoices)
