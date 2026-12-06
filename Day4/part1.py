
from itertools import permutations
barcodes = []
with open("input0.txt", "r") as file:
    for line in file:
        barcodes.append(line.strip())

class Node:
    def __init__(self, val: str):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self, sequence: list[str]):
        self.head = Node(sequence[0])
        cur = self.head
        for i in range(1, len(sequence)):
            cur.next = Node(sequence[i])
            cur = cur.next
        cur.next = self.head

instructions = 0 
for barcode in barcodes:
    char_map = {}
    for i in range(len(barcode)):
        char_map[barcode[i]] = char_map.get(barcode[i], 0) + 1
    # Trivial Case 1 - one character
    if len(char_map.keys()) == 1:
        instructions += 1
    # Trivial Case 2 - all ? and one other character 
    elif "?" in char_map and len(char_map.keys()) == 2:
        instructions += 1

    else:
        # Step 1 - Get anchor code
        anchor = barcode.replace("?", "")
        print(f"\"{barcode}\" -> \"{anchor}\"")

        # Step 2 - Build instructions from each key
        explicit_codes = list(anchor)
        possibilities = ["".join(p) for p in permutations(explicit_codes)]

        # Step 3 - Try and print the barcode by setting the head of the linked list
        for poss in possibilities:
            valid = True
            cur_ll = LinkedList(poss)
            cur = cur_ll.head
            for i in range(len(barcode)):
                if barcode[i] != "?":
                    if cur.val != barcode[i]:
                        valid = False
                        break
                cur = cur.next
            if valid:
                print(f"Instruction found: {str(poss)} for {barcode}")
                instructions += len(poss)
                break
print(instructions)