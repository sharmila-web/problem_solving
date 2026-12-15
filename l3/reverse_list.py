# arr = [5,4,3,2,1]
# a=[]
# for i in range(len(arr)-1,0-1,-1):
#     a.append(arr[i])
# print(a)    



def reverse(arr):
    a=[]
    for i in range(len(arr)-1,0-1,-1):
      a.append(arr[i])
    return a 
arr=[5,4,3,2,1]
print(reverse(arr))   
