import heapq


# --- Union-Find for Kruskal ---
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            # Path Compression
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)

        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx

        self.parent[ry] = rx

        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        return True


def kruskal(n, edges):
    """
    Kruskal's Algorithm
    edges: list of (weight, u, v)
    """
    edges.sort()

    uf = UnionFind(n)
    mst = []
    cost = 0

    for w, u, v in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
            cost += w

            if len(mst) == n - 1:
                break

    return mst, cost


def prim(n, adj, start=0):
    """
    Prim's Algorithm
    adj: adjacency list {u: [(v, w), ...]}
    """
    INF = float("inf")

    key = [INF] * n
    parent = [-1] * n
    in_mst = [False] * n

    key[start] = 0
    pq = [(0, start)]

    mst = []
    cost = 0

    while pq:
        w, u = heapq.heappop(pq)

        if in_mst[u]:
            continue

        in_mst[u] = True

        if parent[u] != -1:
            mst.append((parent[u], u, w))
            cost += w

        for v, wt in adj.get(u, []):
            if not in_mst[v] and wt < key[v]:
                key[v] = wt
                parent[v] = u
                heapq.heappush(pq, (wt, v))

    return mst, cost


# --- Graph Definition ---
n = 7

edges = [
    (6, 0, 1),
    (4, 0, 2),
    (7, 1, 2),
    (10, 1, 3),
    (5, 1, 4),
    (6, 2, 4),
    (12, 3, 4),
    (7, 3, 5),
    (9, 4, 5),
    (8, 4, 6),
    (10, 5, 6)
]

# Build adjacency list
adj = {}

for w, u, v in edges:
    adj.setdefault(u, []).append((v, w))
    adj.setdefault(v, []).append((u, w))


# Execute Algorithms
k_mst, k_cost = kruskal(n, edges[:])
p_mst, p_cost = prim(n, adj)


# Display Results
print("=== Kruskal's MST ===")

for u, v, w in k_mst:
    print(f"Edge ({u} - {v}) Weight: {w}")

print(f"Total MST Cost: {k_cost}")


print("\n=== Prim's MST ===")

for u, v, w in p_mst:
    print(f"Edge ({u} - {v}) Weight: {w}")

print(f"Total MST Cost: {p_cost}")