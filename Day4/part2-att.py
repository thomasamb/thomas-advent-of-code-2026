def find_instruction(inst_len: int, barcode: str) -> tuple[bool, str]:
    cur_inst = ["?"] * inst_len
    l, r = 0, inst_len
    while r < len(barcode):
        temp_l = l
        for i in range(len(cur_inst)):
            if barcode[temp_l] == cur_inst[i]:
                temp_l += 1
                continue
            elif barcode[temp_l] == "?":
                temp_l += 1
                continue
            else:
                if cur_inst[i] == "?":
                    # We're subbing out ? for the explicit code in our instruction
                    cur_inst[i] = barcode[temp_l]
                    temp_l += 1
                    continue
                else:
                    return False, ""  # An instruction of length inst_len is impossible

    # One more pass through to the end of barcode may be needed if r exceeded bounds
    ptr = 0
    while l < len(barcode):
        if barcode[l] != "?":
            if cur_inst[ptr] == "?":
                cur_inst[ptr] = barcode[l]
            else:
                if barcode[l] != cur_inst[ptr]:
                    return False, ""  # An instruction of length inst_len is impossible
        l += 1
        ptr += 1
    return True, str(cur_inst)


barcode = ""
with open("input0.txt", "r") as file:
    for line in file:
        barcode += line.strip()
for i in range(1, len(barcode)):
    attempt = find_instruction(i, barcode)
    if attempt[0]:
        print(f"Instruction {attempt[1]} found - {i}")
        print(i)
        break
