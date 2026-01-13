def score(files, rules):
    score = 0
    for f in files:
        name = f.lower()
        if "account" in name or "ledger" in name:
            score += 5
        if "tax" in name:
            score += 5
        if "finance" in name:
            score += 3

    score += len(rules) * 2

    if score >= 10:
        return "HIGH"
    if score >= 5:
        return "MEDIUM"
    return "LOW"
