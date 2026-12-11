def solution ():
    file = open("input.txt", "r")
    barcodes = []
    
    
    for line in file:
        line = line.strip()
        barcodes.append(line)
    
    result = 0
    for barcode in barcodes:
        for i in range(1, len(barcode)+1):
            # i unconstrained slots
            candidate = ['?'] * i
            found = True
            for j in range(len(barcode)):
                slot = j % i
                # mismatch
                if barcode[j] != "?" and candidate[slot] == "?":
                    candidate[slot] = barcode[j]
                elif barcode[j] != "?" and candidate[slot] != barcode[j]:
                    found = False
                    break
            if not found:
                continue
            else:
                print(f"Result for {barcode} is {candidate}: {len(candidate)}")
                result += len(candidate)
                break



    print(f"Final Result : {result}")

solution()