class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def insert(self,data):
        newnode=node(data)
        newnode.next=self.head
        self.head=newnode
    def remove(self):
        if(self.head==None):
            return
        self.head=self.head.next
    def display(self):
        current=self.head
        while current:
            print(current.data)
            current=current.next
s=SLL()
s.insert(1)
s.insert(2)
s.insert(3)
s.display()
s.remove()
s.display()
