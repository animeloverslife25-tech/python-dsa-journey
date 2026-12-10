def power(a,b):
    if b==0:
        return 1
    else:
        return a* power(a,b-1)
a=int(input("enter the number:="))
b=int(input("enter the power:="))

result=power(a,b)
result=print("a^b=",result)