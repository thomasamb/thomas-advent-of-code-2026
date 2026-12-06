forest = []
with open("input0.txt", "r") as file:
    for line in file:
        row = []
        row_raw = line.strip()
        for i in row_raw:
            row.append(i)
        forest.append(row)

squares = 0

for i in range(len(forest)):
    for j in range(len(forest)):
        if forest[i][j] == "#":
            length = 1
            for d_i in range(i + 1, len(forest)):
                if forest[d_i][j] == "#":
                    # Length found, now we examine the other two corners
                    if j + length < len(forest):
                        if (
                            forest[i][j + length] == "#"
                            and forest[d_i][j + length] == "#"
                        ):
                            squares += 1
                            print("Square found at:")
                            print(f"[{i}][{j}] - [{i}][{j + length}]")
                            print(f"[{d_i}][{j}] - [{d_i}][{j+length}]")
                length += 1
print(squares)
