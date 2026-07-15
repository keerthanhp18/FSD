import time
import sys
st=time.time()
class stack:
    def __init__(self):
        self.student=[]
    def isempty(self):
        return self.student==[]
    def push(self,id,name,reg):
        self.student.append([id,name,reg])
    def pop(self):
        return self.student.pop()
    def peek(self):
        return self.student[-1]
    def size(self):
        return len(self.student)
s=stack()
print(s.isempty())
s.push(1, "Keerthan", "324CS24020")
s.push(2, "Kishor", "324CS24021")
print(s.student)
print(s.size())
print(s.peek())
print(s.pop())
end=time.time()
print("Time complexity= ",end-st)
print("Space complexity= ",sys.getsizeof(stack))
