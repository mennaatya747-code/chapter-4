import heapq


def reconstruct(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def uniform_cost_search(graph, start, goal):
    """UCS (Dijkstra): بيرتب الـ frontier حسب g(n) بس."""
    frontier = [(0, start)]          # (g, node)
    parent = {start: None}
    best_g = {start: 0}
    explored = 0

    while frontier:
        g, node = heapq.heappop(frontier)
        if g > best_g.get(node, float("inf")):
            continue                  # entry قديم
        explored += 1
        if node == goal:
            return reconstruct(parent, goal), g, explored
        for nxt, cost in graph[node]:
            new_g = g + cost
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = node
                heapq.heappush(frontier, (new_g, nxt))
    return None, float("inf"), explored


def a_star(graph, start, goal, h):
    """A*: f(n) = g(n) + h(n)."""
    frontier = [(h(start), 0, start)]  # (f, g, node)
    parent = {start: None}
    best_g = {start: 0}
    explored = 0

    while frontier:
        f, g, node = heapq.heappop(frontier)
        if g > best_g.get(node, float("inf")):
            continue
        explored += 1
        if node == goal:
            return reconstruct(parent, goal), g, explored
        for nxt, cost in graph[node]:
            new_g = g + cost
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = node
                heapq.heappush(frontier, (new_g + h(nxt), new_g, nxt))
    return None, float("inf"), explored


if __name__ == "__main__":
    graph = {
        "S": [("A", 1), ("B", 4)],
        "A": [("B", 2), ("C", 5), ("D", 12)],
        "B": [("C", 2)],
        "C": [("D", 3), ("G", 8)],
        "D": [("G", 2)],
        "G": [],
    }
    # heuristic: تقدير المسافة المتبقية للـ goal (admissible: أقل من أو يساوي التكلفة الحقيقية)
    h_table = {"S": 7, "A": 6, "B": 4, "C": 4, "D": 2, "G": 0}
    h = lambda n: h_table[n]

    path, cost, n = uniform_cost_search(graph, "S", "G")
    print(f"UCS : path={path}, cost={cost}, explored={n}")

    path, cost, n = a_star(graph, "S", "G", h)
    print(f"A*  : path={path}, cost={cost}, explored={n}")
