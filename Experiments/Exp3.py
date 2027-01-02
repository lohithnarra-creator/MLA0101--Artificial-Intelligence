
monkey = "Door"
box = "Window"
banana = "Center"

print("Initial Position:")
print("Monkey:", monkey)
print("Box:", box)
print("Banana:", banana)

print("\nSteps:")

print("1. Monkey moves from Door to Window.")
monkey = "Window"

print("2. Monkey pushes the box to Center.")
box = "Center"
monkey = "Center"

print("3. Monkey climbs onto the box.")
print("4. Monkey grabs the bananas.")

if monkey == box and monkey == "Center":
    print("\nSuccess! Monkey got the bananas.")
else:
    print("\nMonkey could not get the bananas.")
