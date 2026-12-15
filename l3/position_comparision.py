arr=[10, 20, 30, 40, 50, 60, 70]
target = 40
low = 0
high=len(arr)-1
count=0
while low<=high:
   mid=(low+high)//2
   if arr[mid]==target:
      count+=1
      break
   elif arr[mid]>target:
      high=mid-1
      count+=1
   elif arr[mid]<target:
      low=mid+1
      count+=1
if low>high:
   mid=-1
print("position",mid)  
print("comparisions",count) 
   
