# examples/erpnext/taxes_and_totals.py

GST_RATE = 0.18

def calculate_taxes(amount):
    gst = amount * GST_RATE
    return round(gst, 2)
