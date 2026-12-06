class Animal:
    def __init__(self, name):
        self.Name = name

    def speak(self):
        return f"{self.Name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.Name} Woofs!"

class Cat(Animal):
    def speak(self):
        return f"{self.Name} Meows!"

class Puppy(Dog):
    def __init__(self, name, age=0):
        super().__init__(name) #calls upon the initialisation of dog, which is from animal. Sets the name.
        self.Age = age
    def speak(self):
        return f"{self.Name} Barks and is {self.Age} years old!"


def main():
    dog = Dog("doggy")
    cat = Cat("catty")
    puppy = Puppy("puuppii")
    print(dog.speak())
    print(puppy.speak())
    print(cat.speak())

main()