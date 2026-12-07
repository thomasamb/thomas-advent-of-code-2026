import re

buttons = []
with open("input0.txt", "r") as file:
    for line in file:
        buttons = re.findall(r'\[(.*?)\]', line.strip())
print(buttons)