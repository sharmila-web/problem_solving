n = [1,2,3,4,5]
m =int(input("enter number:"))
output=-1
for i in range(0,len(n),1):
    if(m==n[i]):
     output=[i]
     break
print(output)    


