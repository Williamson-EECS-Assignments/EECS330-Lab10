import heapq

def initialize_single_source(graph, source):
    d = {v: float('inf') for v in graph} # initialize the distance to all vertices as infinity
    pi = {v: None for v in graph} # initialize the predecessor of all vertices as None
    d[source] = 0 # set the distance to the source vertex as 0
    return d, pi # return the distance and predecessor dictionaries


def relax(u, v, w, d, pi):
    if d[v] > d[u] + w: # if current distance to v is farther than the distance to u + edge weight w, then we can relax the edge (u, v)
        d[v] = d[u] + w # update the distance to v
        pi[v] = u # update the predecessor of v to u
        return True # relaxation occurred
    return False # no relaxation occurred


def print_path(pi, s, v): # print the path from source s to target v using pi
    if v == s: # if we have reached the source vertex, print it
        print(s, end="") # print the source vertex without a newline
    elif pi[v] is None: # if there is no predecessor for v, it means there is no path from s to v
        print(f"No path from {s} to {v}", end="") # print a message indicating that there is no path from s to v
    else: # if there is a predecessor for v, recursively print the path from s to the predecessor of v, and then print v
        print_path(pi, s, pi[v])
        print(f" -> {v}", end="")

#######################################################
def bellman_ford(graph, source):
    d, pi = initialize_single_source(graph, source) # initialize the distance and predecessor dictionaries

    # |V| - 1 iterations
    for _ in range(len(graph) - 1): # for each vertex in the graph, relax all edges
        for u in graph: # for each vertex u in the graph
            for v, w in graph[u]: # for each edge (u, v) with weight w, relax the edge
                relax(u, v, w, d, pi) # relax the edge (u, v) with weight w

    # check negative cycles
    for u in graph: # for each vertex u in the graph
        for v, w in graph[u]: # for each edge (u, v) with weight w, check if we can still relax the edge
            if d[v] > d[u] + w: # if we can still relax the edge, it means there is a negative-weight cycle reachable from the source vertex
                return False, d, pi # return False to indicate that there is a negative-weight cycle

    return True, d, pi # return True to signal all worked correctly, along with the distance and predecessor dictionaries

def dijkstra(graph, source):
    d, pi = initialize_single_source(graph, source) # initialize the distance and predecessor dictionaries

    S = set() # set of vertices for which we have determined the shortest path from the source vertex
    Q = [(0, source)]  # min-heap priority queue of vertices to explore, initialized with the source vertex and its distance (0)

    while Q: # while there are still vertices to explore
        current_dist, u = heapq.heappop(Q) # pop the vertex with the smallest distance from the priority queue

        if u in S: # if we have already determined the shortest path to vertex u, skip it
            continue # skip this vertex and continue to the next iteration of the loop

        S.add(u) # add vertex u to the set of vertices for which we have determined the shortest path

        for v, w in graph[u]: # for each edge (u, v) with weight w, relax the edge
            if relax(u, v, w, d, pi): # if relaxation occurred, it means we found a shorter path to vertex v
                heapq.heappush(Q, (d[v], v)) # push vertex v with its updated distance into the priority queue

    return d, pi # return the distance and predecessor dictionaries

#######################################################

def test_bellman_ford():
    graph = { # given graph
        's': [('t', 6), ('y', 7)],
        't': [('x', 5), ('y', 8), ('z', -4)],
        'y': [('x', -3), ('z', 9)],
        'x': [('t', -2)],
        'z': [('s', 2), ('x', 7)]
    }

    print("== Bellman-Ford Algorithm ==") # header
    ok, d, pi = bellman_ford(graph, 's') # run the algorithm and get the results
    if not ok: # if the algorithm returns False, it means there is a negative-weight cycle reachable from the source vertex
        print("Graph contains a negative-weight cycle")
        return

    for v in graph: # for each vertex in the graph, print the results
        print(f"\nVertex: {v}")
        print(f"Distance from s: {d[v]}")
        print("Path: ", end="")
        print_path(pi, 's', v)
        print('\n')

def test_dijkstra():
    graph = { # given graph
        's': [('t', 10), ('y', 5)],
        't': [('x', 1), ('y', 2)],
        'y': [('x', 9), ('z', 2)],
        'x': [('z', 4)],
        'z': [('s', 7), ('x', 6)]
    }

    print("== Dijkstra's Algorithm ==") # header
    d, pi = dijkstra(graph, 's') # run the algorithm and get the results

    for v in graph: # for each vertex in the graph, print the results
        print(f"\nVertex: {v}")
        print(f"Distance from s: {d[v]}")
        print("Path: ", end="")
        print_path(pi, 's', v)
        print('\n')

def main():
    # test both algorithms
    test_bellman_ford()
    test_dijkstra()

# fun python boilerplate
if __name__ == "__main__":
    main()