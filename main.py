class CharacterGenerator:
    def __init__(self):
        self.races = ["Human", "Elf", "Dwarf", "Orc", "Goblin"]
        self.classes = ["Warrior", "Mage", "Rogue", "Healer", "Berserker"]
        self.attributes = ["Strength", "Intelligence", "Agility", "Endurance", "Luck"]
        self.equipment = ["Sword", "Shield", "Bow", "Armor", "Magic Wand"]

    def generate_character(self):
        import random
        character = {
            "Name": self.generate_name(),
            "Race": random.choice(self.races),
            "Class": random.choice(self.classes),
            "Attributes": {attribute: random.randint(1, 10) for attribute in self.attributes},
            "Equipment": [random.choice(self.equipment) for _ in range(random.randint(1, 3))]
        }
        return character

    def generate_name(self):
        import random
        first_names = ["John", "Alice", "Bob", "Eve", "Mike"]
        last_names = ["Smith", "Johnson", "Williams", "Jones", "Davis"]
        return f"{random.choice(first_names)} {random.choice(last_names)}"

    def print_character(self, character):
        print(f"Name: {character['Name']}")
        print(f"Race: {character['Race']}")
        print(f"Class: {character['Class']}")
        print("Attributes:")
        for attribute, value in character["Attributes"].items():
            print(f"  {attribute}: {value}")
        print("Equipment:")
        for equipment in character["Equipment"]:
            print(f"  {equipment}")

    def save_character(self, character, filename):
        import json
        with open(filename, "w") as file:
            json.dump(character, file)

    def load_character(self, filename):
        import json
        with open(filename, "r") as file:
            return json.load(file)

generator = CharacterGenerator()
while True:
    print("1. Generate character")
    print("2. Print character")
    print("3. Save character")
    print("4. Load character")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        character = generator.generate_character()
        print("Character generated!")
    elif choice == "2":
        if 'character' in locals():
            generator.print_character(character)
        else:
            print("No character generated!")
    elif choice == "3":
        if 'character' in locals():
            filename = input("Enter filename: ")
            generator.save_character(character, filename)
            print("Character saved!")
        else:
            print("No character generated!")
    elif choice == "4":
        filename = input("Enter filename: ")
        character = generator.load_character(filename)
        print("Character loaded!")
    elif choice == "5":
        break
    else:
        print("Invalid choice!")