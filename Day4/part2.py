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


def check_instruction(instruction: str, barcode: str) -> bool:
    l_l = LinkedList(instruction)
    cur = l_l.head
    for i in range(len(barcode)):
        if barcode[i] != "?":
            if cur.val != barcode[i]:
                return False
        cur = cur.next
    print(f"Instruction found: {str(instruction)} for {barcode} - {len(instruction)}")
    return True


def find_instruction_for_barcode(barcode: str) -> int:
    char_map = {}
    for code in barcode:
        char_map[code] = char_map.get(code, 0) + 1
    islands_raw = set([part for part in barcode.split("?") if part])
    islands = set()
    max_repeating_substr_map = {}  # {char: repetitions}
    # Need to remove one character-repeating substrings
    for island in islands_raw:
        if len(set(island)) == 1:
            max_repeating_substr_map[island[0]] = max(max_repeating_substr_map.get(island[0], 0), len(island))
        else:
            islands.add(island)
    for k, v in max_repeating_substr_map.items():
        islands.add(k * v)
    print(islands)
    # print(char_map)
    LOWER_BOUND = len(char_map.keys()) - 1  # Not counting '?'
    UPPER_BOUND = len(barcode)
    return UPPER_BOUND


barcode = ""
with open("input0.txt", "r") as file:
    for line in file:
        barcode += line.strip()

print(find_instruction_for_barcode(barcode))
