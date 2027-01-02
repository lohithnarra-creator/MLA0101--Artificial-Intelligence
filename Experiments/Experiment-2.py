
from collections import deque

def water_jug(capacity1, capacity2, target):
    queue = deque([(0, 0)])
    visited = set()

    while queue:
        x, y = queue.popleft()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        print("Jug 1:", x, "Jug 2:", y)

        if x == target or y == target:
            print("Target achieved!")
            return

        states = [
            (capacity1, y),
            (x, capacity2),
            (0, y),
            (x, 0),
            (x - min(x, capacity2-y),
             y + min(x, capacity2-y)),
            (x + min(y, capacity1-x),
             y - min(y, capacity1-x))
        ]

        for state in states:
            if state not in visited:
                queue.append(state)

    print("Solution not found")


a = int(input("Enter first jug capacity: "))
b = int(input("Enter second jug capacity: "))
target = int(input("Enter target amount: "))

water_jug(a, b, target)
