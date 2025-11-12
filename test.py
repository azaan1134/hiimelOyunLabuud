from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.dijkstra import dijkstra

def test_algorithms():
    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }

    start, end = 'A', 'D'

    expected_dijkstra = ['A', 'B', 'C', 'D']
    expected_bfs = ['A', 'B', 'D']

    dijkstra_path = dijkstra(graph, start, end)
    bfs_path = bfs(graph, start, end)
    dfs_path = dfs(graph, start, end)

    def check_path(name, path, expected=None):
        print(f"{name} {path}")
        if expected:
            print(f"Expected: {expected}")
            print("Зөв" if path == expected else "Буруу")
        else:
            print("DFS path өөр өөр байж болно")

    check_path("Dijkstra", dijkstra_path, expected_dijkstra)
    check_path("BFS", bfs_path, expected_bfs)
    check_path("DFS", dfs_path)

if __name__ == "__main__":
    test_algorithms()
