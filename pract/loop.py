# n=55832
# count=0
# while n>0: 
#  count=count+1
#  n//=10
# print(count) 
# ===================================

# numbers=[12,-5,8,0,15,-3,7,20] 
# count=0
# sum=0
# for num in numbers:
#     if num>0:
#        count=count+1
#        sum=sum+num
# print(count)    
# print(sum)    
# ===================================
# n=int(input("n"))
# sum=0
# count=0
# for i in range(0,n+1,2):
#   sum=sum+i
# for i in range(1,n+1,2):
#     count=count+1   
     
# print(sum)   
# print(count) 
# ======================================
start=5
count=0

for i in range(5,50):
    start=start+3
    if start%10==0:
        count=count+1
print(start)        
print(count)