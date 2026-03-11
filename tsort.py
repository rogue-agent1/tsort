#!/usr/bin/env python3
"""tsort - Topological sort of directed graph. Zero deps."""
import sys, collections

def topo_sort(edges):
    graph = collections.defaultdict(list)
    in_degree = collections.defaultdict(int)
    nodes = set()
    for a, b in edges:
        graph[a].append(b)
        in_degree[b] += 1
        nodes.update([a, b])
    queue = sorted([n for n in nodes if in_degree[n] == 0])
    result = []
    while queue:
        node = queue.pop(0)
        result.append(node)
        for nb in sorted(graph[node]):
            in_degree[nb] -= 1
            if in_degree[nb] == 0:
                queue.append(nb)
        queue.sort()
    if len(result) != len(nodes):
        print("ERROR: cycle detected", file=sys.stderr); sys.exit(1)
    return result

def main():
    edges = []
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    for line in src:
        parts = line.split()
        if len(parts) >= 2: edges.append((parts[0], parts[1]))
    for node in topo_sort(edges):
        print(node)

if __name__ == "__main__":
    main()
