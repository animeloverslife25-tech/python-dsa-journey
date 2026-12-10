# def gcd(a, b):

#     if b == 0:
#         return a

#     else:
#         return gcd(b, a % b)


# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# result = gcd(num1, num2)

# print("GCD =", result)



     #or

def GCD(m,n):
    if m==n:
        res =m
    elif m>n:
        res=GCD(m-n,n)
    else:
        res=GCD(m,n-m)
    return res
print(GCD(5,25))
