import re


class Microwave:
    def __init__(self, state=None):
        if state:
            self.state = state
        else:
            self.state = "0"

    def process_instruction(self, instruction: str) -> None:
        if "*" in instruction:
            self.multiply(int(instruction[1::]))
        elif "/" in instruction:
            self.divide(int(instruction[1::]))
        elif "->" in instruction:
            ops = instruction.split("->")
            self.replace(ops[0], ops[1])
        elif instruction == "oct":
            self.octal()
        elif instruction == "bksp":
            self.backspace()
        else:
            self.simple_push(instruction)

    def simple_push(self, instruction: str) -> None:
        if self.state == "0":
            self.state = instruction
        else:
            self.state += instruction

    def multiply(self, operand: int) -> None:
        numeric_state = int(self.state)
        numeric_state *= operand
        self.state = str(numeric_state)

    def divide(self, operand: int) -> None:
        numeric_state = int(self.state)
        numeric_state //= operand
        self.state = str(numeric_state)

    def replace(self, op_1: str, op_2: str) -> None:
        state_list = list(self.state)
        for i in range(len(state_list)):
            if state_list[i] == op_1:
                state_list[i] = op_2
        self.state = "".join(c for c in state_list)

    def octal(self) -> None:
        numeric_state = int(self.state)
        octal_state = oct(numeric_state)
        self.state = octal_state[2::]

    def backspace(self) -> None:
        state_list = list(self.state)
        state_list.pop()
        if len(state_list) == 0:
            self.state = "0"
        else:
            self.state = "".join(c for c in state_list)

buttons = []
with open("input0.txt", "r") as file:
    for line in file:
        buttons = re.findall(r"\[(.*?)\]", line.strip())
print(buttons)


cache = {}

def dfs(mw: Microwave, presses: int) -> set[int]:
    # Base Case 1: presses >= 3
    if presses == 3:
        return set([int(mw.state)])
    # Base Case 2: Return cached solution
    if (mw.state, presses) in cache:
        print(f"Cache hit on {(mw.state, presses)}: {cache[(mw.state, presses)]}")
        return cache[(mw.state, presses)]

    # Recursively try combinations of buttons, caching as it goes along
    # Decision 1: No more presses
    numeric_state = int(mw.state)
    numbers = set()
    if presses <= 2:
        for b in buttons:
            new_mw = Microwave(mw.state)
            new_mw.process_instruction(b)
            numbers.update(dfs(new_mw, presses + 1))
    numbers.add(numeric_state)
    cache[(mw.state, presses)] = numbers
    return cache[(mw.state, presses)]

possible_nums = dfs(Microwave(), 0)
print(possible_nums)
print(sum(possible_nums))