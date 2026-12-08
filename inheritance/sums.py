class Factory:
    def __init__(self):
        pass
    def open_factory(self):
        print("the factory is open now")
    def make_automobile(self):
        print("we are making automobile")
    def close_factory(self):
        print("the factory is closed now")            

class BikeFactory(Factory):
    def __init__(self,name):
        self.name=name
        pass
    def make_bikes(self):
        print("our factory name is",self.name,"we are making bikes")

test=BikeFactory("Royal enfield")
test.open_factory()
test.make_bikes()
test.make_automobile()
test.close_factory()


class CarFactory(Factory):
    def __init__(self, name):
        self.name = name
    def make_cars(self):
        print("our factory name is", self.name, "we are making cars")


print("________________________________________")
suzuki = CarFactory("suzuki")

suzuki.open_factory()
suzuki.make_cars()
suzuki.close_factory()


class TruckFactory(Factory):
    def __init__(self, name):
        self.name = name
    def make_trucks(self):
        print("our factory name is", self.name, "we are making trucks")


print("________________________________________")
volvo = TruckFactory("volvo")

volvo.open_factory()
volvo.make_trucks()
volvo.close_factory()




























