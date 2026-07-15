import time
import sys
start=time.time()
def bs(l):
    for i in range(n):
        for j in range(n-1):
            if l[j]>=l[j+1]:
                l[j],l[j+1]=l[j+1],l[j]
    return l
l=[3,2,1,4,6,5]
n=len(l)
print(bs(l))
end=time.time()
print("Required time in mili sec= ",end-start)
print("Required size in bytes= ",sys.getsizeof(bs))