import random

class Command:
    def execute(self, game):
        pass

# User Look
class LookCommand(Command):
    def execute(self, game):
        room = game["current_room"]
        print(room["description"])
        if room["enemy"]:
            print(f"a {room['enemy']} is here")

# User Movement
class MoveCommand(Command):
    def __init__(self, direction):
        self.direction = direction

    def execute(self, game):
        current = game["current_room"]
        if self.direction in current["exits"]:
            new_room_name = current["exits"][self.direction]
            game["current_room"] = game["rooms"][new_room_name]
            print(f"you move to {new_room_name}")
        else:
            print("you can't go that way")

# User Fight
class FightCommand(Command):
    def execute(self, game):
        room = game["current_room"]
        enemy = room["enemy"]

        if enemy is None:
            print("there are no beasts here")
            return

        print(f"you fight the cursed {enemy}")
        if random.random() > 0.5:
            print(f"you killed the {enemy}")
            room["enemy"] = None
        else:
            print(f"the {enemy} escapes")
            room["enemy"] = None

# Game Locations
def create_world():
    return {
        "rooms": {
            "cathedral": {
                "description": "tall cold walls of grey surround you, wind slams shut the cathedral door",
                "exits": {"north": "central Yharnam"},
                "enemy": None
            },
        "central Yharnam": {
            "description": "a maze of Victorian streets, rooftops, sewers, and canals where beasts linger",
            "exits": {"south": "cathedral", "east": "sewers"},
            "enemy": "bloody beast"
            },
        "sewers": {
            "description": "dark, damp and gloomy tunnels, filled with groans and dripping sewage",
            "exits": {"west": "central Yharnam"},
            "enemy": "cursed rat"
            }
        },
        "current_room": None
    }


def run():
    game = create_world()
    game["current_room"] = game["rooms"]["cathedral"]

    print("welcome to tiny bloodborne")
    print("available commands: look, move north/east/south/west, fight")

    while True:
        cmd_raw = input("\nwhat do you do?").lower().strip()

        if cmd_raw == "look":
            cmd = LookCommand()
        elif cmd_raw.startswith("move"):
            direction = cmd_raw.split()[1]
            cmd = MoveCommand(direction)
        elif cmd_raw == "fight":
            cmd = FightCommand()
        elif cmd_raw == "quit":
            print("goodbye")
            break
        else:
            print("invalid command")
            continue

        cmd.execute(game)


if __name__ == "__main__":
    run()
