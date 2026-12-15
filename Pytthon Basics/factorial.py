n = int(input("enter number: "))
fact = 1
if n==1 or n==0:
    fact = 1
else:
    for _ in range(n):
        fact=fact*n
        n=n-1
print("factorial: ",fact)
