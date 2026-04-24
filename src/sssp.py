import heapq

def initialize_single_source(graph, source):
    d = {v: float('inf') for v in graph}
    pi = {v: None for v in graph}
    d[source] = 0
    return d, pi

def relax(u, v, w, d, pi):
    if d[v] > d[u] + w:
        d[v] = d[u] + w
        pi[v] = u
        return True
    return False


def print_path(pi, s, v):
    if v == s:
        print(s, end="")
    elif pi[v] is None:
        print(f"No path from {s} to {v}", end="")
    else:
        print_path(pi, s, pi[v])
        print(f" -> {v}", end="")

#######################################################
def bellman_ford(graph, source):
    d, pi = initialize_single_source(graph, source)

    # |V| - 1 iterations
    for _ in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u]:
                relax(u, v, w, d, pi)

    # check negative cycles
    for u in graph:
        for v, w in graph[u]:
            if d[v] > d[u] + w:
                return False, d, pi

    return True, d, pi

def dijkstra(graph, source):
    d, pi = initialize_single_source(graph, source)

    S = set()
    Q = [(0, source)]  # min-heap

    while Q:
        current_dist, u = heapq.heappop(Q)

        if u in S:
            continue

        S.add(u)

        for v, w in graph[u]:
            if relax(u, v, w, d, pi):
                heapq.heappush(Q, (d[v], v))

    return d, pi

#######################################################

def test_bellman_ford():
    graph = {
        's': [('t', 6), ('y', 7)],
        't': [('x', 5), ('y', 8), ('z', -4)],
        'y': [('x', -3), ('z', 9)],
        'x': [('t', -2)],
        'z': [('s', 2), ('x', 7)]
    }

    print("== Bellman-Ford Algorithm ==")
    ok, d, pi = bellman_ford(graph, 's')
    if not ok:
        print("Graph contains a negative-weight cycle")
        return

    for v in graph:
        print(f"\nVertex: {v}")
        print(f"Distance from s: {d[v]}")
        print("Path: ", end="")
        print_path(pi, 's', v)
        print('\n')
    # For each vertex in the graph,
    #   Print out the shortest-path weight of that vertex to the source vertex 's'
    #   Print out the shortest-path from source vertex 's' to that vertex (by calling the PRINT-PATH function)

def test_dijkstra():
    graph = {
        's': [('t', 10), ('y', 5)],
        't': [('x', 1), ('y', 2)],
        'y': [('x', 9), ('z', 2)],
        'x': [('z', 4)],
        'z': [('s', 7), ('x', 6)]
    }

    print("== Dijkstra's Algorithm ==")
    d, pi = dijkstra(graph, 's')

    for v in graph:
        print(f"\nVertex: {v}")
        print(f"Distance from s: {d[v]}")
        print("Path: ", end="")
        print_path(pi, 's', v)
        print('\n')

def main():
    test_bellman_ford()
    test_dijkstra()

if __name__ == "__main__":
    main()