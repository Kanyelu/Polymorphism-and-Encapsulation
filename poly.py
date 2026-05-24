class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("Woof!")

class Cow:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("Moo!")

class Monkey:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("OOO A A!")

d = Dog("Albert",5)
c = Cow("Reuben",7)
m = Monkey("Jaya", 3)
d.make_sound()
c.make_sound()
m.make_sound()

