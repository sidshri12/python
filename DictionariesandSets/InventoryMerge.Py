# You have two store inventories, each a dictionary mapping item names to {"quantity": int, "price": float}. 
# Write a function that merges them into one inventory. If an item appears in both, add the quantities together and keep the higher price. 
# Then write a second function that returns the total value of the merged inventory (quantity × price, summed). 
# Items with a quantity of 0 after merging should be removed.

def GetInt(message):
    while True:
        try:
            inp = int(input(message))
        except ValueError:
            print("Please input a number!")
        else:
            break
    return inp


def PromptForItemsToInventory(inventoryNum):
#ask for item, then ask for its price, then add it as a member in the inventory. If an inventory item has the same name as the other, then increase its quantity.
    Inventory = [] #list of thibngs with dictionairy 
    NumberOfInputs = GetInt(f"How many items would you like in inventory {inventoryNum}?: ") #now u got the amount of items.
    
    for i in range(NumberOfInputs): #for each item, prompt the name and price, then store it in inventory
        MakeANewItem = True
        ItemName = input("What is the name of the item?: ")
        ItemPrice = GetInt(f"What is the price of item '{ItemName}'? ")
        #if the name and price of the item is the same as another item, then dont add a new member: increase the quantity.

        for item in Inventory:
            itemsName = item["Name"]
            itemsPrice = item["Price"]
            if ItemName == itemsName: #if exactly the same, increase its stock. Do not add it as another item
                if ItemPrice > itemsPrice:
                    item["Price"] = ItemPrice
                item["Stock"] += 1
                MakeANewItem = False
                
        
        if MakeANewItem == True:
            Item = {
                "Name" : ItemName,
                "Price" : ItemPrice,
                "Stock" : 1
            }
            Inventory.append(Item)
        
    return Inventory

def MergeInventories(inventory1, inventory2):
    NewInventory = []
    for item in inventory1:
        NewInventory.append(item)
    for item in inventory2:
        NewInventory.append(item)

    return NewInventory


def main():
    Inventory1 = PromptForItemsToInventory(1)
    print(Inventory1)
    Inventory2 = PromptForItemsToInventory(2)
    print(Inventory2)

    Inventory3 = MergeInventories(Inventory1, Inventory2)
    print(Inventory3)

main()