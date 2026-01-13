# engine/call_graph.py
from collections import defaultdict

def build_call_graph(functions):
    graph = defaultdict(set)
    for fn, meta in functions.items():
        for callee in meta["calls"]:
            graph[callee].add(fn)
    return graph
