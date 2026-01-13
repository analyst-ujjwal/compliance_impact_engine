import ast

KEYWORDS = {
    "credit": "Credit Limit",
    "tax": "Tax Calculation",
    "ledger": "Accounting Ledger",
    "validate": "Validation Rule"
}

def extract_rules(path):
    rules = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        tree = ast.parse(f.read())

    for node in ast.walk(tree):
        if isinstance(node, ast.If):
            condition = ast.unparse(node.test)
            for k, label in KEYWORDS.items():
                if k in condition.lower():
                    rules.append({
                        "file": path,
                        "rule": label
                    })
    return rules
