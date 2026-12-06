from collections import Counter
from GenerateAList import generateList

shop = Counter(
    {
        "apple": 10,
        "banana" : 5,
        "orange" : 8
    }
)

sell = []
itemList = ["apple", "banana", "orange"]

def main():
    global shop
    
    generateList(sell, itemList, 25, 30)
    SellCounter = Counter(sell)
    print("Shop:", shop)
    print("Sell list:", SellCounter)
    shop -= SellCounter
    print("New shop:", shop)
    print()
    delivery = []
    generateList(delivery, itemList, 10, 20)
    deliveryCounter = Counter(delivery)
    print("Delivery:", deliveryCounter)
    shop = shop + deliveryCounter
    print("New shop:", shop)

    print("Stock amount:", shop.total())
    for item, value in shop.items(): print((item +"\n") * value)

main()
