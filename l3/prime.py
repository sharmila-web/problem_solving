# n=int(input('enter a number'))
# count=0
# if n==0 and n==1:
#     print("not prime")
# else:
#     for i in range(1,n+1):
#         if n%i==0:
#             count=count+1   
#     if count>2:
#         print("not prime")
#     else:
#         print("prime")    


def prime(n):
     count=0
     if n==0 and n==1:
       return "not prime"
     else:
       for i in range(1,n+1):
         if n%i==0:
            count=count+1   
     if count>2:
        return "not prime"
     else:
        return "prime"
print(prime(4))
