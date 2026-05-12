from collections import deque

def bfs(jug1,jug2,target):
    visited = set()
    queue = deque()

    queue.append((0,0))

    while queue:
        x,y = queue.popleft()

        if (x,y) in visited:
            continue
        if x==target or y == target:
            print("Targer state:",(x,y))
            return "Target reached"
        visited.add((x,y))
        print("Current state:",(x,y))
        next_state = [
            (jug1,y),(x,jug2),
            (0,y),(x,0),
            (max(0,x-(jug2-y)),min(jug2,x+y)),
            (min(jug1,x+y),max(0,y-(jug1-x)))
        ]
        for state in next_state:
            if state not in visited:
                queue.append(state)
    return "Not reachable"

print(bfs(4,3,2))