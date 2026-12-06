class Enemy:
    Count = 0
    def __init__(self, name):
        self.Name = name
        Enemy.Count += 1

    @classmethod
    def from_string(cls, datastring):
        name = datastring
        return cls(name)

    @staticmethod
    def is_valid_name(name):# does not use the class. Lives inside the class for logic/organisation sake
        if name != None:
            return True
        return False


def main():
    goblin = Enemy.from_string("Goblin")
    dog = Enemy.from_string("Dog")
    bat = Enemy.from_string("Bat")

    print(Enemy.Count)
    print(Enemy.is_valid_name("ponu"))

main()