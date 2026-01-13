# examples/erpnext/sales_invoice.py

from taxes_and_totals import calculate_taxes
from general_ledger import make_gl_entries

class SalesInvoice:

    def __init__(self, customer, items):
        self.customer = customer
        self.items = items
        self.grand_total = 0

    def validate(self):
        self.check_credit_limit()
        self.calculate_totals()

    def check_credit_limit(self):
        credit_limit = 100000
        if self.grand_total > credit_limit:
            raise Exception("Credit limit exceeded")

    def calculate_totals(self):
        self.grand_total = sum(item["amount"] for item in self.items)
        self.grand_total += calculate_taxes(self.grand_total)

    def on_submit(self):
        make_gl_entries(self)
