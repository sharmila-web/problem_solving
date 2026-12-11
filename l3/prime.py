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


# num = int(input())
# if num == 0 or num == 1:
#     print(num, "is not a prime number")
# elif num > 1:
#    for i in range(2,num):
#        if (num % i) == 0:
#            print(num,"is not a prime number")
#            break
#    else:
#        print(num,"is a prime number")
       
# else:
#    print(num,"is not a prime number")


# n = int(input())
# count=0
# for i in range(1,n+1):
#     if n%i ==0:
#         count = count + 1
# if count==2:
#     print("prime")
# else:
#     print("not prime")           



def prime(n):
    count=0
    for i in range(1,n+1):
        if n%i ==0:
            count = count + 1
    if count==2:
        print("prime")
    else:
        print("not prime")           
num = int(input())
prime(num)
    