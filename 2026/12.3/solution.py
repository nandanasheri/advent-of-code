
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
    
    cols = len(line)
    rows = i
    
    result = 0

    '''
      01234
    0 #.#.#
    1 .....
    2 #.#.#
    3 .....
    4 #.#.#
    '''
    print(rows, cols)
    for x,y in hashes:
        for i in range(x, rows):
            for j in range(y+1, cols):
                if (i,j) in hashes:
                    dx, dy = i-x, j-y
                    bottom_left = (x + dy, y-dx)
                    bottom_right = (i + dy, j-dx)
                    if bottom_left in hashes and bottom_right in hashes:
                        # print(f"x!=i coords {(x,y)} {(i,j)} {bottom_left} {bottom_right}")
                        result += 1
    
    print(result)



    
    
        

solution()