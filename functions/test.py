def check_number(i):
    if n%3==0:
       return True
    return False   
    


def find_first():
    for i in range(a,b+1):
        if i % 2 != 0:
            continue

        if check_number:
            print("Found:", i)
            break
        else:
            continue


a = int(input())
b = int(input())
result = find_first
find_first