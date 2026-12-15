a=int(input("enter a"))
b=int(input("enter b"))
c=a*b
if a>b:
    lcm=b
else:
    lcm=a
for i in range(lcm,c+1):
    if i%a==0 and i%b==0:
        lcm=i
        break
print(lcm)        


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

a= int(input("n"))
b= int(input("n"))
t1,t2 = a,b
while b>0:
    r = a % b
    a = b
    b = r
gcd = a
lcm = (t1*t2)//gcd
print(gcd)
print(lcm)    


# def find_hcf(a,b):
#     while b > 0:
#         r = a % b 
#         a = b
#         b = r
#     return a
# a= int(input("n"))
# b= int(input("n"))
# t1 = a
# t2 = b
# hcf = find_hcf(a,b)
# lcm = (t1*t2)//hcf
# print(hcf)
# print(lcm)    












