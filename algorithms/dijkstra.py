import heapq
def dijkstra(graph,start,end):
    queue=[(0,start)]
    came_from={start:None}
    cost={start:0}
    while queue:
        curr_cost,curr=heapq.heappop(queue)
        if curr==end: break
        for neigh,weight in graph[curr].items():
            new_cost=curr_cost+weight
            if neigh not in cost or new_cost<cost[neigh]:
                cost[neigh]=new_cost
                heapq.heappush(queue,(new_cost,neigh))
                came_from[neigh]=curr
    path=[]
    c=end
    while c is not None:
        path.append(c)
        c=came_from.get(c)
    path.reverse()
    return path
