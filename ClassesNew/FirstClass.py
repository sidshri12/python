class Car:
    def __init__(self, brand, colour):
        self.Brand = brand
        self.Colour = colour


def main():
    Pbrand = input("What is the brand of your car?: ")
    Pcolour = input("What is the colour of your car?: ")

    newCar = Car(Pbrand, Pcolour)
    car2 = Car("Ferrari", "Red")

    print(newCar.Brand)
    print(newCar.Colour)
    print(car2.Brand)
    print(car2.Colour)

main()