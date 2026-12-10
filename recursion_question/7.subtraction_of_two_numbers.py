def subtraction(a,b):
    if b==0:
        return a
    else:
        return subtraction(a-1,b-1)

a=int(input("enter the fisrt number:="))
b=int(input("enter the second number:="))

result=subtraction(a,b)
print("subtration:=",result)