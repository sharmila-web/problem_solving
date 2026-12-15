a = [10,20,10,30,20,10]
for i in range(len(a)):
     count = 0
     aldready_checked = False

     for j in range(i):
          if a[i] == a[j]:
               aldready_checked = True

     if  aldready_checked==False:
          for j in range(len(a)):
               if a[i] == a[j]:
                    count = count + 1
          print(a[i], "-",count,"times")                    
          







