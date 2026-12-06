def cart_total(*prices, discount = 0):
    #assume prices = some list, e.g 10, 20, 30
    sumOfPrices = sum(prices)
    return((sumOfPrices) - (sumOfPrices*discount/100))

def ValidateIntegerInput(msg, errorMsg = "Please enter a valid integer!"):
    while True:
        try:
            integer = int(input(msg))
            return integer
        except ValueError:
            print(errorMsg)

def main():
    AmountOfItems = ValidateIntegerInput("How many items do you want? ")
    Discount = ValidateIntegerInput("What is the discount? ")
    shoppingList = []

    for i in range(AmountOfItems):
        price = ValidateIntegerInput(
            f"What is the price of this item? ({i + 1} of {AmountOfItems}) "
        )
        shoppingList.append(price)

    print(f"Total price to pay, with a {Discount}% discount, is: ${cart_total(*shoppingList, discount=Discount)}")

main()