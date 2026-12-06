import random
"""
RPG SHOP: HOW THE PROGRAM WORKS

START
1. The shop is stocked with items (name, price, weight, stock).
2. You enter your name. You start with 100 gold, a 10 kg carry limit, and an empty bag.
3. A prompt appears and waits for your commands.

COMMANDS
shop         -> Lists every item with price, weight, and stock.
inv          -> Lists your items, gold, and weight used (e.g. 4/10).
buy Sword    -> Gold goes down, Sword goes in your bag, shop stock drops by 1.
                Fails with: "Out of stock", "Not enough gold", or "Too heavy".
sell Sword   -> Sword leaves your bag, you get half its price, shop stock goes up by 1.
                Fails with: "You don't own that".
use Potion   -> You heal and the Potion is removed from your bag.
use Sword    -> The Sword is equipped and stays in your bag.
                Fails with: "You don't own that".
sort         -> Shows your bag ordered cheapest to most expensive.
quit         -> Program ends.

RULES THE PROGRAM ALWAYS FOLLOWS
1. Gold can never go negative.
2. You can never carry more than your weight limit.
3. A failed purchase changes nothing (gold, bag, and shop stock stay the same).
4. Buying checks in this order: stock, then gold, then weight.
5. Consumables (Potions) are used up. Equipment (Weapons) is kept.
"""

commandList = ['cmds', 'buy', 'sell', 'use', 'sort', 'quit', 'shop'] #use should be accompanied by something the player owns in their inventory e.g use sword.


class Player:  #the player can buy stuff and use stuff. Inventory taking and gaining, losing or adding weight, 
    def __init__(self, Name, Inventory=[], gold=100, weightLimit = 10):
        self.Name = Name
        self.Inventory = Inventory
        self.Gold = gold
        self.WeightLimit = weightLimit

    def ChangeQuantity(self, quantityType, amount): #so we can reduce/add weight or gold. E.g changequantity(Gold, -100)
        if not hasattr(self, quantityType):
            raise ValueError(f"Quantity type: {quantityType} doesn't exist")

        thisQuantityTypeValue = getattr(self, quantityType)

        newValue = thisQuantityTypeValue + amount
       
        if newValue<0:
             raise ValueError("Amount withdrawn is greater than what you currently have")       
        else:
            setattr(self, quantityType, thisQuantityTypeValue + amount)

    def AddItemToInventory(self, Item):
        self.Inventory.append(Item)

#Now make shop. Should be a class as it: has data, behaviour (logic) and rules. If a dictionairy, it cant have rules etc. Just simpler to use class.
#clas with stock invnetory with stock and price available (show inventory), buy command, sell command. If buy, stock goes down by 1. If sell, stock goes up by one. 
#constantly ask the player for their command.

class Shop:
    def __init__(self):
        self.ShopInventory = {
            "Sword": {
                "Value" : 120,
                "Stock" : 2
            },
            "Potion" : {
                "Value" : 140,
                "Stock" : 2
            }
        }

    def playerBuyingOrSelling(plr, cmd, item): #e.g (dude, sword, buy)
        if item in Shop.ShopInventory:
            if cmd == "buy":
                Shop.ShopInventory[item]["Stock"] -= 1
            elif cmd == "sell":
                Shop.ShopInventory[item]["Stock"] += 1


def main():
    PlayerName = input("Enter your name: ")
    plr = Player(PlayerName)
    newShop = Shop()

    print("Command list: ")
    for cmd in commandList:
        print(cmd)

    while True:
        try:
            plrCmd = input("Enter your command: " ).lower().strip()
            if plrCmd not in commandList:
                raise ValueError
        
        except ValueError:
            print("Please enter a valid command!")
            continue

        if plrCmd == "cmds":
            for cmd in commandList:
                print(cmd)

        if plrCmd == "quit":
            print("exitting program")
            break

        if plrCmd == "shop":
            for shopItem, shopDetails in newShop.ShopInventory.items():
                print(f"{shopItem}: Costs {shopDetails["Value"]} gold. {shopDetails["Stock"]} currently in stock")

        if plrCmd == "buy":
            print("bleh")

main()

#commandList = ['cmds', 'buy', 'sell', 'use', 'sort', 'quit', 'shop'] 