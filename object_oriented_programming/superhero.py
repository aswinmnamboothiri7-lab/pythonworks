class Superhero:
    def __init__(self,name,superpower,universe):
        self.name=name
        self.superpower=superpower
        self.universe=universe
    def display_attrs(self):
            print(self.name,self.superpower,self.universe)
hero_instance1=Superhero("iron man","infinity stones","mcu")
hero_instance1.display_attrs()
hero_instance2=Superhero("hulk","green colour","mcu")
hero_instance2.display_attrs()
