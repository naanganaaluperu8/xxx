def astar(graph,h,start,goal):
    open_list = [start]
    g = {start:0}
    parent = {start:None}

    while open_list:
        current = min(open_list,key = lambda x:g[x] + h[x])
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1],g[goal]

        open_list.remove(current)

        for neighbour, cost in graph[current]:
            new_cost = g[current] + cost
            if neighbour not in g or new_cost<cost:
                g[neighbour] = new_cost
                parent[neighbour] = current
            if neighbour not in open_list:
                open_list.append(neighbour)
    return None,None


graph = {
    'A' : [('B', 1),('C', 3)],
    'B': [('D', 1)],
    'C': [('D', 1)],
    'D': []
}
h = {
    'A': 4,
    'B': 2,
    'C': 1,
    'D': 0
}

start = 'A'
goal = 'D'
path,cost = astar(graph,h,start,goal)
print(path)
print(cost)