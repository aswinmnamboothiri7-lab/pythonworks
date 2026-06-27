class Parent:
    def bike(self):
        print("passion pro")
    def car(self):
        print("swift")
class Child(Parent):
    def car(self):
        print("thar")
    def bike(self):
        print("guerilla")
Child_instance=Child()
Child_instance.bike()
Child_instance.car()