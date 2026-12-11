import math

def resultDisplay(buttons):
    result = 0
    for button in buttons:
        if str.isdigit(button):
            result = result * 10 + int(button)
        elif len(button) == 2 and button[0] == '*':
            result *= int(button[1:])
        elif len(button) == 2 and button[0] == '/':
            result = int(math.floor(result / int(button[1:])))
        elif ">" in button:
            a = button[0]
            b = button[-1]
            str_res = str(result)
            new_res = ""
            for i in str_res:
                if i == a:
                    new_res += b
                else:
                    new_res += i
            result = int(new_res)
        elif button == 'oct':
            result = int(oct(result)[2:])
        elif button == 'bksp':
            res_str = str(result)
            if len(res_str) == 1:
                result = 0
            else:
                result = int(res_str[:-1])
    return result


def solution ():
    file = open("input.txt", "r")
    
    for line in file:
        line = line.strip()
    line = line.split()
    buttons = []
    for button in line:
        buttons.append(button[1:-1])
    
    result_nums = set()
    result = 0

    for b1 in buttons:
        # print(b1)
        r1 = resultDisplay([b1])
        if r1 not in result_nums:
            result_nums.add(r1)
            result += r1
            # print(r1)
        
        for b2 in buttons:
            # print([b1,b2])
            r2 = resultDisplay([b1, b2])
            if r2 not in result_nums:
                result_nums.add(r2)
                result += r2
                # print(r2)
            for b3 in buttons:
                r3 = resultDisplay([b1, b2, b3])
                if r3 not in result_nums:
                    result_nums.add(r3)
                    result += r3
    
    print(f"Result Set is {result_nums}")
    print(f"Result is {result}")
                        



solution()