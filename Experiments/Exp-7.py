
rooms = {
    'A': None,
    'B': 'Safe',
    'C': 'Obstacle',
    'D': 'Safe'
}

current = input("Enter starting room (A/B/C/D): ").upper()

print("\nAgent starts searching...")

for room in rooms:
    if room == current:
        print("Current room:", room)

    print("\nObserving room:", room)

    if rooms[room] is None:
        print("Status unknown. Agent observes the room.")
        rooms[room] = input(
            "Enter observed status (Safe/Obstacle): "
        ).capitalize()

    if rooms[room] == "Safe":
        print("Room is safe. Agent can move.")
    else:
        print("Obstacle detected. Agent avoids this room.")

print("\nFinal Knowledge of Environment:")

for room, status in rooms.items():
    print(room, ":", status)
