def bellman_ford(graph, start):
    vertices = {start}
    for u, v, weight in graph:
        vertices.update([u, v])

    distances = {v: float('inf') for v in sorted(vertices)}
    predecessors = {v: None for v in sorted(vertices)}
    distances[start] = 0

    for _ in range(len(vertices) - 1):
        changed = False
        for u, v, weight in graph:
            if distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                predecessors[v] = u
                changed = True
        if not changed:
            break

    for u, v, weight in graph:
        if distances[u] + weight < distances[v]:
            return distances, predecessors, True

    return distances, predecessors, False


graph = [
    ('A', 'B', 4),
    ('A', 'C', 5),
    ('B', 'C', -2),
    ('B', 'D', 6),
    ('C', 'D', 3),
    ('C', 'E', 4),
    ('D', 'E', 2)
]

distances, predecessors, negative_cycle = bellman_ford(graph, 'A')
print('Расстояния:', distances)
print('Предки:', predecessors)
print('Отрицательный цикл:', negative_cycle)

graph.append(('E', 'B', -7))
distances, predecessors, negative_cycle = bellman_ford(graph, 'A')
print('После добавления E -> B = -7:')
print('Отрицательный цикл:', negative_cycle)
