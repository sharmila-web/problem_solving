# a="python is hard"
# b=" "
# ls=[]
# for i in range(len(a)):
#     if(a[i]!=" "):
#         b=b+a[i]
#     else:
#         ls.append(b)
#         b=" "
# if(b!=" "):
#     ls.append(b)
# empty=" "
# for i in range(len(ls)-1,-1,-1):
#      empty=empty+ls[i]+" "
# print(empty)             

# a = "python is hard"
# result = ""
# word = ""



# for i in range(len(a)):
#     if a[i] != " ":
#         word = word + a[i]
#     else:
#         result = word + " " + result
#         word = ""

# result = word + " " + result
# print(result)

# text="python is easy"
# result="" 
# word=""
# for char in text:
#     if char!=" ":
#         word=word+char
#     else:
#         result=" "+word+result
#         word=""
# result=word+result
# print(result)

##change list to string 
##like join method but not used join
arr=["this","is","python"]
res=""
for i in range(len(arr)-1,-1,-1):
    res=res+arr[i]+" "
print(res)  







 






