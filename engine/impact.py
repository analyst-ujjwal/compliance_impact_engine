def analyze(symbol, functions):
    impacted = set()
    files = set()

    for fn, meta in functions.items():
        if symbol in meta["reads"] or symbol in meta["writes"]:
            impacted.add(fn)
            files.add(meta["file"])

    return impacted, files
