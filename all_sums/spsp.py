cp =  int(input("enter cost price:"))
sp =  int(input("enter Selling price:"))

if sp > cp:
  print("profit")
if sp < cp:
  print("loss")  
elif sp == cp:
  print("No profit or Loss")  
else:
  print("invalid")