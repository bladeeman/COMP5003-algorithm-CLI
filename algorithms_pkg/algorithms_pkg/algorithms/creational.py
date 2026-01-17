class Character:
    def __init__(self):
        self.name = None
        self.weapon1 = None
        self.weapon2 = None
        self.armour_head = None
        self.armour_mid = None
        self.armour_legs = None
        self.armour_hand = None
        self.spell = None

    def __str__(self):
        return (
            f"Class: {self.name}\n"
            f"WeaponR: {self.weapon1}\n"
            f"WeaponL: {self.weapon2}\n"
            f"Head: {self.armour_head}\n"
            f"Body: {self.armour_mid}\n"
            f"Hands: {self.armour_hand}\n"
            f"Legs: {self.armour_legs}\n"
            f"Spell: {self.spell}\n"
        )
    
# Interface
class CharacterBuilder:
    def __init__(self):
        self.character = Character()

    def set_name(self):
        pass
    
    def add_weapon1(self):
        pass

    def add_weapon2(self):
        pass

    def add_armour_head(self):
        pass

    def add_armour_mid(self):
        pass

    def add_armour_hand(self):
        pass

    def add_armour_legs(self):
        pass

    def add_spell(self):
        pass

    def build(self):
        return self.character
    

# Builder: Astrologer
class AstrologerBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Astrologer"

    def add_weapon1(self):
        self.character.weapon1 = "Astrologer's Staff"

    def add_weapon2(self):
        self.character.weapon2 = "Short Sword"

    def add_armour_head(self):
        self.character.armour_head = "Astrologer Hood"

    def add_armour_mid(self):
        self.character.armour_mid = "Astrologer Robe"

    def add_armour_hand(self):
        self.character.armour_hand = "Astrologer Gloves"

    def add_armour_legs(self):
        self.character.armour_legs = "Astrologer Trousers"

    def add_spell(self):
        self.character.spell = "Glintstone Arc"

# Builder: Bandit
class BanditBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Bandit"

    def add_weapon1(self):
        self.character.weapon1 = "Great Knife"

    def add_weapon2(self):
        self.character.weapon2 = "Buckler"

    def add_armour_head(self):
        self.character.armour_head = "Bandit Mask"

    def add_armour_mid(self):
        self.character.armour_mid = "Bandit Garb"

    def add_armour_hand(self):
        self.character.armour_hand = "Bandit Manchettes"

    def add_armour_legs(self):
        self.character.armour_legs = "Bandit Boots"

    def add_spell(self):
        self.character.spell = ""

# Builder: Confessor
class ConfessorBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Confessor"

    def add_weapon1(self):
        self.character.weapon1 = "Broadsword"

    def add_weapon2(self):
        self.character.weapon2 = "Finger Seal"

    def add_armour_head(self):
        self.character.armour_head = "Confessor Hood"

    def add_armour_mid(self):
        self.character.armour_mid = "Confessor Armour"

    def add_armour_hand(self):
        self.character.armour_hand = "Confessor Gloves"

    def add_armour_legs(self):
        self.character.armour_legs = "Confessor Boots"

    def add_spell(self):
        self.character.spell = "Urgent Heal"

# Builder: Hero
class HeroBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Hero"

    def add_weapon1(self):
        self.character.weapon1 = "Battle Axe"

    def add_weapon2(self):
        self.character.weapon2 = "Short Sword"

    def add_armour_head(self):
        self.character.armour_head = "Champion Headband"

    def add_armour_mid(self):
        self.character.armour_mid = "Champion Pauldron"

    def add_armour_hand(self):
        self.character.armour_hand = "Champion Bracers"

    def add_armour_legs(self):
        self.character.armour_legs = "Champion Gaiters"

    def add_spell(self):
        self.character.spell = ""

# Builder: Prisoner
class PrisonerBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Prisoner"

    def add_weapon1(self):
        self.character.weapon1 = "Estoc"

    def add_weapon2(self):
        self.character.weapon2 = "Rift Shield"

    def add_armour_head(self):
        self.character.armour_head = "Prisoner Iron Mask"

    def add_armour_mid(self):
        self.character.armour_mid = "Prisoner Clothing"

    def add_armour_hand(self):
        self.character.armour_hand = ""

    def add_armour_legs(self):
        self.character.armour_legs = "Prisoner Trousers"

    def add_spell(self):
        self.character.spell = "Magic Glintblade"

# Builder: Prophet
class ProphetBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Prophet"

    def add_weapon1(self):
        self.character.weapon1 = "Short Spear"

    def add_weapon2(self):
        self.character.weapon2 = "Finger Seal"

    def add_armour_head(self):
        self.character.armour_head = "Prophet Blindfold"

    def add_armour_mid(self):
        self.character.armour_mid = "Prophet Robe"

    def add_armour_hand(self):
        self.character.armour_hand = ""

    def add_armour_legs(self):
        self.character.armour_legs = "Prophet Trousers"

    def add_spell(self):
        self.character.spell = "Catch Flame"

# Builder: Samurai
class SamuraiBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Samurai"

    def add_weapon1(self):
        self.character.weapon1 = "Uchigatana"

    def add_weapon2(self):
        self.character.weapon2 = "Red Thorn Roundshield"

    def add_armour_head(self):
        self.character.armour_head = "Land of Reeds Helm"

    def add_armour_mid(self):
        self.character.armour_mid = "Land of Reeds Armour"

    def add_armour_hand(self):
        self.character.armour_hand = "Land of Reeds Gauntlets"

    def add_armour_legs(self):
        self.character.armour_legs = "Land of Reeds Greaves"

    def add_spell(self):
        self.character.spell = ""

# Builder: Vagabond
class VagabondBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Vagabond"

    def add_weapon1(self):
        self.character.weapon1 = "Halberd"

    def add_weapon2(self):
        self.character.weapon2 = "Heater Shield"

    def add_armour_head(self):
        self.character.armour_head = "Vagabond Knight Helm"

    def add_armour_mid(self):
        self.character.armour_mid = "Vagabond Knight Helm"

    def add_armour_hand(self):
        self.character.armour_hand = "Vagabond Knight Gauntlets"

    def add_armour_legs(self):
        self.character.armour_legs = "Vagabond Knight Greaves"

    def add_spell(self):
        self.character.spell = ""

# Builder: Warrior
class WarriorBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Warrior"

    def add_weapon1(self):
        self.character.weapon1 = "Scimitar"

    def add_weapon2(self):
        self.character.weapon2 = "Scimitar"

    def add_armour_head(self):
        self.character.armour_head = "Blue Cloth Cowl"

    def add_armour_mid(self):
        self.character.armour_mid = "Blue Cloth Vest"

    def add_armour_hand(self):
        self.character.armour_hand = "Warrior Gauntlets"

    def add_armour_legs(self):
        self.character.armour_legs = "Warrior Greaves"

    def add_spell(self):
        self.character.spell = ""

# Builder: Wretch
class WretchBuilder(CharacterBuilder):
    def set_name(self):
        self.character.name = "Wretch"

    def add_weapon1(self):
        self.character.weapon1 = "Club"

    def add_weapon2(self):
        self.character.weapon2 = ""

    def add_armour_head(self):
        self.character.armour_head = ""

    def add_armour_mid(self):
        self.character.armour_mid = ""

    def add_armour_hand(self):
        self.character.armour_hand = ""

    def add_armour_legs(self):
        self.character.armour_legs = ""

    def add_spell(self):
        self.character.spell = ""

# Director
class CharacterDirector:
    def __init__(self, builder: CharacterBuilder):
        self.builder = builder

    def create_character(self):
        self.builder.set_name()
        self.builder.add_weapon1()
        self.builder.add_weapon2()
        self.builder.add_armour_head()
        self.builder.add_armour_mid()
        self.builder.add_armour_hand()
        self.builder.add_armour_legs()
        self.builder.add_spell()
        return self.builder.build()

# Client Interface
def run():
    builders = {
        "1": AstrologerBuilder,
        "2": BanditBuilder,
        "3": ConfessorBuilder,
        "4": HeroBuilder,
        "5": PrisonerBuilder,
        "6": ProphetBuilder,
        "7": SamuraiBuilder,
        "8": VagabondBuilder,
        "9": WarriorBuilder,
        "10": WretchBuilder,
    }

    while True:
        print("\n=== Elden Ring Character Builder ===")
        for key, name in zip(builders.keys(), [
            "Astrologer", "Bandit", "Confessor", "Hero", "Prisoner",
            "Prophet", "Samurai", "Vagabond", "Warrior", "Wretch"
        ]):
            print(f"{key}. {name}")
        print("0. Return to main menu")

        choice = input("Choose a class: ").strip()

        if choice == "0":
            return

        if choice in builders:
            character = CharacterDirector(builders[choice]()).create_character()
            print(character)
            input("Press Enter to return...")
        else:
            print("Invalid input.")