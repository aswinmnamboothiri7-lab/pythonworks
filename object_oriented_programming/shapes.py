class Shapes:
    def __init__(self,name):
        self.name=name
class Square(Shapes):
        def __init__(self,name,edge):
            super().__init__(name)
            self.edge=edge
        def display_square(self):
            print(self.name,self.edge)
square_instance=Square("square",4)
square_instance.display_square()
