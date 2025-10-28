graph = {
    5: [3, 7],
    3: [2, 4],
    7: [8],
    2: [],
    4: [],
    8: []
}

def dfs(node, visited=None):
    if visited is None:
        visited = set()
    if node not in visited:
        print(node)
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor, visited)

dfs(5)
