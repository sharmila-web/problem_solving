# date="08122005"
# k=date[0:2]
# l=date[2:4]
# m=date[4:8]
# print("Date",k,"month",l,"year",m)
# --------------------------------------
# n="12345"
# d=n[-1:-6:-1]
# print(d)
# --------------------------------------
# n=input("n")

# l=int(n[0])+int(n[1])
# m=int(n[0])*int(n[1])
# k=l+m
# if k==int(n):
#     print("Great")
# else:
#     print(n)
# ==========================================

# a=int(input("a"))
# b=int(input("b"))
# c=int(input("c"))
# day=a
# sum=0
# for i in range(1,c+1,1):
#     sum=sum+day
#     day=day+b
# print(sum)    


# initialValue = int(input())
# dailyIncrease = int(input())
# days = int(input())
# total = 0
# inc = initialValue

# for i in range(1, days+1, 1):
#   total = total + inc
#   inc = inc + dailyIncrease

# print(total)
# ======================================
n = int(input())

if n == 0:
    print("0")
elif n == 1:
    print ("1")
else:
    t = 0
    n_2 = 0
    n_1 = 1
    print("1", end = " ")
    for i in range(2, n + 1):
      t = n_2 + n_1
      print(t, end =" ")
      n_2 = n_1
      n_1 = t