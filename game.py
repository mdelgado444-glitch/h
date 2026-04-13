import random 

def create_character():
    name= input("Enter your character's name: ")
    character_class= input("Choose your character's class (Warrior, Mage, Rogue): ")

    player = {
        "name": name,
        "class": character_class,
        "health": 100,
        "attack": 15,
        "defense": 10,
        "gold": 0,
        "level": 1,
        "xp": 0
    }

    print("Character created!")
    return player

def view_character(player):
    print("/n--- CHARACTER ---")
    for key in player:
        print(f"{key}: {player[key]}")

def explore(player, inventory):
    event= random.choice(["enemy", "treasure", "empty"])

    if event == "enemy":
        print("/nEnemy appeared!")
        enemy_health = 30

        while enemy_health > 0 and player["health"] > 0:
            enemy_health -= player["attack"]
            print("You attack!")

            if enemy_health > 0:
                player["health"] -= 10
                print("Enemy attacks back!")

        if player["health"] <= 0:
            print("Game Over")
            return False
        else:
            print("You defeated the enemy!")
            player["gold"] += 50

    elif event == "treasure":
        print("You found a treasure!")
        inventory.append("potion")

    else:
        print("Empty room")

    return True

def view_inventory(inventory):
    print("/n--- INVENTORY ---")
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print(item)

def use_item(player, inventory):
    if "Potion" in inventory:
        player["health"] += 20
        inventory.remove("Potion")
        print("Used Potion! +20 health.")
    else:
        print("No items to use.")

def save_game(player, inventory):
    file = open("savegame.txt", "w")

    file.write(player["name"] + "\n")
    file.write(player["class"] + "\n")
    file.write(str(player["health"]) + "\n")
    file.write(str(player["attack"]) + "\n")
    file.write(str(player["defense"]) + "\n")
    file.write(str(player["gold"]) + "\n")
    file.write(str(player["level"]) + "\n")
    file.write(str(player["xp"]) + "\n")
    for item in inventory:
        file.write(item + "\n")

    file.close()
    print("Game saved!")

def load_game():
    try:
        file = open("savegame.txt", "r")
        lines = file.readlines()

        player = {
            "name": lines[0].strip(),
            "class": lines[1].strip(),
            "health": int(lines[2].strip()),
            "attack": int(lines[3].strip()),
            "defense": int(lines[4].strip()),
            "gold": int(lines[5].strip()),
            "level": int(lines[6].strip()),
            "xp": int(lines[7].strip())
        }

        inventory = []
        for line in lines[8:]:
            inventory.append(line.strip())

        file.close()
        print("Game loaded!")
        return player, inventory
    
    except:
        print("No save file found.")
        return None, None
    
def main():
    player = create_character()
    inventory = []

    while True:
        print("/n--- MENU ---")
        print("1. View Character")
        print("2. Explore Dungeon")
        print("3. View Inventory")
        print("4. Use Item")
        print("5. Save Game")
        print("6. Load Game")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_character(player)
        elif choice == "2":
            if not explore(player, inventory):
                break
        elif choice == "3":
            view_inventory(inventory)
        elif choice == "4":
            use_item(player, inventory)
        elif choice == "5":
            save_game(player, inventory)
        elif choice == "6":
            player, inventory = load_game()
            if player is None:
                player = create_character()
                inventory = []
        elif choice == "7":
            print("Exiting game.")
            break
        else:
            print("Invalid option. Try again.")

def check_level_up(player):
    if player["xp"] >= 100:
        player["level"] += 1
        player["xp"] = 0
        player["health"] += 20
        player["attack"] += 5
        player["defense"] += 5
        print("You leveled up!")


def main():
    player = create_character()
    inventory = []

    while True:
        print("/n--- MENU ---")
        print("1. View Character")
        print("2. Explore Dungeon")
        print("3. View Inventory")
        print("4. Use Item")
        print("5. Save Game")
        print("6. Load Game")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_character(player)
        elif choice == "2":
            if not explore(player, inventory):
                break
        elif choice == "3":
            view_inventory(inventory)
        elif choice == "4":
            use_item(player, inventory)
        elif choice == "5":
            save_game(player, inventory)
        elif choice == "6":
            player, inventory = load_game()
            if player is None:
                player = create_character()
                inventory = []
        elif choice == "7":
            print("Exiting game.")
            break
        else:
            print("Invalid option. Try again.")

main()