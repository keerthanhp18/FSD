import time
import sys
s1=time.time()
def bs(l,k,s,e):
    if e>s:
        m=(s+e)//2
        if l[m]==k:
            return m
        elif k<l[m]:
            return bs(l,k,s,m-1)
        else:
            return bs(l,k,m+1,e)
    else:
        return -1
l=[1,2,3,4,5]
k=int(input("Enter the search key: "))
r=bs(l,k,0,len(l)-1)
if r==-1:
    print("Not found")
else:
    print(k," Found at location ",r)
e1=time.time()
print("Required time in sec: ",e1-s1)
print("Required space in bytes: ",sys.getsizeof(list))