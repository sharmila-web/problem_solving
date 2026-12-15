# n=int(input("n"))
# a=[12,13,14,15,16]
# for i in range(0,len(a)):
#     if a[i]==n:
#         print(a[i])

# def linearsearch(arr,target):
#     for i in range(0,len(a)):
#       if a[i]==target:
#         print(a[i])
# a=[12,13,14,15,16]
# linearsearch(a,13)


arr = [1,2,3,4,5]
res=-1
t = int(input("enter a target"))
for i in range(0,len(arr)):
    if t==arr[i]:
        res=arr[i]
        print(res)        
        break
   
print(res)






