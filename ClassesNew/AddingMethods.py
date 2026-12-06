class Player:
    def __init__(self, health=100):
        self.Health = 100

    def take_damage(self, dmg): #self allows a class to keep track of which individual object's data it is reading or modifying.
        self.Health -= dmg

    def heal(self, amount):
        self.Health += amount

    def __str__(self):
        return(str(self.Health))

def main():
    NewPlayer = Player()
    NewPlayer.take_damage(50)
    NewPlayer.heal(20)
    print(NewPlayer)

main()