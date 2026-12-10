def search(lst, x):

    if len(lst) == 0:
        return False

    elif lst[0] == x:
        return True

    else:
        return search(lst[1:], x)


numbers = [10, 20, 30, 40, 50]

x = int(input("Enter element to search: "))

print(search(numbers, x))