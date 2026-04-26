import heapq


def prims_mst(adj_list, n, start=0):
    visited = [False] * n
    heap = [(0, -1, start)]
    mst_edges = []
    total_cost = 0

    print(f"\n{'Step':<6} {'Edge':<15} {'Weight':<10} {'Running Cost'}")
    print("-" * 45)

    step = 0
    while heap and len(mst_edges) < n - 1:
        weight, u, v = heapq.heappop(heap)

        if visited[v]:
            continue

        visited[v] = True
        total_cost += weight

        if u != -1:
            mst_edges.append((u, v, weight))
            step += 1
            print(f"{step:<6} {str(u)+' -- '+str(v):<15} {weight:<10} {total_cost}")

        for neighbour, edge_weight in adj_list.get(v, []):
            if not visited[neighbour]:
                heapq.heappush(heap, (edge_weight, v, neighbour))

    return mst_edges, total_cost


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def kruskals_mst(edges, n):
    sorted_edges = sorted(edges, key=lambda x: x[0])
    uf = UnionFind(n)
    mst_edges = []
    total_cost = 0

    print(f"\n{'Step':<6} {'Edge':<15} {'Weight':<10} {'Action':<20} {'Running Cost'}")
    print("-" * 65)

    step = 0
    for weight, u, v in sorted_edges:
        if uf.union(u, v):
            mst_edges.append((u, v, weight))
            total_cost += weight
            step += 1
            print(f"{step:<6} {str(u)+' -- '+str(v):<15} {weight:<10} {'Added to MST':<20} {total_cost}")
        else:
            print(f"{'--':<6} {str(u)+' -- '+str(v):<15} {weight:<10} {'Skipped (Cycle)':<20} {total_cost}")

        if len(mst_edges) == n - 1:
            break

    return mst_edges, total_cost


if __name__ == "__main__":
    adj_list = {
        0: [(1, 4), (5, 8)],
        1: [(0, 4), (2, 8), (5, 11)],
        2: [(1, 8), (3, 7)],
        3: [(2, 7), (4, 9), (5, 14)],
        4: [(3, 9), (5, 10)],
        5: [(0, 8), (1, 11), (3, 14), (4, 10)],
    }

    edge_list = [
        (4, 0, 1), (8, 0, 5), (8, 1, 2), (11, 1, 5),
        (7, 2, 3), (9, 3, 4), (14, 3, 5), (10, 4, 5),
    ]

    n = 6

    print("=" * 65)
    print("              PRIM'S ALGORITHM (MST)")
    print("=" * 65)

    mst_p, cost_p = prims_mst(adj_list, n, start=0)

    print(f"\nPrim's MST Edges:")
    for u, v, w in mst_p:
        print(f"  {u} -- {v}  (weight: {w})")
    print(f"Total MST Cost (Prim's): {cost_p}")

    print("\n" + "=" * 65)
    print("            KRUSKAL'S ALGORITHM (MST)")
    print("=" * 65)

    mst_k, cost_k = kruskals_mst(edge_list, n)

    print(f"\nKruskal's MST Edges:")
    for u, v, w in mst_k:
        print(f"  {u} -- {v}  (weight: {w})")
    print(f"Total MST Cost (Kruskal's): {cost_k}")
