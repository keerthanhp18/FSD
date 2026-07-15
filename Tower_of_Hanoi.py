def TOH(n,s,d,a):
    if n==1:
        print("Move disk 1 from source",s,"To destination",d)
        return
    TOH(n-1,s,a,d)
    print("Move disk",n,"From source",s,"To destination",d)
    TOH(n-1,a,d,s)
n=int(input("Enter the number: "))
TOH(n,'s','d','a')