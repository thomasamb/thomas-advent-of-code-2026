forest = []
with open("input.txt", "r") as file:
    for line in file:
        row = []
        row_raw = line.strip()
        for i in row_raw:
            row.append(i)
        forest.append(row)

squares = 0
N = len(forest)

# Non-rotated squares
for i in range(N):
    for j in range(N):
        if forest[i][j] == "#":
            length = 1
            for d_i in range(i + 1, N):
                if forest[d_i][j] == "#":
                    # Length found, now we examine the other two corners
                    if j + length < N:
                        if (
                            forest[i][j + length] == "#"
                            and forest[d_i][j + length] == "#"
                        ):
                            squares += 1
                            print("Square found at:")
                            print(f"[{i}][{j}] - [{i}][{j + length}]")
                            print(f"[{d_i}][{j}] - [{d_i}][{j+length}]")
                length += 1
# Rotated squares
for i in range(N):
    for j in range(N):
        if forest[i][j] == "#":
            root = (i, j)
            for d_i in range(i + 1, N):
                for d_j in range(j - 1, -1, -1):
                    if forest[d_i][d_j] == "#":
                        anchor = (d_i, d_j)
                        abs_j = abs(j - d_j)
                        abs_i = abs(i - d_i)
                        # Check root_t & anchor_t
                        root_t = (root[0] + abs_j, root[1] + abs_i)
                        anchor_t = (anchor[0] + abs_j, anchor[1] + abs_i)
                        if (
                            root_t[0] < N
                            and root_t[0] >= 0
                            and root_t[1] >= 0
                            and root_t[1] < N
                            and anchor_t[0] < N
                            and anchor_t[0] >= 0
                            and anchor_t[1] >= 0
                            and anchor_t[1] < N
                        ):
                            if (
                                forest[root_t[0]][root_t[1]] == "#"
                                and forest[anchor_t[0]][anchor_t[1]] == "#"
                            ):
                                squares += 1
                                print("Rotated Square found at:")
                                print(f"[{root[0]}][{root[1]}] - [{root_t[0]}][{root_t[1]}]")
                                print(f"[{anchor[0]}][{anchor[1]}] - [{anchor_t[0]}][{anchor_t[1]}]")
print(squares)
