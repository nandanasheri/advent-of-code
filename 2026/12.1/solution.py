import heapq

def solution():
    ids = {}
    file = open("input.txt", "r")
    for line in file:
        num = int(line.strip())
        if num not in ids:
            ids[num] = 1
        else:
            ids[num] += 1
    
    # print(ids)
    file.close()

    maxheap = []
    minheap = []

    for id in ids:
        heapq.heappush(maxheap, (-ids[id],id))
        heapq.heappush(minheap, (ids[id],id))
    
    i = 0
    max_result = 1
    min_result = 1
    while i < 3:
        num_max = heapq.heappop(maxheap)[1]
        num_min = heapq.heappop(minheap)[1]
        max_result *= num_max
        min_result *= num_min
        i += 1
    print(max_result)
    print(min_result)
    
    


solution()
