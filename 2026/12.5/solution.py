import math

def resultDisplay(buttons, result):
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
    
    if len(str(result)) <=4 :
        return result
    return 0


def solution ():
    file = open("input.txt", "r")
    
    for line in file:
        line = line.strip()
    line = line.split()
    buttons = []
    for button in line:
        buttons.append(button[1:-1])
    
    visited_set = set()
    curr_result = [0]
    visited_set.add(0)
    next_iter = []

    while curr_result:
        
        for curr in curr_result:
            for button in buttons:
                res = resultDisplay([button], curr)
                print(button, curr, res)
                if res not in visited_set:
                    visited_set.add(res)
                    next_iter.append(res)
        
        curr_result = next_iter[:]
        next_iter.clear()
    
    # print(f"Result Set is {result_nums}")
    print(f"Result is {sum(visited_set)}")
                        



solution()