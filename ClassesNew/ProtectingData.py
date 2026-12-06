class Health:
    def __init__(self, health=100):
        self._health = health

    @property
    def health(self):
        return self._health
    
    def take_damage(self, dmg):
        self._health -= dmg
        if dmg > self._health:
            self._health = 0
        return self._health

    def heal(self, heal):
        self._health += heal
        if self._health + heal > 100: 
            self._health = 100
        return self._health

def main():
    newHealth = Health()
    print(newHealth.take_damage(150))
    print(newHealth.heal(500))

main()