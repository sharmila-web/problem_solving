

n=int(input("enter n"))
count=0
for i in range(1,n+1,+1):
  if n%3==0 or n%5==0:
   count=count+1
print(count)