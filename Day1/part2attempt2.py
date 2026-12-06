data = []
with open("input.txt", "r") as file:
    for line in file:
        data.append(int(line.strip()))

HEAP_SIZE = 3

id_map = {}  # {id: count}
for i in data:
    id_map[i] = id_map.get(i, 0) + 1

least_occurrences = sorted(id_map.items(), key = lambda item: item[1])
print(least_occurrences[0][0] * least_occurrences[1][0] * least_occurrences[2][0])