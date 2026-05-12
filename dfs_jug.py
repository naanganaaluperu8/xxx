def dfs(x,y,jug1,jug2,target,visited):
    if (x,y) in visited:
        return False
    print("Current State:", (x, y))
    if x==target or y==target:
        return True

    visited.add((x,y))
    if dfs(jug1,y,jug1,jug2,target,visited):
         return True
    if dfs(x,jug2,jug1,jug2,target,visited):
        return True
    if dfs(0,y,jug1,jug2,target,visited):
        return True
    if dfs(x,0,jug1,jug2,target,visited):
        return True
    if dfs(max(0,x-(jug2-y)),min(jug2,x+y),jug1,jug2,target,visited):
        return True
    if dfs(min(jug1,x+y),max(0,y-(jug1-x)),jug1,jug2,target,visited):
        return True
    return False

print(dfs(0,0,4,3,2,set()))