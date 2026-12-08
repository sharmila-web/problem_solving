
class Factory:
    def __init__(self, factory_name):
        self.factory_name = factory_name 

    def open_factory(self):
        print("The Factory is open now")

    def make_automobile(self):
        pass

    def close_factory(self):
        print("The Factory is closed now")



class BikeFactory(Factory):
    
    def __init__(self, name):
        super().__init__(factory_name=name)  

    def make_automobile(self):
        print("Our Factory name is", " We are making bikes")

    def display_factory_name(self):
        print("My Factory Name is", self.factory_name)



test = BikeFactory("Royal Enfield")

test.open_factory()
test.display_factory_name()
test.close_factory()