# bfs_experiment.py
from collections import deque

class Graph:
    def __init__(self, adjacency=None, directed=False):
        """
        adjacency: dict mapping node -> list of neighbors
        directed:  False for undirected graph, True for directed graph
        """
        self.graph = adjacency if adjacency is not None else {}
        self.directed = directed

    def add_edge(self, u, v):
        """Add edge u->v (and v->u if undirected)."""
        self.graph.setdefault(u, []).append(v)
        if not self.directed:
            self.graph.setdefault(v, []).append(u)

    def bfs_traversal(self, start):
        """Return list of nodes in BFS order starting from start."""
        visited = set()
        order = []
        queue = deque()

        visited.add(start)
        queue.append(start)

        while queue:
            node = queue.popleft()
            order.append(node)

            for neigh in self.graph.get(node, []):
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append(neigh)
        return order

    def bfs_levels(self, start):
        """
        Return a dict: level -> list of nodes at that BFS level from start.
        Level 0 contains the start node.
        """
        visited = set([start])
        queue = deque([(start, 0)])
        levels = {}

        while queue:
            node, lvl = queue.popleft()
            levels.setdefault(lvl, []).append(node)

            for neigh in self.graph.get(node, []):
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append((neigh, lvl + 1))
        return levels

    def bfs_shortest_path(self, start, target):
        """
        For unweighted graphs: returns shortest path (list of nodes) from start to target.
        If no path exists, returns None.
        """
        if start == target:
            return [start]

        visited = set([start])
        parent = {start: None}
        queue = deque([start])

        while queue:
            node = queue.popleft()
            for neigh in self.graph.get(node, []):
                if neigh not in visited:
                    visited.add(neigh)
                    parent[neigh] = node
                    queue.append(neigh)
                    if neigh == target:
                        # reconstruct path
                        path = [target]
                        while parent[path[-1]] is not None:
                            path.append(parent[path[-1]])
                        path.reverse()
                        return path
        return None

if __name__ == "__main__":
    # Example graph from your lab manual (directed as in PDF example)
    adjacency = {
        5: [3, 7],
        3: [2, 4],
        7: [8],
        2: [],
        4: [8],
        8: []
    }
    g = Graph(adjacency=adjacency, directed=True)

    start_node = 5
    print("Graph (adjacency):", g.graph)
    print("\nBFS traversal from", start_node, ":", g.bfs_traversal(start_node))

    print("\nBFS levels from", start_node, ":")
    for lvl, nodes in g.bfs_levels(start_node).items():
        print(" Level", lvl, "->", nodes)

    # Example shortest path (unweighted)
    print("\nShortest path 5 -> 8:", g.bfs_shortest_path(5, 8))
