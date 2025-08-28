class Animal:
    def move(self):
        pass  # abstract idea

class Dog(Animal):
    def move(self):
        print(" The dog runs on four legs")

class Bird(Animal):
    def move(self):
        print(" The bird flies in the sky")

class Fish(Animal):
    def move(self):
        print(" The fish swims in the water")

# Test polymorphism
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
