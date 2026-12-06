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

com_map = {}  # {waypoint: count}
for com in data:
    com_map[com] = com_map.get(com, 0) + 1

print(com_map)
optimal_instructions = f"{'r'*com_map.get("r", 0)}{'v'*com_map.get("v", 0)}{'b'*com_map.get("b", 0)}{'g'*com_map.get("g", 0)}{'y'*com_map.get("y", 0)}{'o'*com_map.get("o", 0)}"
print(optimal_instructions)

l_l = LinkedList()
steps = 0
cur = l_l.head
for com in optimal_instructions:
    steps += 1
    cur = cur.next
    while cur.val != com:
        steps += 1
        cur = cur.next
print(steps)
