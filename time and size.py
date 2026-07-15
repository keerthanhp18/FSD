#compute space and time complaxity.
import time
import sys
st=time.time( )
class stack:
    def __init__(self):
        self.student=[]
    def isempty(self):
        return self.student==[]
    def push(self,id,name,reg):
        self.student.append([id,name,reg])
    def pop(self):
        return self.student.pop()
    def size(self):
        return len(self.student)
    def peek(self):
        return self.student[-1]
s=stack()
print(s.isempty())
s.push(1,"keerthan","324cs24020")
s.push(2,"Kishor","324cs24021")
print(s.pop())
print(s.student)
print(s.peek())
print(s.student)
print(s.size())
e=time.time()
print("time complexity= ",e-st)
print("Space complexity= ",sys.getsizeof(stack))