def palindrome(n):
  temp=n
  rev=0
  while n>0:
    d=n%10
    rev=rev*10+d
    n=n//10
  if temp==rev:
    return "palindrome"
  else:
    return "not palindrome"

## palindrome in integer 
n=input("n")
if n==n[::-1]:
    print("palindrome")
else:
    print("not palindrome")  

## palindrome in string
def palindrome(n):
    if n==n[::-1]:
      return "palindrome"
    else:
      return "not palindrome"
print(palindrome("mam"))      



    # z='abba'
# b=''
# for i in range(len(z)-1,-1,-1):
#    a= z[i]
#    b=b+a 
# if z==b:
#    print("palindrome")
# else:
#    print("not a palindrome")       

def palindrome(z):
    b = ''      
    for i in range(len(z)-1,-1,-1):
        a= z[i]
        b=b+a 
    if z==b:
        print("palindrome")
    else:
        print("not a palindrome")     
name = 'abba'
palindrome(name)  



palindrome = input("")
rev = ""
for i in range(len(palindrome)-1,-1,-1):
    rev = rev+palindrome[i]
if rev == palindrome:
    print("its a palindrome")
else:
    print("not a palindrome")  