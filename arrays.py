import time
import sys
Start=time.time()
stu=[]
print(stu==[])
stu=[1,"Keerthan","324CS24020"]
print(stu)
stu.append([2,"Kishor","324CS24021"])
print(len(stu))
print(stu[-1])
print(stu.pop())
end=time.time()
print("Required time in mili sec= ", end-Start)
print("Required size in bytes= ", sys.getsizeof(stu))