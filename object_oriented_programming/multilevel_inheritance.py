class Grandparents:
    def properties(self):
        print("grand parent properties")
class Parent(Grandparents):
    def house(self):
        print("parents house")
class Child(Parent):
    def social_media_accounts(self):
        print("child social media accounts")
child_instance=Child()
child_instance.social_media_accounts()
child_instance.properties()
child_instance.house()
