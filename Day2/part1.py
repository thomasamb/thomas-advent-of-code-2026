class Node:
    def __init__(self, val: str):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = Node("r")
        self.head.next = Node("o")
        self.head.next.next = Node("y")
        self.head.next.next.next = Node("g")
        self.head.next.next.next.next = Node("b")
        self.head.next.next.next.next.next = Node("v")
        self.head.next.next.next.next.next.next = self.head



with open("input.txt", "r") as file:
    for line in file:
        data = line.strip()

l_l = LinkedList()
steps = 0
cur = l_l.head
for com in data:
    steps += 1
    cur = cur.next
    while cur.val != com:
        steps += 1
        cur = cur.next
print(steps)