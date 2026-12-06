class Item():
    def __init__(self, name, value):
        self.Name = name   
        self.Value = value

    def __str__(self):
        return self.Name

    def __repr__(self):
        return f"'{self.Name}'"

class Inventory():
    def __init__(self):
        self.Items = [] #we should confirm whether the input is an item or not.

    def add(self, *items):
        for item in items:
            self.Items.append(item)
        
    def remove(self, *items):
        for item in items:
            if item in self.Items:
                 self.Items.remove(item)
        

    def total_value(self):
        self.totalValue = 0 
        Items = self.Items
        for item in Items: #each item is a class instance, with a name and a value
            itemValue = item.Value
            self.totalValue += itemValue

        return self.totalValue

    def __str__(self):
        return(str(self.Items))

def main():
    Item1 = Item("Bob", 300)
    Item2 = Item("A", 100)
    Item3 = Item("C", 1000)

    PlrInventory = Inventory()
    PlrInventory.add(Item1, Item2, Item3)
    print(PlrInventory.total_value())

    PlrInventory.remove(Item1, "na")
    print(PlrInventory.total_value())
    print(PlrInventory)

main()