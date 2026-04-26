INF = 1e8

def floyd_warshall(dist):
    V = len(dist)
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

dist = [
    [0,   4,   INF, 5,   INF],
    [INF, 0,   1,   INF, 6  ],
    [2,   INF, 0,   3,   INF],
    [INF, INF, 1,   0,   2  ],
    [1,   INF, INF, 4,   0  ],
]

floyd_warshall(dist)

for row in dist:
    print(" ".join("INF" if x == INF else str(int(x)) for x in row))
