# Filter Elements Within a Range: 
# Given an array of integers and two numbers a and b, 
# print all elements that lie between a and b, inclusive.

a= int(input("a"))
b= int(input("b"))
z=[1,2,3,4,5,6,7,8]
for i in range(len(z)):
    if z[i]>=a and z[i]<=b:
        print(z[i])