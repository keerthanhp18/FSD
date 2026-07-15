hashtable=[[]for i in range(3)]
print(hashtable)

def insert(hashtable, key, value):
    hashkey=hash(key)%len(hashtable)
    hashtable[hashkey].append((key,value))
for i in hashtable:
    key=int(input("Enter the key: "))
    value=input("Enter the value: ")
    insert(hashtable, key,  value)
    print(hashtable)

def search(hashtable, key):
    hashkey=hash(key)%len(hashtable)
    print(hashtable[hashkey])
key=int(input("Enter the key: "))
search(hashtable, key)