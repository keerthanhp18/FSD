import time
import sys
S=time.time()
class stack:
    def __init__(self):
        self.item=[]
    def isempty(self):
        return self.item==[]
    def push(self,item):
        self.item.append(item)
    def pop(self):
        return self.item.pop()
    def peek(self):
        return self.item[-1]
    def size(self):
        return len(self.item)
s=stack()
print(s.isempty())
s.push(1)
s.push(2)
s.push(3)
print(s.size())
print(s.item)
print(s.pop())
print(s.item)
print(s.peek())
print(s.item)
E=time.time()
print("Time complexity: ",E-S)
print("Space Complexity: ",sys.getsizeof(stack))