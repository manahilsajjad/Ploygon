from abc import ABC
import math


class Shape(ABC):

    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        self.__length = length      # 
        self.__width = width

    def area(self):                 # 
        return self.__length * self.__width


class Triangle(Shape):

    def __init__(self, base, height):
        self.__base = base
        self.__height = height

    def area(self):
        return 0.5 * self.__base * self.__height


class Circle(Shape):

    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return math.pi * self.__radius ** 2


print("1. Rectangle")
print("2. Triangle")
print("3. Circle")

choice = input("Choose a shape b: ")

if choice == "1":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    shape = Rectangle(length, width)
    print("Area =", shape.area())

elif choice == "2":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))

    shape = Triangle(base, height)
    print("Area =", shape.area())

elif choice == "3":
    radius = float(input("Enter radius: "))

    shape = Circle(radius)
    print("Area =", round(shape.area(), 2))

else:
    print("Invalid choice")