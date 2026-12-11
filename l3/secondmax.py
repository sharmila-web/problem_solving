arr=[10,50,20,40,90,60]
fir=arr[0]
sec=arr[0]
for i in range(0,len(arr)):
    if fir < arr[i]:
        sec = fir
        fir=arr[i]
    elif sec<arr[i] and fir!=arr[i]:
        sec=arr[i]   
print(sec)         
        























