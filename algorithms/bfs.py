from collections import deque
def bfs(graph, start, end):
    queue = deque([start])
    came_from = {start: None}
    while queue:
        curr = queue.popleft()
        if curr==end:
            break
        for neigh in graph[curr]:
            if neigh not in came_from:
                came_from[neigh] = curr
                queue.append(neigh)
    path=[]
    c=end
    while c is not None:
        path.append(c)
        c=came_from.get(c)
    path.reverse()
    return path
