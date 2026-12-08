'''
Create a class called Student to store exam marks.
1. Attributes in __init__:
name (string)
mark1 (integer)
mark2 (integer)
2. Methods to write:

calculate_total(): Returns or prints the sum of mark1 + mark2.
calculate_average(): Divides the total by 2 and prints the average mark.
'''

class Student:
    def __init__(self,a,b,c):
       self.name=a
       self.mark1=b
       self.mark2=c

    def  calculate_total(self):
       add = self.mark1 + self.mark2  
       print(add)

    def  calculate_average(self):
       average = (self.mark1 + self.mark2) / 2
       print(average)   

total=Student("sharmi",90,80)
total.calculate_total()
total.calculate_average()        