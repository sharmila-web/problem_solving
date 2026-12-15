# nums = [10,20,30,40,50]
# target = 30
# low = 0
# high = len(nums)-1
# while low<=high:
#   mid = (low+high)//2
#   if nums[mid]==target:
#     print(mid)
#     break
#   elif nums[mid] <target:
#    low = mid +1
#   else:
#     high = mid-1
# if  low> high:    
#   print("-1")

 ##descending   
nums = [50,40,30,20,10]
target = 30
low = len(nums)-1
high = 0
while low>=high:
  mid = (low+high)//2
  if nums[mid]==target:
    print(mid)
    break
  elif nums[mid] > target:
   low = mid +1
  elif nums[mid] < target:
    high = mid-1

if  low< high:
    print("-1")















# def search(nums,target):
         
#   target = 30
#   low = 0
#   high = len(nums)-1
#   while low<=high:
#     mid = (low+high)//2
#     if nums[mid] == target:
#        return mid
#     elif nums[mid] < target:
#        low = mid +1
       
#     else:
#        high = mid-1
   #  if  low< high:   
#      return -1
# nums = [10,20,30,40,50]
# print(search(nums,30))