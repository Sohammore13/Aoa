import heapq
import sys


def dijkstra_matrix(graph, source):
    n = len(graph)
    dist = [sys.maxsize] * n
    visited = [False] * n
    parent = [-1] * n
    dist[source] = 0

    print(f"\n{'Step':<6} {'Vertex':<10} {'Distance':<12} {'Via'}")
    print("-" * 40)

    for step in range(n):
        u = -1
        for v in range(n):
            if not visited[v] and (u == -1 or dist[v] < dist[u]):
                u = v

        if dist[u] == sys.maxsize:
            break

        visited[u] = True
        via = f"Vertex {parent[u]}" if parent[u] != -1 else "Source"
        print(f"{step+1:<6} {u:<10} {dist[u]:<12} {via}")

        for v in range(n):
            if graph[u][v] > 0 and not visited[v]:
                new_dist = dist[u] + graph[u][v]
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    parent[v] = u

    return dist, parent


def dijkstra_heap(adj_list, source, n):
    dist = [sys.maxsize] * n
    parent = [-1] * n
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, weight in adj_list.get(u, []):
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, parent


def reconstruct_path(parent, source, target):
    path = []
    current = target
    while current != -1:
        path.append(current)
        current = parent[current]
    path.reverse()
    if path[0] == source:
        return path
    return []


def print_results(dist, parent, source, n):
    print(f"\nShortest Distances from Vertex {source}:")
    print(f"{'Destination':<14} {'Distance':<12} {'Path'}")
    print("-" * 50)
    for v in range(n):
        if dist[v] == sys.maxsize:
            print(f"{v:<14} {'INF':<12} No path")
        else:
            path = reconstruct_path(parent, source, v)
            path_str = " -> ".join(map(str, path))
            print(f"{v:<14} {dist[v]:<12} {path_str}")


if __name__ == "__main__":
    print("=" * 60)
    print("       DIJKSTRA'S ALGORITHM (Greedy Strategy)")
    print("=" * 60)

    INF = 0
    graph_matrix = [
        [INF,  4,  INF, INF, INF,  8],
        [ 4, INF,   8, INF, INF, 11],
        [INF,  8,  INF,  7, INF, INF],
        [INF, INF,  7,  INF,  9,  14],
        [INF, INF, INF,  9,  INF, 10],
        [ 8,  11, INF,  14,  10, INF],
    ]

    source = 0
    print(f"\n[Matrix Method] Source Vertex: {source}")
    dist, parent = dijkstra_matrix(graph_matrix, source)
    print_results(dist, parent, source, len(graph_matrix))

    print("\n" + "=" * 60)
    print("\n[Min-Heap Method]")

    adj_list = {
        0: [(1, 4), (5, 8)],
        1: [(0, 4), (2, 8), (5, 11)],
        2: [(1, 8), (3, 7)],
        3: [(2, 7), (4, 9), (5, 14)],
        4: [(3, 9), (5, 10)],
        5: [(0, 8), (1, 11), (3, 14), (4, 10)],
    }

    n = 6
    source2 = 0
    print(f"\nSource Vertex: {source2}")
    dist2, parent2 = dijkstra_heap(adj_list, source2, n)
    print_results(dist2, parent2, source2, n)
