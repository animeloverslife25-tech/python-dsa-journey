def product(a,b):
    if b==0:
        return 0
    else:
        return a+product(a,b-1)

a=int(input("enter the first number:="))
b=int(input("enter the second number:="))

result=product(a,b)
print("product=",result)