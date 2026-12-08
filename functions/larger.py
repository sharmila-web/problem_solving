def find_larger(num1,num2):
    if num1>num2:
     return num1
    elif num1<num2:
      return num2
    elif num1==num2:
       return "both are equal"
    else:
       return "invalid"
print(find_larger(2,3))