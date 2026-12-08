# arr=[2,3,4,5,6]
# for i in range(0,len(arr)):
#     if arr[i]%2==0:
#         print("even")
#     else:
#         print("no even")   

##if I give input 5 and out put is 55555 4444 333 22 1
# n=int(input("enter n"))
# for i in range(n,0,-1):
#     for j in range(i):
#         print(i,end="" )
#     print(end=" ")    

##list reverse
# arr=[1,2,3,4,5]
# for i in range((len(arr)-1),0-1,-1):
#     print(arr[i])

n=["sharmi","arun","bala","chitra"]
s=[80000,23000,20000,12000]
max_s=s[0]
min_s=s[0]

max_n=n[0]
max_n=n[0]

total=0
count=0
index=0

for i in s:
    if s >= max_s:
       max_s=s
       max_n=n[index]
    if s<max_s:
        max_s=s
        max_n=n[index]
    total=total+s
    count=count+1
    index=index+1
average=total/count
print("max salary",max_s)   
print("max salary name",max_n)
print("min sal ",min_s)
print("min sal name".min_n)
print("avg salary",average)        