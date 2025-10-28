from collections import deque

graph = {
    0: [1, 2],
    1: [3],
    2: [4],
    3: [],
    4: []
}

def bfs(start):
    visited = set()
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node)
            visited.add(node)
            queue.extend(graph[node])

bfs(0)
