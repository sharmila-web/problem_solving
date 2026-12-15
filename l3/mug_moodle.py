# def calculate_mug(arr):
    
#     sum = 0 
#     for i in range(len(arr)):
#         res = 0
#         x = arr[i].split()
#         print(x)
#         if len(x)==0:
#             continue    
#         if x[0]=='M':
#             res = 500 * int(x[1])
#         elif x[0]=='J':
#             res = 3000 * int(x[1])
#         elif x[0]=='T':
#             res = 1500 * int(x[1])
#         elif x[0]=='P':
#             res== 10 * int(x[1])       
#         sum = sum + res        
#     return(sum)

# arr = ["M 3", "J 1", "T 2"]
# total = calculate_mug(arr)
# print(total)

# a = ["M 3","J 1","T 2"]
# sum = 0
# res = 0
# for i in range(len(a)):
#     x=a[i].split()
#     if x[0]==0:
#         continue
#     elif x[0]=='M':
#         res = 500*int(x[1])
#     elif x[0]=='J':
#             res = 3000*int(x[1])
#     elif x[0]=='T':
#             res = 1500*int(x[1])      
#     elif x[0]=='P':
#             res = 10*int(x[1]) 
#     sum = sum + res
# print(sum)            


##without split function
# a = ["M 3","J 1","T 2"]
# sum = 0
# res = 0
# for i in range(len(a)):
#     x=a[i]
    
#     if x[0]=='M':
#         res = 500*int(x[2:])
#     elif x[0]=='J':
#             res = 3000*int(x[2:])
#     elif x[0]=='T':
#             res = 1500*int(x[2:])      
#     elif x[0]=='P':
#             res = 10*int(x[2:]) 
#     sum = sum + res
# print(sum)            


##without split short method
a = ["M 3","J 1","T 2"]
sum = 0

for i in range(len(a)):
    b=a[i]
    x=b[0]
    quantity=int(b[2:])
    if x=='M':
        res = 500
    elif x=='J':
            res = 3000
    elif x=='T':
            res = 1500     
    elif x=='P':
            res = 10
    sum = sum + (res*quantity)
print(sum)            




