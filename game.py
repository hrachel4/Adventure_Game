name = input("What is your name? ")
player2name = input("What is your partner's name? ")


class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health
        self.inventory = []

    def show_stats(self):
        print(f"{self.name}")
        print(f"Health: ", {self.health})
        print(f"Inventory: ", {self.inventory})

    def add_item(self, item):
        self.inventory.append(item)
        print(f"**{item} was added to your inventory**")

    def attack(self, other):
        damage = 20
        other.health -= damage
        print(f"{self.name} attacks {other.name} for {damage} damage!")


player = Character(name, 100)
dragon = Character("Dragon", 75)

def intro():
    print(f"Welcome to the Awesome Adventure Game, {player.name}!")
    print("You wake up in a cold, dark room.")
    print(f"You feel rested and your health is {player.health}%")
    print(f"You check you pockets and your inventory is empty! {player.inventory}")
    print("You look around and see your sword and shield.")
    player.add_item("sword")
    player.add_item("shield")
    print("There is a door to your LEFT and a door to your RIGHT.")



intro()

def start():
    def combat(player, dragon):
        while player.health > 0 and dragon.health > 0:
            action = input("Do you want to ATTACK or RUN?").lower().strip()
            if action == "attack":
                player.attack(dragon)
                print(f"Dragon's health is now {dragon.health}%")
            if dragon.health > 0:
                dragon.attack(player)
                print(f"{player.name}'s health is now {player.health}%")
            elif action == "run":
                print("You ran away safely!")
            start()
        else:
            print("Don't just stand there, do something!")
            combat(player, dragon)
    choice = input("Which direction do you choose?").lower().strip()

# rooms to explore
# Treasure Room
    def treasure_room():
        print("Congratulations! You found the treasure and won the game!")
# Monster Room
    def monster_room():
        print("A wild dragon appears!")
        print("RAWWWWWRRRR!")
        print("It looks angry...")
        action = input("Are you going to FIGHT or RUN?").lower().strip()
        if action == "fight":
            combat(player, dragon)
        elif action == "run":
            print("You escaped the dragon!")
            print("You are back in the main room.")
            start()
        else:
            print("Don't just stand there, do something!")
            monster_room()

    if choice == "left":
        print("You open the left door and step into a room filled with gold and jewels!")
        treasure_room()
    elif choice == "right":
        print("You open the right door and step into a room filled with darkness...")
        monster_room()
    else:
        print("You stand still and do ponder what to do next.")
        start()

while True:
    start()
    again = input("Do you want to play again? (yes/no)").lower().strip()
    if again != "yes":
        print("Thanks for playing! Goodbye!")
        break
    elif again == "yes":
        print("Restarting the game...")
    else:
        print("Invalid input. Exiting the game.")
        break