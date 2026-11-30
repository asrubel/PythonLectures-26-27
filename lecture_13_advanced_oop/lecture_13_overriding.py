class ParentClass:
    def __init__(self, name):
        self.name = name
        print("Parent __init__ called")

    def do_something(self):
        print(f"Parent do_something called in {self.name}")


class ChildClass(ParentClass):
    def __init__(self, name):
        super().__init__(name)
        print("Child __init__ called")

    def do_something(self):
        print(f"Child do_something called in {self.name}")


parent = ParentClass('ParentClass')
child = ChildClass('ChildClass')

parent.do_something()
child.do_something()


class Car:
    def __init__(self, number):
        self.number = number

    def move(self):
        print(f"Car [{self.number}] is moving...")

    def carry(self, cargo):
        print(f"Car [{self.number}] is carrying {cargo}...")


class Tractor(Car):
    def carry(self, cargo):
        print(f"Tractor [{self.number}] is carrying {cargo}...")


class Ambulance(Car):
    def carry(self, cargo):
        super().carry(cargo)
        print("Siren is wheeling!!!!")


class Auto(Car):
    def __init__(self, number, driver):
        super().__init__(number)
        self.driver = driver

    def move(self):
        print(f"Auto [{self.driver}] is moving...")


tractor = Tractor('XA3456')
ambulance = Ambulance("XA4567")

tractor.move()
tractor.carry("10 tons of rubbish")

ambulance.move()
ambulance.carry("1 patient")

auto = Auto("XA7890", "Oleksandr")
auto.move()
auto.carry("1 passenger")
