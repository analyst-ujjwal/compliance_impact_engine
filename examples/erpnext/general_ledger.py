# examples/erpnext/general_ledger.py

from utils import post_entry

def make_gl_entries(invoice):
    post_entry(
        account="Accounts Receivable",
        debit=invoice.grand_total,
        credit=0
    )

    post_entry(
        account="Sales Revenue",
        debit=0,
        credit=invoice.grand_total
    )
