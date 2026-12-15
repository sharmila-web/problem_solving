
def book_shelf(books,newBook):
    if len(books) == 0:
        result=-1

    else:
        result=0
        for i in range(1,len(books),1):
            if newBook <= books[i -1] and newBook >= books[i]:
                result = i +1
    print(result)
book_shelf([],55)


# ---------------------------------------------
books = [98, 75, 60, 50, 40, 25]
new_book = 55

position = -1

###25 < 55 < 98
# ### 1	75	75 < 55	False
### 2	60	60 < 55	False
### 3	50	50 < 55	True  
if len(books) >= 2 and books[-1] < new_book < books[0]:
  for i in range(1, len(books)):
    if books[i] < new_book:
      position = i + 1
      break

print(position)

###--------------------------------------------------------------------------------------------------

def insert(books,new_book):
  
  position = -1

# Check if insertion between the first and last book is possible ##- books[-1] → Last element = 25
### - new_book → 55
### - books[0] → First element = 98 
###25 < 55 < 98          i	books[i]	Check	Result
### 1	75	75 < 55	False
### 2	60	60 < 55	False
### 3	50	50 < 55	True
  if len(books) >= 2 and books[-1] < new_book < books[0]:
    for i in range(1, len(books)):
      if books[i] < new_book:
       position = i + 1
       break

  return position
books = [98, 75, 60, 50, 40, 25]
new_book = 55
print(insert(books,new_book))






