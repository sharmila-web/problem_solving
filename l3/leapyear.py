arr=[2000,1993,2024,2026]
for i in range(1,len(arr)):
  if i%400==0 or i%4==0 and i%100!=0:
    print(arr[i])
  else:
    print("Invalid")

    















