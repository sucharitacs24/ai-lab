location = input("Enter vacuum cleaner starting location (A/B): ").strip().upper()
status_A = input("Enter status of Room A (Clean/Dirty): ").strip().capitalize()
status_B = input("Enter status of Room B (Clean/Dirty): ").strip().capitalize()

try:
    battery = float(input("Enter battery percentage (0-100): ").strip())
    valid_battery = 0 <= battery <= 100
except ValueError:
    valid_battery = False

if location not in ("A", "B") or status_A not in ("Clean", "Dirty") or status_B not in ("Clean", "Dirty") or not valid_battery:
    print("Invalid input. Enter A/B, Clean/Dirty, and a battery percentage from 0 to 100.")
elif battery < 60:
    print(f"Battery is at {battery:g}% (below 60%). Vaccuum cleaner will not run.")
else:
    print(f"Battery OK ({battery:g}% >= 60%). Starting cleaning...")
    goal = False

    while not goal:
        if location == "A":
            current_status = status_A
        else:
            current_status = status_B

        if current_status == "Dirty":
            action = "Suck"
        elif location == "A" and status_B == "Dirty":
            action = "Move Right"
        elif location == "B" and status_A == "Dirty":
            action = "Move Left"
        else:
            action = "Stop"

        if action == "Suck":
            if location == "A":
                status_A = "Clean"
            else:
                status_B = "Clean"
        elif action == "Move Right":
            location = "B"
        elif action == "Move Left":
            location = "A"

        if status_A == "Clean" and status_B == "Clean":
            goal = True

        print("Location:", location, "| Action:", action, "| Battery:", f"{battery:g}%")
        print("Room A:", status_A, "| Room B:", status_B)
        print()

    print(f"GOAL ACHIEVED: Both rooms are clean! (Battery: {battery:g}%)")