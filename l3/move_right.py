arr = [0,1,2,0,3,0]
a=[]
for i in range(0,len(arr)):
    if arr[i]>0:
        a.append(arr[i])
for i in range(0,len(arr)):        
    if arr[i]==0:
        a.append(arr[i])        
print(a)





















