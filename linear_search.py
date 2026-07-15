import time
import sys
Start=time.time()
def ls(list,key):
    for i in range(n):
        if list[i]==key:
            return i
    return -1
list=[1,2,3,4,5]
n=len(list)
key=int(input("Enter the search key: "))
r=ls(list,key)
if r==-1:
    print("Not Found")
else:
    print(key," Found at location ", r)
end=time.time()
print("Required time in mili sec= ", end-Start)
print("Required size in bytes= ", sys.getsizeof(ls))