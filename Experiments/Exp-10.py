
import heapq

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('D', 5)],
    'C': [('A', 2), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}

heuristic = {
    'A': 10,
    'B': 7,
    'C': 8,
    'D': 2,
    'E': 0
}

def astar(start, goal):
    queue = [(heuristic[start], 0, start, [start])]
    visited = {}

    while queue:
        f, cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        for neighbour, weight in graph[node]:
            new_cost = cost + weight
            new_f = new_cost + heuristic[neighbour]

            if neighbour not in visited or new_cost < visited[neighbour]:
                heapq.heappush(
                    queue,
                    (new_f, new_cost, neighbour,
                     path + [neighbour])
                )

    return None, float('inf')


start = input("Enter starting city: ").upper()
goal = input("Enter destination city: ").upper()

path, cost = astar(start, goal)

if path:
    print("Optimal path:", " -> ".join(path))
    print("Total path cost:", cost)
else:
    print("Path not found")
