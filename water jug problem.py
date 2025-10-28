def water_jug():
    visited = set()
    stack = [(0,0)]
    while stack:
        a,b = stack.pop()
        if a == 2:
            print(a,b)
            return
        if (a,b) in visited:
            continue
        visited.add((a,b))
        stack.extend([
            (4,b), (a,3),
            (0,b), (a,0),
            (a+min(b,4-a), b-min(b,4-a)),
            (a-min(a,3-b), b+min(a,3-b))
        ])

water_jug()
