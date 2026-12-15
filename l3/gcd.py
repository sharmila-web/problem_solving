# ##for 2 numbers
# a=int(input("a"))
# b=int(input("b"))
# num=0
# gcd=0
# if a<b:
#     num=a
# elif a>b:
#     num=b
# for i in range(1,num+1):
#     if a%i==0 and b%i==0:
#         gcd=i
# print(gcd)

# ##for 3 numbers
# a=int(input("a"))
# b=int(input("b"))
# c=int(input("c"))
# num=0
# gcd=0
# if a<b and a<c:
#     num=a
# elif b<c  and b<c:
#     num=c
# else:
#     num=c
# for i in range(1,num+1):
#     if a%i==0 and b%i==0 and c%i==0:
#         gcd=i
# print(gcd)


# def gcd(a,b,c):
#     num=0
#     gcd=0
#     if a<b and a<c:
#       num =a
#     elif b<c  and b<c:
#       num=c
#     else:
#       num=c
#     for i in range(1,num+1):
#       if a%i==0 and b%i==0 and c%i==0:
#         gcd=i
#     return gcd     
# print(gcd(15,25,30))


def  gcd_sum(a,b):
    num=0
    gcd=0
    if a<b:
     num=a
    elif b<a:
      num=b
    
    for i in range(1,num+1):
      if a%i==0 and b%i==0:
        gcd=i
    return gcd
    
print(gcd_sum(12,18))







