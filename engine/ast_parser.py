# engine/ast_parser.py
import ast

class FunctionVisitor(ast.NodeVisitor):
    def __init__(self, file):
        self.file = file
        self.functions = {}

    def visit_FunctionDef(self, node):
        reads, writes, calls = set(), set(), []

        for child in ast.walk(node):

            # Function calls
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name):
                    calls.append(child.func.id)
                elif isinstance(child.func, ast.Attribute):
                    calls.append(child.func.attr)

            # Attribute access (self.grand_total)
            if isinstance(child, ast.Attribute):
                if isinstance(child.ctx, ast.Store):
                    writes.add(child.attr)
                elif isinstance(child.ctx, ast.Load):
                    reads.add(child.attr)

            # Name access (GST_RATE)
            if isinstance(child, ast.Name):
                if isinstance(child.ctx, ast.Load):
                    reads.add(child.id)

        self.functions[node.name] = {
            "file": self.file,
            "reads": reads,
            "writes": writes,
            "calls": calls,
        }

def parse_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        tree = ast.parse(f.read())
    visitor = FunctionVisitor(path)
    visitor.visit(tree)
    return visitor.functions
