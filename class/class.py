'''
Next Problem on Python Classes:

Create a class called Thermostat to control room temperature.
1. Attributes in __init__:
room_name (string, e.g., "Living Room")
temperature (integer, e.g., default 24)
2. Methods to write:

increase_temp(): Adds 1 to temperature and prints the new temperature.
decrease_temp(): Subtracts 1 from temperature and prints the new temperature.
show_temp(): Prints: "Living Room temperature is currently 24°C".
'''
class Thermostat:
    def __init__(self,a,b):
      self.room_name=a
      self.temperature=b

    def increase_temp(self):
       print(self.temperature+1)
    
    def decrease_temp(self):
       print(self.temperature-1)

    def show_temp(self):
       print("living room temperature is 24")   
total=Thermostat("livng room",14)
total.increase_temp()
total.decrease_temp()