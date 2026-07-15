import time
import sys
start=time.time()
def ins(l):
    for i in range(1,n):
        j=i
        while l[j-1]>=l[j] and j>0:
            l[j-1],l[j]=l[j],l[j-1]
            j=j-1
    return l
l=[2,4,1,5,3]
n=len(l)
print(ins(l))
end=time.time()
print("reqquired time in mili sec= ",end-start)
print("required size in bytes= ",sys.getsizeof(ins))