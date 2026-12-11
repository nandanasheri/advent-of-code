def solution ():
    file = open("input.txt", "r")
    barcodes = []
    
    
    for line in file:
        line = line.strip()
        barcodes.append(line)
    
    giant_barcode = "".join(barcodes)
    
    result = 0
    for i in range(1, len(giant_barcode)+1):
        # i unconstrained slots
        candidate = ['?'] * i
        found = True
        for j in range(len(giant_barcode)):
            slot = j % i
            # mismatch
            if giant_barcode[j] != "?" and candidate[slot] == "?":
                candidate[slot] = giant_barcode[j]
            elif giant_barcode[j] != "?" and candidate[slot] != giant_barcode[j]:
                found = False
                break
        if not found:
            continue
        else:
            # print(f"Result for {giant_barcode} is {candidate}: {len(candidate)}")
            result += len(candidate)
            break



    print(f"Final Result : {result}")

solution()