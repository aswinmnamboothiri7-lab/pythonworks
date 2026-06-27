class Mother:
    def dance(self):
        print("dancing")
class Father:
    def coding(self):
        print("coding")
class Child(Mother,Father):
    def sleeping(self):
        print("sleeping")

child_instance=Child()
child_instance.sleeping()
child_instance.coding()
child_instance.dance()