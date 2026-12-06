import heapq

data = []
with open("input0.txt", "r") as file:
    for line in file:
        data.append(int(line.strip()))

HEAP_SIZE = 3

id_map = {}
min_heap = []  # [(count, id)]
for i in data:
    id_map[i] = id_map.get(i, 0) + 1
    cur_heap_ids = {}  # {id: count}
    for j in min_heap:
        cur_heap_ids[j[1]] = j[0]
    if i not in cur_heap_ids:
        if len(min_heap) < HEAP_SIZE:
            heapq.heappush_max(min_heap, (id_map[i], i))
        else:
            if id_map[i] < min_heap[0][0]:
                heapq.heapreplace_max(min_heap, (id_map[i], i))
    else:
        new_heap = []
        for j in range(len(min_heap)):
            if min_heap[j][1] == i:
                heapq.heappush_max(new_heap, (id_map[i], i))
            else:
                heapq.heappush_max(new_heap, min_heap[j])
        min_heap = new_heap.copy()


ret = 1
print(min_heap)
for i in range(HEAP_SIZE):
    ret *= min_heap[i][1]

print(ret)