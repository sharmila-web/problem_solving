# a=int(input("enter a"))
# b=int(input("enter b"))
# c=a*b
# if a>b:
#     lcm=b
# else:
#     lcm=a
# for i in range(lcm,c+1):
#     if i%a==0 and i%b==0:
#         lcm=i
#         break
# print(lcm)        


# def lcm(a,b):
#     c=a*b
#     if a>b:
#         lcm=b
#     else:
#         lcm=a
#     for i in range(lcm,c+1):
#         if i%a==0 and i%b==0:
#             lcm=i 
#             break           
#     return lcm
# print(lcm(8,6))    


a=int(input("a"))
b=int(input("b"))
i=1
while True:
    if i%a==0 and i%b==0:
        print(i)
        break
    i=i+1    














