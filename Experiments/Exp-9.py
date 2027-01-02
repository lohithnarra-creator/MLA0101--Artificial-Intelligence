
import heapq

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D', 'E'],
    'D': ['B', 'C', 'E'],
    'E': ['C', 'D']
}

heuristic = {
    'A': 10,
    'B': 7,
    'C': 8,
    'D': 2,
    'E': 0
}

def greedy(start, goal):
    queue = [(heuristic[start], start, [start])]
    visited = set()

    while queue:
        h, node, path = heapq.heappop(queue)

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(
                        queue,
                        (heuristic[neighbour],
                         neighbour,
                         path + [neighbour])
                    )

    return None


start = input("Enter starting city: ").upper()
goal = input("Enter destination city: ").upper()

path = greedy(start, goal)

if path:
    print("Greedy Best-First Search Path:", " -> ".join(path))
else:
    print("Path not found")
