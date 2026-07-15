class queue:
    def __init__(self):
        self.queue=[]
    def isempty(self):
        return self.queue==[]
    def enqueue(self,item):
        self.queue.append(item)
    def dequeue(self):
        return self.queue.pop(0)
    def size(self):
        return len(self.queue)
q=queue()
print(q.isempty())
q.enqueue(1)
q.enqueue(2)
print(q.queue)
print(q.size())
print(q.dequeue())
print(q.queue)