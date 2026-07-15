import time
import sys
start=time.time()
def ss(l):
    for i in range(n):
        min=i
        for j in range(i+1,n):
            if l[j]<=l[min]:
                min=j
        l[i],l[min]=l[min],l[i]
    return l
l=[3,5,4,2,1]
n=len(l)
print(ss(l))
end=time.time()
print("required time in mili sec= ",end-start)
print("required size in bytes= ",sys.getsizeof(ss))
            
