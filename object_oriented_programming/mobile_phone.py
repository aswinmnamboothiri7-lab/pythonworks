class Mobile_phone:
    brand:str
    colour:str
    model:str
    price:int
    def __init__(self,brand,colour,model,price):
        self.brand = brand
        self.colour=colour
        self.model=model
        self.price=price
    def display_attributes(self):
        print(self.brand,self.colour,self.model,self.price)
iphone=Mobile_phone("apple","green","iphone12",43000)

iphone.display_attributes()