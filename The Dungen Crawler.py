class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}  # Dictionary to store connected rooms

    def set_exit(self, direction, room):
        self.exits[direction] = room

class Player:
    def __init__(self, name, starting_room):
        self.name = name
        self.current_room = starting_room
        self.inventory = []

    def move(self, direction):
        if direction in self.current_room.exits:
            self.current_room = self.current_room.exits[direction]
            print(f"Moving to {self.current_room.name}...")
        else:
            print("❌ You can't go that way!")

# --- Setup the World ---
def build_world():
    # 1. Create Rooms
    hall = Room("The Great Hall", "A massive room with a dim chandelier.")
    kitchen = Room("The Kitchen", "It smells like old soup. There is a door to the East.")
    armory = Room("The Armory", "Dusty swords line the walls. There is a door to the West.")

    # 2. Connect Rooms (North, South, East, West)
    hall.set_exit("west", kitchen)
    hall.set_exit("east", armory)
    kitchen.set_exit("east", hall)
    armory.set_exit("west", hall)

    return Player("Hero", hall)

# --- Main Game Loop ---
def play():
    player = build_world()
    print("=== WELCOME TO THE DUNGEON ===")

    while True:
        print(f"\nLocation: {player.current_room.name}")
        print(player.current_room.description)
        print(f"Exits: {', '.join(player.current_room.exits.keys())}")

        command = input("\nWhat do you want to do? (move [direction] / quit): ").lower().split()

        if not command:
            continue

        if command[0] == "quit":
            print("Thanks for playing!")
            break
        elif command[0] == "move" and len(command) > 1:
            player.move(command[1])
        else:
            print("❌ I don't understand that command. Try 'move east' or 'quit'.")

if __name__ == "__main__":
    play()
