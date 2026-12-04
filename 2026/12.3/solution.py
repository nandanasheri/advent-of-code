
def solution ():
    file = open("input.txt", "r")
    hashes = set()
    
    i = 0
    for line in file:
        line = line.strip()
        for j in range(len(line)):
            if line[j] == "#":
                hashes.add((i,j))
                # print((i,j))
        i += 1
    
    cols = i
    rows = len(line)
    
    result = 0
    res = set()
    
    for x,y in hashes:
        for i in range(y+1, cols):
            if (x,i) in hashes:
                width = i-y
                if (x+width,y) in hashes and (x+width,i) in hashes:
                    if ((x,y),(x,i),(x+width,y), (x+width,i)) not in hashes:
                        result += 1
                        res.add(((x,y),(x,i),(x+width,y), (x+width,i)))
    
    print(result)
    # print(res)



    
    
        

solution()