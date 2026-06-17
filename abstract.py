from abc import ABC,abstractmethod
class Vehicle:
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Car is Starting")

obj = Car()
obj.start()

class Animal:
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Dog Barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")
D = Dog()
C = Cat()
D.sound()
C.sound()

class Shape:
    def draw(self):
        pass
class Circle(Shape):
    def draw(self):
        print("Drawing Circle")
class Rectangle(Shape):
    def draw(self):
        print("Drawing Rectangle")
C = Circle()
R = Rectangle()
C.draw()
R.draw()


class Bird:
    def fly(self):
        pass
class Sparrow(Bird):
    def fly(self):
        print("Sparrow flies low")
class Eagle(Bird):
    def fly(self):
        print("Eagle flies high")
S = Sparrow()
E = Eagle()
obj = [S,E]
for i in obj:
    i.fly()


class Employee:
    def work(self):
        pass
class Developer(Employee):
    def work(self):
        print("Developer writes code")
class Designer(Employee):
    def work(self):
        print("Designer creates UI designs")
Dev = Developer()
Des = Designer()
obj = [Dev,Des]
for i in obj:
    i.work()