def dfs(graph,start,end):
    stack=[start]
    came_from={start:None}
    while stack:
        curr=stack.pop()
        if curr==end: break
        for neigh in graph[curr]:
            if neigh not in came_from:
                came_from[neigh]=curr
                stack.append(neigh)
    path=[]
    c=end
    while c is not None:
        path.append(c)
        c=came_from.get(c)
    path.reverse()
    return path
