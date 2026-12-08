n=int(input("n"))
p=0
k=0
if n<=100:
  p=n*2
elif n>100 and n<=200:
  k=100*2
  p=((n-100)*3)+k
elif n>200:
  k=(100*2)+(100*3)
  p=((n-200)*5)+k
print(p)  




distance = int(input())

if distance <= 5:
    fare = 50
elif distance <= 15:
    fare = 50 + (distance - 5) * 10
elif distance <= 30:
    fare = 50+(10*10)+(distance-15)*12
else:
    fare = 50+(10*10)+(15*12)+(distance-30)*15

print(fare)



t = input()
km = int(input())

if t == 'P':
    c = km * 30
elif t == 'L':
    c = km * 20
elif t == 'O':
    c = km * 15

c = c + (c * 10 / 100)

print(int(c))


n=int(input("n"))
m=1
while n>0:
  d=n%10
  n=n//10
  print(m)  


n=int(input("n"))

while n>0:
  d=n%10
  print(d,end=" ")
  n=n//10


n=int(input("n"))
rev=0
temp=n
while n>0:
  d=n%10
  rev=rev*10+d
  n=n//10
print(rev)
if temp==rev:
  print("palindrome")
else:
  print('not palindrome')12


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

n = int(input("enter your num:"))
a =0
b =1
if n == 0 or n == 1:
  print("fibnacci")
else:
  c=a+b
  while c < n:
    a=b
    b=c
    c=a+b
  if c == n :
    print("fibnacci")
  else:
    print("not fibonacci")


n=int(input("n:"))
a=0
b=1
c=0
for i in range(1,n+1):
  print(a,c,a,b)
  c=a+b
  a=b
  b=c

n=int(input("n:"))
a=0
b=1
c=0
for i in range(1,n+1):
  c=a+b
  a=b
  b=c
  
for i in range(1,n+1):
  
  c=b-a

  print(c)
  b=a
  a=c 
  
u = int(input())
r=0
k=0
s=0
if u<=100:
    r=u*8
elif u>=101 and u<=300:
    k=(u-100)*12
    r=100*8+k
elif u>300:
    k=(100*8)+(200*12)
    s=(u-300)*15
    r=k+s
    
print(r)    
