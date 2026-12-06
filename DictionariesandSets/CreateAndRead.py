car = {
    "brand" : "Lamborghini",
    "year" : 2027,
    "color" : "black"
}

def main():
    print(car["brand"])
    car["color"] = "red"
    car["owner"] = "sid"
    print(car)

main()