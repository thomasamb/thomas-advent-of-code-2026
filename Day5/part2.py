import re


class Microwave:
    def __init__(self, state=None):
        if state:
            self.state = state
        else:
            self.state = "0"

    def check_overflow(self, new_state: str) -> bool:
        return len(new_state) > 4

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
            new_state = instruction
        else:
            new_state = self.state + instruction
        if not self.check_overflow(new_state):
            self.state = new_state

    def multiply(self, operand: int) -> None:
        numeric_state = int(self.state)
        numeric_state *= operand
        new_state = str(numeric_state)
        if not self.check_overflow(new_state):
            self.state = new_state

    def divide(self, operand: int) -> None:
        numeric_state = int(self.state)
        numeric_state //= operand
        new_state = str(numeric_state)
        if not self.check_overflow(new_state):
            self.state = new_state

    def replace(self, op_1: str, op_2: str) -> None:
        state_list = list(self.state)
        for i in range(len(state_list)):
            if state_list[i] == op_1:
                state_list[i] = op_2
        new_state = "".join(c for c in state_list)
        if not self.check_overflow(new_state):
            self.state = new_state

    def octal(self) -> None:
        numeric_state = int(self.state)
        octal_state = oct(numeric_state)
        new_state = octal_state[2::]
        if not self.check_overflow(new_state):
            self.state = new_state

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


cache = set ()  # {mw.state}
possible_numbers = set()
def dfs(mw: Microwave) -> None:
    # Base Case: Return cached result
    if mw.state in cache:
        return

    # Decision 1: No presses
    possible_numbers.add(int(mw.state))
    for b in buttons:
        new_mw = Microwave(mw.state)
        new_mw.process_instruction(b)
        dfs(new_mw)
    cache.add(mw.state)

dfs(Microwave())
print(possible_numbers)
print(sum(possible_numbers))

    