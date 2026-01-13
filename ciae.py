from engine.scanner import find_python_files
from engine.ast_parser import parse_file
from engine.rule_extractor import extract_rules
from engine.impact import analyze
from engine.risk import score
from rich import print

def main():
    codebase = input("Path to ERPNext module: ").strip()
    symbol = input("Changed symbol name: ").strip()

    functions = {}
    rules = []

    for file in find_python_files(codebase):
        functions.update(parse_file(file))
        rules.extend(extract_rules(file))

    impacted, files = analyze(symbol, functions)
    risk = score(files, rules)

    print("\n[bold]IMPACT REPORT[/bold]")
    print(f"Risk Level: [red]{risk}[/red]\n")

    print("[bold]Affected Functions:[/bold]")
    for fn in impacted:
        print(f"- {fn}")

    print("\n[bold]Affected Files:[/bold]")
    for f in files:
        print(f"- {f}")

    print("\n[bold]Compliance Rules Detected:[/bold]")
    for r in rules:
        print(f"- {r['rule']} in {r['file']}")

if __name__ == "__main__":
    main()
