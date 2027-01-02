temperature = int(input("Enter temperature: "))
light = input("Is it dark? (yes/no): ").lower()
motion = input("Is motion detected? (yes/no): ").lower()

print("\nSmart Home Agent Actions:")

if temperature > 30:
    print("Action: Turn ON Air Conditioner")
else:
    print("Action: Turn OFF Air Conditioner")

if light == "yes":
    print("Action: Turn ON Lights")
else:
    print("Action: Turn OFF Lights")

if motion == "no":
    print("Action: Activate Security System")
else:
    print("Action: Security System in Monitoring Mode")
