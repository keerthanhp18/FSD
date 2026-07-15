import time
import sys
s=time.time()
def qs(l):
    if len(l)<=1:
        return l
    else:
        p=l[0]
        li=[x for x in l[::1] if x<p]
        r=[x for x in l[1::] if x>p]
        return qs(li)+[p]+qs(r)
l=[3,2,1,4,5]
print(qs(l))
e=time.time()
print("required timein mili sec= ", e-s)
print("required size in bytes= ", sys.getsizeof(qs))