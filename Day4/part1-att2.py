import itertools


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


def check_instruction(instruction, barcode):
    l_l = LinkedList(instruction)
    cur = l_l.head
    for i in range(len(barcode)):
        if barcode[i] != "?":
            if cur.val != barcode[i]:
                return False
        cur = cur.next
    print(f"Instruction found: {str(instruction)} for {barcode} - {len(instruction)}")
    return True


def find_instruction_for_barcode(barcode, char_map):
    base = ""  # Base for permutation
    for k in char_map.keys():
        if k != "?":
            base += k
    # print(base)
    explicit_codes = set(base)
    # print(explicit_codes)
    LOWER_BOUND = len(char_map.keys()) - (1 if "?" in char_map else 0)
    UPPER_BOUND = len(barcode)
    for b in range(LOWER_BOUND, UPPER_BOUND):
        if b == LOWER_BOUND:
            candidates = ["".join(p) for p in itertools.permutations(base)]
        else:
            candidates = [
                "".join(p)
                for p in itertools.product(base, repeat=b)
                if set(p) == explicit_codes
            ]
        for can in candidates:
            if check_instruction(can, barcode):
                return b
    return UPPER_BOUND


barcodes = []
with open("input.txt", "r") as file:
    for line in file:
        barcodes.append(line.strip())

instructions = 0
for barcode in barcodes:
    char_map = {}
    for i in range(len(barcode)):
        char_map[barcode[i]] = char_map.get(barcode[i], 0) + 1
    # Trivial Case 1 - one character
    if len(char_map.keys()) == 1:
        for t in char_map.keys():
            if char_map[t] == "?":
                debug = "r"
            else:
                debug = t
        print(
            f"Instruction found: {debug} for {barcode} - 1"
        )
        instructions += 1
    # Trivial Case 2 - all ? and one other character
    elif "?" in char_map and len(char_map.keys()) == 2:
        for t in char_map.keys():
            if t != "?":
                debug = t
        print(f"Instruction found: {debug} for {barcode} - 1")
        instructions += 1
    else:
        instructions += find_instruction_for_barcode(barcode, char_map)
print(instructions)