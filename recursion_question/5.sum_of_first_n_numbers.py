def sum(n):
    if n==0:
        return 0
    else:
        return n + sum(n-1)

num=int(input("enter the number "))
result=sum(num)
print("sum=",result)