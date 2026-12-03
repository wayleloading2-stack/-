class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, vertex):
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])
        return self.parent[vertex]

    def union(self, u, v):
        self.parent[self.find(u)] = self.find(v)


def kruskal(graph):
    vertices, edges = graph
    uf = UnionFind(vertices)
    mst = []
    total = 0

    for u, v, weight in sorted(edges, key=lambda edge: edge[2]):
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, weight))
            total += weight

    if vertices and len(mst) != len(vertices) - 1:
        raise ValueError('Граф несвязный')

    return mst, total


graph = (
    ['A', 'B', 'C', 'D', 'E'],
    [('A', 'B', 4), ('B', 'C', 1), ('A', 'C', 2),
     ('D', 'E', 2), ('B', 'D', 5)]
)

mst, total = kruskal(graph)

for u, v, weight in mst:
    print(f'{u}{v}={weight}')

print('Общий вес:', total)
