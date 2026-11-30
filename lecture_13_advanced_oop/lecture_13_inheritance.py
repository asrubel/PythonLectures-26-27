class MyClass:
    ...


class AnotherClass(object):
    ...


print(dir(AnotherClass))


class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    ...

class Cat(Animal):
    ...


animal = Animal('Bobby')
cat = Cat('Fluffy')
dog = Dog('Rex')

print(type(animal))
print(type(cat))
print(type(dog))

print(isinstance(animal, Animal))
print(isinstance(cat, Animal))
print(isinstance(cat, Dog))
print(isinstance(dog, Dog))
print(isinstance(dog, object))

print(issubclass(Dog, Animal))
print(issubclass(Dog, object))
print(issubclass(Animal, Dog))
