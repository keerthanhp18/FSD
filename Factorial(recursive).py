def fact(n):
    if n==1:
        return n
    else:
        return n*fact(n-1)
n=int(input("Entr the number: "))
print("Factorial of",n,"is= ",fact(n))