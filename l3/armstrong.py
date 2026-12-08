num = int(input("Enter a number: "))


n = num
digits = 0
while n > 0:
  digits=digits+1
  n=n//10

n = num
total = 0
while n > 0:
  total =total+(n % 10) ** digits
  n //= 10
if total == num:
  print("Armstrong")  
else:
  print("Not Armstrong")
