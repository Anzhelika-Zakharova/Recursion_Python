def factorial(a):
    if a == 0:
        return 0
    elif a == 1:
        return 1
    
    return a * factorial(a - 1)

# print(factorial(3))


def fibonachi(a):
    if a == 1 or a == 0:
        return a
    return fibonachi(a-1) + fibonachi(a-2)


# print(fibonachi(10))

def sum(a):
    if a == 0:
        return a
    return a + sum(a-1)

# print(sum(3))

def finding(array,target, index=0):
    if index == len(array):
        return ("Элемент не найден")
    elif array[index] == target:
        return index
    
    return finding(array, target, index + 1)

arr = [1,4,13,15,11,22,44]
num = 11
# print(finding(arr,num))

def palindrom(str):
    if len(str) <= 1:
        return True
    if str[0] == str[-1]:
        return palindrom(str[1:-1])
    else:
        return False
    
print(palindrom("доход"))


