import heapq

# Graph definition (undirected edges as in the PDF)
graph = {
    'A': [('B', 6), ('F', 3)],
    'B': [('A', 6), ('C', 3), ('D', 2)],
    'C': [('B', 3), ('E', 5), ('D', 1)],
    'D': [('B', 2), ('C', 1), ('E', 8)],
    'E': [('C', 5), ('D', 8), ('I', 5), ('J', 5)],
    'F': [('A', 3), ('G', 1), ('H', 7)],
    'G': [('F', 1), ('I', 3)],
    'H': [('F', 7), ('I', 2)],
    'I': [('G', 3), ('H', 2), ('J', 3), ('E', 5)],
    'J': [('E', 5), ('I', 3)]
}

# Heuristic values (h) from the PDF
heuristic = {
    'A': 10,
    'B': 8,
    'C': 5,
    'D': 7,
    'E': 3,
    'F': 6,
    'G': 5,
    'H': 3,
    'I': 1,
    'J': 0
}

def a_star(start, goal):
    """
    Robust A* implementation:
     - uses g_score dict to keep best-known cost to each node
     - uses parent pointers (came_from) to reconstruct the path
     - priority queue entries: (f_score, g_score, node)
     - skips outdated queue entries when a better g_score already exists
    """
    # Best-known cost from start to each node
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0

    # For path reconstruction
    came_from = {}

    # Priority queue (min-heap) ordered by f = g + h
    pq = []
    heapq.heappush(pq, (heuristic[start], 0, start))

    while pq:
        f, g, node = heapq.heappop(pq)

        # If this popped entry has a worse g than the best-known, skip it
        if g > g_score.get(node, float('inf')):
            continue

        # Goal test
        if node == goal:
            # Reconstruct path using came_from
            path = []
            cur = goal
            while cur in came_from:
                path.append(cur)
                cur = came_from[cur]
            path.append(start)
            path.reverse()
            return path, g_score[goal]

        # Expand neighbors
        for neighbor, cost in graph.get(node, []):
            tentative_g = g_score[node] + cost
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = node
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic.get(neighbor, 0)
                heapq.heappush(pq, (f_score, tentative_g, neighbor))

    # If queue empties and goal not reached
    return None, float('inf')

# Example run
if __name__ == "__main__":
    path, cost = a_star('A', 'J')
    if path:
        print("Most cost-effective path:", " → ".join(path))
        print("Total cost:", cost)
    else:
        print("Goal not reachable.")
