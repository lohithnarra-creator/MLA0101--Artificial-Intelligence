
import heapq

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('D', 5)],
    'C': [('A', 2), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}

def ucs(start, goal):
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(
                        queue,
                        (cost + weight, neighbour, path + [neighbour])
                    )

    return None, float('inf')


start = input("Enter starting city: ").upper()
goal = input("Enter destination city: ").upper()

path, cost = ucs(start, goal)

if path:
    print("Minimum cost path:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("Path not found")
